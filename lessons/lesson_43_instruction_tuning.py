from pathlib import Path
import torch
from lessons.lesson_32_gpt_model import GPT, next_token_loss
from lessons.lesson_34_datasets import CharacterTokenizer
from lessons.lesson_36_batch_training import get_batch

FACTS = "Paris is in France. Rome is in Italy. Two plus two is four. Cats are animals.\n"
PAIRS = [("Where is Paris?", "France"), ("Where is Rome?", "Italy"),
         ("What is two plus two?", "four"), ("What are cats?", "animals")]

def prompt_for(question):
    return f"Q: {question}\nA: "

def instruction_batch(tok, pairs, block_size):
    xs, ys = [], []
    for question, answer in pairs:
        prompt = prompt_for(question)
        ids = tok.encode(prompt + answer + "\n")
        x, y = ids[:-1], ids[1:]
        if len(x) > block_size:
            raise ValueError("Example exceeds context length")
        y[:len(prompt)-1] = [-100] * (len(prompt)-1)
        padding = block_size - len(x)
        xs.append(x + [tok.stoi[" "]] * padding)
        ys.append(y + [-100] * padding)
    return torch.tensor(xs), torch.tensor(ys)

def main():
    torch.manual_seed(42)
    torch.set_num_threads(1)
    text = FACTS + "".join(prompt_for(q) + a + "\n" for q, a in PAIRS)
    tok = CharacterTokenizer(text)
    config = dict(vocab_size=tok.vocab_size, block_size=48, dim=32,
                  num_heads=4, depth=2, dropout=0.0)
    model = GPT(**config)
    opt = torch.optim.AdamW(model.parameters(), lr=0.003)
    data = torch.tensor(tok.encode(FACTS * 20))
    for step in range(150):
        x, y = get_batch(data, 4, 48)
        loss = next_token_loss(model(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step % 50 == 0 or step == 149:
            print("Pretrain", step, round(loss.item(), 4))
    x, y = instruction_batch(tok, PAIRS, 48)
    opt = torch.optim.AdamW(model.parameters(), lr=0.002)
    for step in range(200):
        loss = next_token_loss(model(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step % 50 == 0 or step == 199:
            print("Fine-tune", step, round(loss.item(), 4))
    path = Path("checkpoints/instruction_gpt.pt")
    path.parent.mkdir(exist_ok=True)
    torch.save(dict(config=config, chars=tok.chars,
                    state=model.state_dict()), path)
    print("Saved:", path)

if __name__ == "__main__":
    main()
