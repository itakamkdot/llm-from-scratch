import torch
import torch.nn.functional as F
from lessons.lesson_02_tokenizer import encode, decode, vocab_size
from lessons.lesson_04_bigram import BigramLanguageModel

if __name__ == "__main__":
    torch.manual_seed(42)
    model = BigramLanguageModel(vocab_size)
    x = torch.tensor(encode("h"))
    y = torch.tensor(encode("o"))
    before = model.weights.weight.detach().clone()
    loss = F.cross_entropy(model(x), y)
    model.zero_grad()
    loss.backward()

    print("Gradient matrix:", model.weights.weight.grad)
    row = model.weights.weight.grad[x.item()]
    for i, gradient in enumerate(row):
        print(repr(decode([i])), gradient.item())
    print("Weights unchanged:",
          torch.equal(before, model.weights.weight))
