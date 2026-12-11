import torch

if __name__ == "__main__":
    print("PyTorch:", torch.__version__)
    print("MPS available:", torch.backends.mps.is_available())
    print("CPU tensor:", torch.rand(2, 3))
