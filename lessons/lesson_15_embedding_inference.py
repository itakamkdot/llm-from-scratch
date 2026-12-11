import torch
from lessons.lesson_02_tokenizer import chars, encode, decode, vocab_size
from lessons.lesson_14_embedding_model import EmbeddingLanguageModel


def load_embedding_model():
    model = EmbeddingLanguageModel(vocab_size, 4)
    state = torch.load("checkpoints/embedding_model.pt",
                       weights_only=True, map_location="cpu")
    model.load_state_dict(state)
    model.eval()
    return model


if __name__ == "__main__":
    model = load_embedding_model()
    ch = input("Enter one character: ")
    if ch not in chars:
        raise SystemExit("Enter one character from the vocabulary.")
    with torch.no_grad():
        logits = model(torch.tensor(encode(ch)))
        p = torch.softmax(logits, dim=-1)
        prediction = torch.multinomial(p, 1).item()
    print("Prediction:", decode([prediction]))
    for i, prob in enumerate(p[0]):
        print(repr(decode([i])), f"{prob.item():.2%}")
