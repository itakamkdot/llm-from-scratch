from lessons.lesson_32_gpt_model import GPT

if __name__ == "__main__":
    for dim, depth, t, heads in [(32, 2, 32, 4), (64, 2, 32, 4),
                                 (64, 4, 64, 4), (128, 4, 128, 4)]:
        model = GPT(128, block_size=t, dim=dim, num_heads=heads, depth=depth)
        p = sum(w.numel() for w in model.parameters())
        print(f"D={dim} L={depth} T={t}: {p:,} parameters")
        print(f"  weights {4*p/2**20:.2f} MiB; Adam estimate {16*p/2**20:.2f} MiB")
        print("  attention score elements per layer (B=8):", 8*heads*t*t)
