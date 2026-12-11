import torch
from torch import nn

if __name__ == "__main__":
    x = torch.tensor([[1., 2., 3., 4.], [10., 20., 30., 40.]])
    layer = nn.LayerNorm(4)
    mean = x.mean(-1, keepdim=True)
    var = x.var(-1, unbiased=False, keepdim=True)
    manual = (x - mean) / (var + layer.eps).sqrt()
    y = layer(x)
    print(y)
    print(y.mean(-1), y.var(-1, unbiased=False))
    assert torch.allclose(y, manual, atol=1e-6)
