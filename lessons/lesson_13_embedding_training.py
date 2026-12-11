import torch
import torch.nn as nn
import torch.nn.functional as F
from lessons.lesson_02_tokenizer import encode, vocab_size

if __name__ == "__main__":
    torch.manual_seed(42)
    embedding = nn.Embedding(vocab_size, 4)
    linear = nn.Linear(4, vocab_size)
    x = torch.tensor(encode("h"))
    y = torch.tensor(encode("o"))
    vector = embedding(x)
    logits = linear(vector)
    loss = F.cross_entropy(logits, y)
    embedding.zero_grad()
    linear.zero_grad()
    loss.backward()
    print("Embedding gradients:", embedding.weight.grad)
    print("Linear gradients:", linear.weight.grad)
    print("Bias gradients:", linear.bias.grad)
    lr = 0.1
    with torch.no_grad():
        embedding.weight -= lr * embedding.weight.grad
        linear.weight -= lr * linear.weight.grad
        linear.bias -= lr * linear.bias.grad
        new_vector = embedding(x)
        new_loss = F.cross_entropy(linear(new_vector), y)
    print("Loss:", loss.item(), "->", new_loss.item())
    print("Embedding:", vector, "->", new_vector)
