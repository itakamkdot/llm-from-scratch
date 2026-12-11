import torch
import torch.nn.functional as F

if __name__ == "__main__":
    q = torch.tensor([1., 2.])
    candidates = torch.tensor([[1., 2.], [2., 4.], [2., -1.], [-1., -2.]])
    print("Dot products:", q @ candidates.T)
    print("Cosines:", F.cosine_similarity(q[None, :], candidates))
    print("Manual:", (q * candidates[0]).sum())
