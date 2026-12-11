from pathlib import Path
import torch
import torch.nn.functional as F
from lessons.lesson_02_tokenizer import decode, vocab_size
from lessons.lesson_03_training_data import training_pairs
from lessons.lesson_04_bigram import BigramLanguageModel

if __name__ == "__main__":
    torch.manual_seed(42)
    model = BigramLanguageModel(vocab_size)
    x, y = training_pairs()
    learning_rate = 1.0
    for step in range(1000):
        loss = F.cross_entropy(model(x), y)
        model.zero_grad()
        loss.backward()
        with torch.no_grad():
            model.weights.weight -= learning_rate * model.weights.weight.grad
        if step % 100 == 0:
            print(f"Step {step}: Loss = {loss.item():.4f}")

    model.eval()
    with torch.no_grad():
        p = torch.softmax(model(torch.arange(vocab_size)), dim=-1)
        for i, row in enumerate(p):
            j = row.argmax().item()
            print(f"{decode([i])!r} -> {decode([j])!r}: {row[j]:.2%}")
    Path("checkpoints").mkdir(exist_ok=True)
    torch.save(model.state_dict(), "checkpoints/bigram.pt")
