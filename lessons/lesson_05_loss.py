import torch
import torch.nn.functional as F
from lessons.lesson_02_tokenizer import encode, decode, vocab_size
from lessons.lesson_03_training_data import training_pairs
from lessons.lesson_04_bigram import BigramLanguageModel

if __name__ == "__main__":
    torch.manual_seed(42)
    model = BigramLanguageModel(vocab_size)
    x = torch.tensor(encode("h"))
    target = torch.tensor(encode("o"))
    logits = model(x)
    p = torch.softmax(logits, dim=-1)
    manual = -torch.log(p[0, target.item()])
    print("Manual loss:", manual.item())
    print("Cross entropy:", F.cross_entropy(logits, target).item())

    x_all, y_all = training_pairs()
    losses = F.cross_entropy(model(x_all), y_all,
                             reduction="none")
    for a, b, loss in zip(x_all, y_all, losses):
        print(f"{decode([a.item()])!r} -> "
              f"{decode([b.item()])!r}: {loss.item():.4f}")
    print("Mean loss:", losses.mean().item())
