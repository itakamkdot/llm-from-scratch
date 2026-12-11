import torch
from torch import nn
import torch.nn.functional as F
from lessons.lesson_31_stacking_blocks import TransformerStack

class GPT(nn.Module):
    def __init__(self, vocab_size, block_size=16, dim=32,
                 num_heads=4, depth=2, dropout=0.0):
        super().__init__()
        self.block_size = block_size
        self.token = nn.Embedding(vocab_size, dim)
        self.position = nn.Embedding(block_size, dim)
        self.stack = TransformerStack(dim, num_heads, block_size, depth, dropout)
        self.norm = nn.LayerNorm(dim)
        self.head = nn.Linear(dim, vocab_size)

    def forward(self, ids):
        _, t = ids.shape
        if not 0 < t <= self.block_size:
            raise ValueError("Invalid context length")
        pos = torch.arange(t, device=ids.device)
        x = self.token(ids) + self.position(pos)
        return self.head(self.norm(self.stack(x)))

def next_token_loss(logits, targets):
    return F.cross_entropy(logits.reshape(-1, logits.size(-1)),
                           targets.reshape(-1))

if __name__ == "__main__":
    torch.manual_seed(42)
    model = GPT(9, block_size=4, dim=8, num_heads=2, depth=2)
    x = torch.randint(9, (2, 4))
    y = torch.randint(9, (2, 4))
    logits = model(x)
    print("Logits:", logits.shape)
    print("Loss:", next_token_loss(logits, y).item())
    print("Parameters:", sum(p.numel() for p in model.parameters()))
