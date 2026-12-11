import torch
import torch.nn.functional as F

if __name__ == "__main__":
    values = torch.tensor([-2., -1., 0., 1., 2.])
    for name, fn in [("ReLU", F.relu), ("GELU", F.gelu)]:
        x = values.clone().requires_grad_()
        y = fn(x)
        y.sum().backward()
        print(name, "output:", y.detach())
        print(name, "gradient:", x.grad)
