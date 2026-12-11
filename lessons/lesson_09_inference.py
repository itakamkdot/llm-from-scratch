import torch
from lessons.lesson_02_tokenizer import encode, decode, chars, vocab_size
from lessons.lesson_04_bigram import BigramLanguageModel


def load_bigram():
    model = BigramLanguageModel(vocab_size)
    state = torch.load("checkpoints/bigram.pt",
                       weights_only=True, map_location="cpu")
    model.load_state_dict(state)
    model.eval()
    return model


if __name__ == "__main__":
    model = load_bigram()
    ch = input("Enter one character: ")
    if ch not in chars:
        raise SystemExit("Enter one character from the vocabulary.")
    with torch.no_grad():
        p = torch.softmax(model(torch.tensor(encode(ch))), dim=-1)
        token = torch.multinomial(p, 1).item()
    print("Prediction:", decode([token]))
    for i, probability in enumerate(p[0]):
        print(repr(decode([i])), f"{probability.item():.2%}")
