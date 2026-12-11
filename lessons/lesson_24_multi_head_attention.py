import torch
from torch import nn
from lessons.lesson_23_scaled_attention import AttentionHead

class MultiHeadAttention(nn.Module):
    def __init__(self, dim, num_heads, block_size):
        super().__init__()
        if dim % num_heads:
            raise ValueError("dim must be divisible by num_heads")
        self.heads = nn.ModuleList([
            AttentionHead(dim, dim // num_heads, block_size)
            for _ in range(num_heads)
        ])
        self.projection = nn.Linear(dim, dim)

    def forward(self, x):
        joined = torch.cat([head(x) for head in self.heads], dim=-1)
        return self.projection(joined)

if __name__ == "__main__":
    torch.manual_seed(42)
    model = MultiHeadAttention(8, 2, 4)
    print(model(torch.randn(2, 4, 8)).shape)
    print("Parameters:", sum(p.numel() for p in model.parameters()))
