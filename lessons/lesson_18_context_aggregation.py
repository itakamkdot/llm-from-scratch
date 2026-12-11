import torch

if __name__ == "__main__":
    x = torch.tensor([[1., 0.], [0., 2.], [3., 1.], [2., 1.]])
    t = x.shape[0]
    weights = torch.tril(torch.ones(t, t))
    weights = weights / weights.sum(dim=-1, keepdim=True)
    context = weights @ x
    manual = torch.stack([x[:i+1].mean(0) for i in range(t)])
    print("Weights:", weights)
    print("Context:", context)
    assert torch.allclose(context, manual)
