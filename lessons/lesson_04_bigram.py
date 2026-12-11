import torch
import torch.nn as nn
from lessons.lesson_02_tokenizer import encode, decode, vocab_size


class BigramLanguageModel(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()
        self.weights = nn.Embedding(vocab_size, vocab_size)

    def forward(self, x):
        return self.weights(x)


if __name__ == "__main__":
    torch.manual_seed(42)
    model = BigramLanguageModel(vocab_size)
    x = torch.tensor(encode("h"))
    logits = model(x)
    probabilities = torch.softmax(logits, dim=-1)
    print("Logits:", logits)
    for i, p in enumerate(probabilities[0]):
        print(repr(decode([i])), f"{p.item():.2%}")
    next_token = torch.multinomial(probabilities, 1)
    print("Prediction:", decode([next_token.item()]))
