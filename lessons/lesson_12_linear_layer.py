import torch
import torch.nn as nn
from lessons.lesson_02_tokenizer import encode, decode, vocab_size

if __name__ == "__main__":
    torch.manual_seed(42)
    embedding = nn.Embedding(vocab_size, 4)
    linear = nn.Linear(4, vocab_size)
    print("Linear weights:", linear.weight)
    print("Linear bias:", linear.bias)
    print("Weight shape:", linear.weight.shape)
    print("Bias shape:", linear.bias.shape)

    vector = embedding(torch.tensor(encode("h")))
    token_o = encode("o")[0]
    weights_o = linear.weight[token_o]
    bias_o = linear.bias[token_o]
    manual = (vector * weights_o).sum() + bias_o
    logits = linear(vector)
    print("Manual logit:", manual.item())
    print("Automatic logit:", logits[0, token_o].item())
    print("Logits:", logits)
    p = torch.softmax(logits, dim=-1)
    for i, prob in enumerate(p[0]):
        print(repr(decode([i])), f"{prob.item():.2%}")
