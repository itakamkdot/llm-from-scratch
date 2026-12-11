import math
import torch
from lessons.lesson_32_gpt_model import GPT, next_token_loss
from lessons.lesson_34_datasets import prepare
from lessons.lesson_36_batch_training import get_batch
from lessons.lesson_38_gpu_training import evaluate

if __name__ == "__main__":
    torch.manual_seed(42)
    torch.set_num_threads(1)
    tok, train, val = prepare()
    model = GPT(tok.vocab_size, block_size=16, dim=32, num_heads=4, depth=2)
    opt = torch.optim.AdamW(model.parameters(), lr=0.003)
    for step in range(201):
        if step % 50 == 0:
            a = evaluate(model, train, "cpu")
            b = evaluate(model, val, "cpu")
            print(f"{step}: train={a:.3f} val={b:.3f} val_ppl={math.exp(b):.2f}")
        if step == 201 - 1:
            break
        x, y = get_batch(train, 8, 16)
        loss = next_token_loss(model(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
