from collections import Counter

class ByteBPE:
    def __init__(self):
        self.rules = []
        self.pieces = {i: bytes([i]) for i in range(256)}

    @staticmethod
    def merge(ids, pair, new_id):
        result, i = [], 0
        while i < len(ids):
            if i+1 < len(ids) and (ids[i], ids[i+1]) == pair:
                result.append(new_id)
                i += 2
            else:
                result.append(ids[i])
                i += 1
        return result

    def train(self, text, merges=20):
        self.__init__()
        ids = list(text.encode("utf-8"))
        for _ in range(merges):
            counts = Counter(zip(ids, ids[1:]))
            if not counts:
                break
            pair = max(counts, key=lambda p: (counts[p], p))
            if counts[pair] < 2:
                break
            new_id = len(self.pieces)
            self.pieces[new_id] = self.pieces[pair[0]] + self.pieces[pair[1]]
            self.rules.append((pair, new_id))
            ids = self.merge(ids, pair, new_id)

    def encode(self, text):
        ids = list(text.encode("utf-8"))
        for pair, new_id in self.rules:
            ids = self.merge(ids, pair, new_id)
        return ids

    def decode(self, ids):
        return b"".join(self.pieces[i] for i in ids).decode("utf-8", errors="replace")

if __name__ == "__main__":
    bpe = ByteBPE()
    bpe.train("hola mundo hola mundo hola amigo " * 8)
    for text in ["hola mundo", "hola, cafe\u0301", "\u3053\u3093\u306b\u3061\u306f"]:
        ids = bpe.encode(text)
        print(repr(text), ids, "bytes:", len(text.encode("utf-8")))
        assert bpe.decode(ids) == text
    print("Vocabulary:", len(bpe.pieces))
