import torch
from lessons.lesson_02_tokenizer import encode, decode, text


def training_pairs():
    data = torch.tensor(encode(text), dtype=torch.long)
    return data[:-1], data[1:]


if __name__ == "__main__":
    x, y = training_pairs()
    print("X:", x)
    print("Y:", y)
    for a, b in zip(x, y):
        print(repr(decode([a.item()])), "->",
              repr(decode([b.item()])))
