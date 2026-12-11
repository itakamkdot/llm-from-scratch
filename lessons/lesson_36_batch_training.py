import torch
from lessons.lesson_34_datasets import prepare

def get_batch(data, batch_size, block_size, device="cpu", generator=None):
    if len(data) <= block_size:
        raise ValueError("Dataset must contain more tokens than block_size")
    starts = torch.randint(len(data) - block_size, (batch_size,),
                           generator=generator).tolist()
    x = torch.stack([data[i:i+block_size] for i in starts])
    y = torch.stack([data[i+1:i+block_size+1] for i in starts])
    return x.to(device), y.to(device)

if __name__ == "__main__":
    torch.manual_seed(42)
    tok, train, _ = prepare()
    x, y = get_batch(train, 4, 16)
    print(x.shape, y.shape)
    print(repr(tok.decode(x[0].tolist())))
    print(repr(tok.decode(y[0].tolist())))
    assert torch.equal(x[:, 1:], y[:, :-1])
