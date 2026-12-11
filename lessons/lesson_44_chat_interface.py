import argparse
from pathlib import Path
import torch
from lessons.lesson_32_gpt_model import GPT
from lessons.lesson_34_datasets import CharacterTokenizer
from lessons.lesson_41_sampling import sample_next
from lessons.lesson_43_instruction_tuning import PAIRS, prompt_for

@torch.no_grad()
def answer(model, tok, question, temperature=0.0, max_new_tokens=24):
    encoded = tok.encode(prompt_for(question))
    if tok.unk in encoded:
        return "[Unsupported character in question]"
    if len(encoded) > model.block_size:
        return "[Question too long for this model]"
    ids = torch.tensor([encoded])
    result = []
    for _ in range(max_new_tokens):
        logits = model(ids[:, -model.block_size:])[:, -1, :]
        token = sample_next(logits, temperature)
        i = token.item()
        if i == tok.stoi["\n"] or i == tok.unk:
            break
        result.append(i)
        ids = torch.cat((ids, token), dim=1)
    return tok.decode(result)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--temperature", type=float, default=0.0)
    args = parser.parse_args()
    torch.set_num_threads(1)
    path = Path("checkpoints/instruction_gpt.pt")
    if not path.exists():
        raise SystemExit("Run lesson 43 first")
    checkpoint = torch.load(path, map_location="cpu", weights_only=True)
    tok = CharacterTokenizer(checkpoint["chars"])
    model = GPT(**checkpoint["config"])
    model.load_state_dict(checkpoint["state"])
    model.eval()
    if args.demo:
        for question, _ in PAIRS:
            print(question, answer(model, tok, question, args.temperature))
        return
    print("Toy chat model; type /quit to exit.")
    while True:
        try:
            question = input("You: ")
        except (EOFError, KeyboardInterrupt):
            break
        if question == "/quit":
            break
        print("Model:", answer(model, tok, question, args.temperature))

if __name__ == "__main__":
    main()
