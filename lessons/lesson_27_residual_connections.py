import torch

if __name__ == "__main__":
    x = torch.tensor([1., 2., 3.], requires_grad=True)
    (0.1 * x).sum().backward()
    print("Plain gradient:", x.grad)
    x.grad = None
    (x + 0.1 * x).sum().backward()
    print("Residual gradient:", x.grad)
