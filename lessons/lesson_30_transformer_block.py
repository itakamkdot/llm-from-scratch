import torch
from torch import nn
from lessons.lesson_24_multi_head_attention import MultiHeadAttention
from lessons.lesson_25_feed_forward import FeedForward

class TransformerBlock(nn.Module):
    def __init__(self, dim, num_heads, block_size, dropout=0.0):
        super().__init__()
        self.ln1 = nn.LayerNorm(dim)
        self.ln2 = nn.LayerNorm(dim)
        self.attn = MultiHeadAttention(dim, num_heads, block_size)
        self.ffn = FeedForward(dim, nn.GELU())
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        x = x + self.dropout(self.attn(self.ln1(x)))
        x = x + self.dropout(self.ffn(self.ln2(x)))
        return x

if __name__ == "__main__":
    torch.manual_seed(42)
    block = TransformerBlock(8, 2, 4).eval()
    x = torch.randn(2, 4, 8)
    other = x.clone()
    other[:, -1] += 4
    print(block(x).shape)
    assert torch.allclose(block(x)[:, :-1], block(other)[:, :-1], atol=1e-6)
