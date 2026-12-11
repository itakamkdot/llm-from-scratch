import argparse
from pathlib import Path
import torch
from lessons.lesson_32_gpt_model import GPT, next_token_loss
from lessons.lesson_34_datasets import DEFAULT_TEXT, prepare
from lessons.lesson_36_batch_training import get_batch

def choose_device(requested="auto"):
    if requested != "auto":
        return torch.device(requested)
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")

@torch.no_grad()
def evaluate(model, data, device, batches=8):
    was_training = model.training
    model.eval()
    rng = torch.Generator().manual_seed(123)
    try:
        losses = []
        for _ in range(batches):
            x, y = get_batch(data, 8, model.block_size, device, rng)
            losses.append(next_token_loss(model(x), y).item())
        return sum(losses) / len(losses)
    finally:
        model.train(was_training)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", type=Path, default=DEFAULT_TEXT)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--steps", type=int, default=200)
    args = parser.parse_args()
    torch.manual_seed(42)
    torch.set_num_threads(1)
    device = choose_device(args.device)
    tok, train, val = prepare(args.text)
    config = dict(vocab_size=tok.vocab_size, block_size=16, dim=32,
                  num_heads=4, depth=2, dropout=0.1)
    if min(len(train), len(val)) <= config["block_size"]:
        raise ValueError("Supply a longer text for both splits")
    model = GPT(**config).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=0.003)
    print("Device:", device)
    for step in range(args.steps):
        x, y = get_batch(train, 8, model.block_size, device)
        loss = next_token_loss(model(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step % 50 == 0 or step == args.steps - 1:
            print(step, "train", round(loss.item(), 4),
                  "val", round(evaluate(model, val, device), 4))
    path = Path("checkpoints/mini_gpt.pt")
    path.parent.mkdir(exist_ok=True)
    torch.save(dict(config=config, chars=tok.chars,
                    state=model.state_dict()), path)
    print("Saved:", path)

if __name__ == "__main__":
    main()
