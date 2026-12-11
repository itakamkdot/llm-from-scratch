import torch

if __name__ == "__main__":
    torch.manual_seed(42)
    scores = torch.randn(4, 4)
    mask = torch.ones(4, 4, dtype=torch.bool).tril()
    masked = scores.masked_fill(~mask, float("-inf"))
    weights = masked.softmax(dim=-1)
    print("Mask:", mask)
    print("Weights:", weights)
    assert (weights[~mask] == 0).all()
    assert torch.allclose(weights.sum(-1), torch.ones(4))
