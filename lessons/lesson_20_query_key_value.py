import torch
from torch import nn

class QKV(nn.Module):
    def __init__(self, dim, head_size):
        super().__init__()
        self.query = nn.Linear(dim, head_size, bias=False)
        self.key = nn.Linear(dim, head_size, bias=False)
        self.value = nn.Linear(dim, head_size, bias=False)

    def forward(self, x):
        return self.query(x), self.key(x), self.value(x)

if __name__ == "__main__":
    torch.manual_seed(42)
    x = torch.randn(4, 4)
    model = QKV(4, 2)
    q, k, v = model(x)
    print(x.shape, q.shape, k.shape, v.shape)
    print("Parameters:", sum(p.numel() for p in model.parameters()))
