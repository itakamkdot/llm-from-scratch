import argparse
from pathlib import Path
import torch

DEFAULT_TEXT = (Path(__file__).resolve().parents[1] / "data" / "excerpt.txt")

class CharacterTokenizer:
    def __init__(self, chars):
        self.chars = sorted(set(chars))
        self.stoi = {c: i for i, c in enumerate(self.chars)}
        self.unk = len(self.chars)
        self.vocab_size = self.unk + 1

    def encode(self, text):
        return [self.stoi.get(c, self.unk) for c in text]

    def decode(self, ids):
        return "".join(self.chars[i] if 0 <= i < self.unk else "\ufffd"
                       for i in ids)

def load_text(path=DEFAULT_TEXT):
    return Path(path).read_text(encoding="utf-8")

def prepare(path=DEFAULT_TEXT):
    text = load_text(path)
    cut = int(0.9 * len(text))
    tokenizer = CharacterTokenizer(text[:cut])
    train = torch.tensor(tokenizer.encode(text[:cut]), dtype=torch.long)
    val = torch.tensor(tokenizer.encode(text[cut:]), dtype=torch.long)
    return tokenizer, train, val

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", type=Path, default=DEFAULT_TEXT)
    args = parser.parse_args()
    tok, train, val = prepare(args.text)
    print("Tokens:", len(train) + len(val))
    print("Train / validation:", len(train), len(val))
    print("Vocabulary:", tok.vocab_size)
    print("Unknown validation tokens:", (val == tok.unk).sum().item())
