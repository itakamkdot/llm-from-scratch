text = "hola mundo"
chars = sorted(set(text))
vocab_size = len(chars)

stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}


def encode(text):
    return [stoi[c] for c in text]


def decode(tokens):
    return "".join(itos[i] for i in tokens)


if __name__ == "__main__":
    tokens = encode(text)
    print(chars)
    print("Vocabulary size:", vocab_size)
    print("Tokens:", tokens)
    print("Decoded:", decode(tokens))
