import torch
import torch.nn as nn
from lessons.lesson_02_tokenizer import encode, vocab_size

if __name__ == "__main__":
    torch.manual_seed(42)
    embedding_dim = 4
    embedding = nn.Embedding(vocab_size, embedding_dim)
    print("Embedding matrix:", embedding.weight)
    h = torch.tensor(encode("h"))
    print("Embedding of h:", embedding(h))

    x = torch.tensor(encode("hola"))
    vectors = embedding(x)
    print("Tokens:", x)
    print("Embeddings:", vectors)
    print("Input shape:", x.shape)
    print("Output shape:", vectors.shape)
    print("Lookup matches:", torch.equal(vectors, embedding.weight[x]))
