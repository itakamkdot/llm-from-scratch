import torch
import torch.nn as nn
from lessons.lesson_02_tokenizer import encode, decode, vocab_size

if __name__ == "__main__":
    torch.manual_seed(42)
    embedding_dim = 4
    block_size = 10
    token_embedding = nn.Embedding(vocab_size, embedding_dim)
    position_embedding = nn.Embedding(block_size, embedding_dim)

    x = torch.tensor(encode("hola mundo"))
    positions = torch.arange(len(x))
    token_vectors = token_embedding(x)
    position_vectors = position_embedding(positions)
    combined = token_vectors + position_vectors

    print("Tokens:", x)
    print("Positions:", positions)
    print("Token vectors:", token_vectors)
    print("Position vectors:", position_vectors)
    print("Combined:", combined)
    print("Combined shape:", combined.shape)
    for pos in [1, 9]:
        print("Position:", pos, "Character:", decode([x[pos].item()]))
        print("Token:", token_vectors[pos])
        print("Position:", position_vectors[pos])
        print("Combined:", combined[pos])
