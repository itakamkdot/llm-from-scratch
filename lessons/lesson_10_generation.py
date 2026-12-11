import time
import torch
from lessons.lesson_02_tokenizer import encode, decode
from lessons.lesson_09_inference import load_bigram

if __name__ == "__main__":
    model = load_bigram()
    prompt = "h"
    generated = encode(prompt)
    print(prompt, end="", flush=True)
    with torch.no_grad():
        for step in range(30):
            x = torch.tensor([generated[-1]])
            logits = model(x)
            p = torch.softmax(logits, dim=-1)
            next_id = torch.multinomial(p, 1).item()
            generated.append(next_id)
            print(decode([next_id]), end="", flush=True)
            time.sleep(0.1)
    print()
