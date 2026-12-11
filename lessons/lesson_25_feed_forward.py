import torch
from torch import nn

class FeedForward(nn.Module):
    def __init__(self, dim, activation=None):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(dim, 4 * dim),
            nn.ReLU() if activation is None else activation,
            nn.Linear(4 * dim, dim),
        )

    def forward(self, x):
        return self.net(x)

if __name__ == "__main__":
    torch.manual_seed(42)
    model = FeedForward(8)
    print(model(torch.randn(2, 4, 8)).shape)
    print("Parameters:", sum(p.numel() for p in model.parameters()))
