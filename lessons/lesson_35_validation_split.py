from lessons.lesson_34_datasets import prepare

if __name__ == "__main__":
    tokenizer, train, val = prepare()
    t = 16
    for name, data in [("train", train), ("validation", val)]:
        print(name, "tokens:", len(data))
        print("Valid windows:", max(0, len(data) - t))
        print("First 60 chars:", repr(tokenizer.decode(data[:60].tolist())))
    assert len(train) > t and len(val) > t
