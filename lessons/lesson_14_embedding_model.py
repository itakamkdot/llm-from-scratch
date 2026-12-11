from pathlib import Path
import torch
import torch.nn as nn
import torch.nn.functional as F
from lessons.lesson_02_tokenizer import vocab_size, decode
from lessons.lesson_03_training_data import training_pairs


class EmbeddingLanguageModel(nn.Module):
    def __init__(self, vocab_size, embedding_dim):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.linear = nn.Linear(embedding_dim, vocab_size)

    def forward(self, x):
        return self.linear(self.embedding(x))


def train(model, x, y, iterations=1000, lr=0.1):
    optimizer = torch.optim.SGD(model.parameters(), lr=lr)
    model.train()
    for step in range(iterations):
        loss = F.cross_entropy(model(x), y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        if step % 100 == 0:
            print(f"Step {step}: Loss = {loss.item():.4f}")


if __name__ == "__main__":
    torch.manual_seed(42)
    model = EmbeddingLanguageModel(vocab_size, 4)
    x, y = training_pairs()
    train(model, x, y)
    for i, v in enumerate(model.embedding.weight.detach()):
        print(repr(decode([i])), v.tolist())
    Path("checkpoints").mkdir(exist_ok=True)
    torch.save(model.state_dict(), "checkpoints/embedding_model.pt")
