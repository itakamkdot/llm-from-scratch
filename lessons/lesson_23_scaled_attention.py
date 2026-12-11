import torch
from torch import nn
from lessons.lesson_20_query_key_value import QKV

class AttentionHead(nn.Module):
    def __init__(self, dim, head_size, block_size):
        super().__init__()
        self.qkv = QKV(dim, head_size)
        self.register_buffer("mask", torch.ones(
            block_size, block_size, dtype=torch.bool).tril())

    def forward(self, x):
        t = x.size(-2)
        if t > self.mask.size(0):
            raise ValueError("Context too long")
        q, k, v = self.qkv(x)
        scores = (q @ k.transpose(-2, -1)) * k.size(-1)**-0.5
        scores = scores.masked_fill(~self.mask[:t, :t], float("-inf"))
        return scores.softmax(dim=-1) @ v

if __name__ == "__main__":
    torch.manual_seed(42)
    head = AttentionHead(4, 2, 4)
    x = torch.randn(2, 4, 4)
    changed = x.clone()
    changed[:, -1] += 10
    print(head(x).shape)
    assert torch.allclose(head(x)[:, :-1], head(changed)[:, :-1])
