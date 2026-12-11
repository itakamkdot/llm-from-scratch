import torch

if __name__ == "__main__":
    for name in ("SGD", "Adam", "AdamW"):
        p = torch.nn.Parameter(torch.tensor([3., -3.]))
        if name == "SGD":
            opt = torch.optim.SGD([p], lr=0.02)
        elif name == "Adam":
            opt = torch.optim.Adam([p], lr=0.1)
        else:
            opt = torch.optim.AdamW([p], lr=0.1, weight_decay=0.01)
        for step in range(100):
            loss = p[0]**2 + 20 * p[1]**2
            opt.zero_grad()
            loss.backward()
            opt.step()
        print(name, p.detach().tolist(),
              (p[0]**2 + 20*p[1]**2).item())
