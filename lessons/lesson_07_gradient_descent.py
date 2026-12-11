import torch
import torch.nn.functional as F
from lessons.lesson_02_tokenizer import encode, vocab_size
from lessons.lesson_04_bigram import BigramLanguageModel

if __name__ == "__main__":
    torch.manual_seed(42)
    model = BigramLanguageModel(vocab_size)
    x = torch.tensor(encode("h"))
    y = torch.tensor(encode("o"))
    logits = model(x)
    loss = F.cross_entropy(logits, y)
    p_before = torch.softmax(logits, dim=-1)[0, y.item()].item()
    model.zero_grad()
    loss.backward()
    learning_rate = 1.0
    with torch.no_grad():
        model.weights.weight -= learning_rate * model.weights.weight.grad
        new_logits = model(x)
        new_loss = F.cross_entropy(new_logits, y)
        p_after = torch.softmax(new_logits, dim=-1)[0, y.item()].item()
    print("Loss:", loss.item(), "->", new_loss.item())
    print(f"P(o|h): {p_before:.2%} -> {p_after:.2%}")
