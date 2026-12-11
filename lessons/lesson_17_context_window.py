import torch
from lessons.lesson_02_tokenizer import encode, decode

if __name__ == "__main__":
    data = torch.tensor(encode("hola mundo"))
    block_size = 4
    xs, ys = [], []
    for i in range(len(data) - block_size):
        xs.append(data[i:i + block_size])
        ys.append(data[i + 1:i + block_size + 1])
    x, y = torch.stack(xs), torch.stack(ys)
    for a, b in zip(x, y):
        print(repr(decode(a.tolist())), "->", repr(decode(b.tolist())))
    print(x.shape, y.shape)
