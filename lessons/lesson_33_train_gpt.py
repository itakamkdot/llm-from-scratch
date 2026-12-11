import torch
from lessons.lesson_02_tokenizer import encode, decode, vocab_size
from lessons.lesson_32_gpt_model import GPT, next_token_loss

@torch.no_grad()
def generate(model, ids, steps):
    was_training = model.training
    model.eval()
    try:
        for _ in range(steps):
            logits = model(ids[:, -model.block_size:])[:, -1, :]
            new_id = torch.multinomial(logits.softmax(-1), 1)
            ids = torch.cat((ids, new_id), dim=1)
        return ids
    finally:
        model.train(was_training)

if __name__ == "__main__":
    torch.manual_seed(42)
    torch.set_num_threads(1)
    data = torch.tensor(encode("hola mundo"))
    x, y = data[:-1][None, :], data[1:][None, :]
    model = GPT(vocab_size, block_size=10, dim=16, num_heads=2, depth=2)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    for step in range(250):
        loss = next_token_loss(model(x), y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        if step % 50 == 0 or step == 249:
            print(step, loss.item())
    ids = generate(model, torch.tensor([[encode("h")[0]]]), 9)
    print(decode(ids[0].tolist()))
