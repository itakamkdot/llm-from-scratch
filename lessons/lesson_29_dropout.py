import torch
from torch import nn

if __name__ == "__main__":
    torch.manual_seed(42)
    layer = nn.Dropout(0.5)
    x = torch.ones(12)
    layer.train()
    print("Training 1:", layer(x))
    print("Training 2:", layer(x))
    layer.eval()
    print("Evaluation:", layer(x))
    assert torch.equal(layer(x), x)
