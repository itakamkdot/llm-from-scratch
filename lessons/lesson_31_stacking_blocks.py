import torch
from torch import nn
from lessons.lesson_30_transformer_block import TransformerBlock

class TransformerStack(nn.Module):
    def __init__(self, dim, num_heads, block_size, depth, dropout=0.0):
        super().__init__()
        self.blocks = nn.Sequential(*[
            TransformerBlock(dim, num_heads, block_size, dropout)
            for _ in range(depth)
        ])

    def forward(self, x):
        return self.blocks(x)

if __name__ == "__main__":
    torch.manual_seed(42)
    stack = TransformerStack(8, 2, 4, 3)
    count = lambda m: sum(p.numel() for p in m.parameters())
    print(stack(torch.randn(2, 4, 8)).shape)
    print(count(stack), count(stack.blocks[0]))
    assert count(stack) == 3 * count(stack.blocks[0])
