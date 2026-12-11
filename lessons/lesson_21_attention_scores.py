import torch
from lessons.lesson_20_query_key_value import QKV

if __name__ == "__main__":
    torch.manual_seed(42)
    q, k, v = QKV(4, 2)(torch.randn(4, 4))
    scores = q @ k.transpose(-2, -1)
    weights = scores.softmax(dim=-1)
    output = weights @ v
    print("Scores:", scores)
    print("Weights:", weights)
    print("Row sums:", weights.sum(-1))
    print("Output shape:", output.shape)
