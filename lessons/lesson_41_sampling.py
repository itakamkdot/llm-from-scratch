import torch

def sample_next(logits, temperature=1.0, top_k=None, top_p=1.0):
    if temperature < 0 or not 0 < top_p <= 1:
        raise ValueError("Invalid temperature or top_p")
    if top_k is not None and top_k < 1:
        raise ValueError("top_k must be positive")
    if temperature == 0:
        return logits.argmax(dim=-1, keepdim=True)
    z = logits / temperature
    if top_k is not None:
        values, indices = z.topk(min(top_k, z.size(-1)), dim=-1)
        z = torch.full_like(z, float("-inf")).scatter(-1, indices, values)
    if top_p < 1:
        sorted_z, indices = z.sort(dim=-1, descending=True)
        cumulative = sorted_z.softmax(-1).cumsum(-1)
        remove = cumulative >= top_p
        remove[..., 1:] = remove[..., :-1].clone()
        remove[..., 0] = False
        sorted_z = sorted_z.masked_fill(remove, float("-inf"))
        z = torch.full_like(z, float("-inf")).scatter(-1, indices, sorted_z)
    return torch.multinomial(z.softmax(-1), 1)

if __name__ == "__main__":
    torch.manual_seed(42)
    logits = torch.tensor([[4., 3., 2., 1.]]).repeat(1000, 1)
    for temp, k, p in [(0., None, 1.), (0.5, None, 1.),
                       (1., 2, 1.), (1., None, 0.8)]:
        ids = sample_next(logits, temp, k, p).flatten()
        print(temp, k, p, torch.bincount(ids, minlength=4).tolist())
        if k == 2:
            assert ids.max() <= 1
