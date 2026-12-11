# Building an LLM from Scratch

A practical, English-language course using Python and PyTorch. Start with a character-level bigram and progressively build toward a GPT-style Transformer.

**Current release:** lessons 01–16, through learned positional embeddings. Attention and the Transformer are planned, not implemented yet.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run all commands from the repository root, with the virtual environment active. In PyCharm, use the existing `.venv/bin/python` interpreter. CPU is sufficient for every current lesson; the setup script checks MPS support on Apple Silicon.

## Course

Each lesson has its own English-language PDF with theory, mathematics, runnable code, interpretation and an experiment. Read the PDFs in order and run the matching Python modules from the repository root.

| Lesson (PDF) | Python source | Run from the repository root |
|---|---|---|
| [01. Environment Setup](docs/lesson_01_setup.pdf) | [Python](lessons/lesson_01_setup.py) | `python -m lessons.lesson_01_setup` |
| [02. Character-Level Tokenization](docs/lesson_02_tokenizer.pdf) | [Python](lessons/lesson_02_tokenizer.py) | `python -m lessons.lesson_02_tokenizer` |
| [03. Preparing Training Data](docs/lesson_03_training_data.pdf) | [Python](lessons/lesson_03_training_data.py) | `python -m lessons.lesson_03_training_data` |
| [04. Weights, Logits, Softmax and Sampling](docs/lesson_04_bigram.pdf) | [Python](lessons/lesson_04_bigram.py) | `python -m lessons.lesson_04_bigram` |
| [05. Cross-Entropy Loss](docs/lesson_05_loss.pdf) | [Python](lessons/lesson_05_loss.py) | `python -m lessons.lesson_05_loss` |
| [06. Backpropagation](docs/lesson_06_backpropagation.pdf) | [Python](lessons/lesson_06_backpropagation.py) | `python -m lessons.lesson_06_backpropagation` |
| [07. Gradient Descent](docs/lesson_07_gradient_descent.pdf) | [Python](lessons/lesson_07_gradient_descent.py) | `python -m lessons.lesson_07_gradient_descent` |
| [08. The Training Loop](docs/lesson_08_train_bigram.pdf) | [Python](lessons/lesson_08_train_bigram.py) | `python -m lessons.lesson_08_train_bigram` |
| [09. Saving, Loading and Inference](docs/lesson_09_inference.pdf) | [Python](lessons/lesson_09_inference.py) | `python -m lessons.lesson_09_inference` |
| [10. Autoregressive Text Generation and Streaming](docs/lesson_10_generation.pdf) | [Python](lessons/lesson_10_generation.py) | `python -m lessons.lesson_10_generation` |
| [11. Token Embeddings](docs/lesson_11_embeddings.pdf) | [Python](lessons/lesson_11_embeddings.py) | `python -m lessons.lesson_11_embeddings` |
| [12. Linear Layers, Weights and Biases](docs/lesson_12_linear_layer.pdf) | [Python](lessons/lesson_12_linear_layer.py) | `python -m lessons.lesson_12_linear_layer` |
| [13. Training Multiple Parameter Sets](docs/lesson_13_embedding_training.pdf) | [Python](lessons/lesson_13_embedding_training.py) | `python -m lessons.lesson_13_embedding_training` |
| [14. Reusable Models, SGD and Full Training](docs/lesson_14_embedding_model.pdf) | [Python](lessons/lesson_14_embedding_model.py) | `python -m lessons.lesson_14_embedding_model` |
| [15. Saving and Testing the Embedding Model](docs/lesson_15_embedding_inference.pdf) | [Python](lessons/lesson_15_embedding_inference.py) | `python -m lessons.lesson_15_embedding_inference` |
| [16. Positional Embeddings](docs/lesson_16_positional_embeddings.pdf) | [Python](lessons/lesson_16_positional_embeddings.py) | `python -m lessons.lesson_16_positional_embeddings` |

Lessons 09 and 10 require the checkpoint produced by lesson 08. Lesson 15 requires the checkpoint from lesson 14. The interactive scripts expect one character from the course vocabulary. Model checkpoints are intentionally ignored by Git.

## Next modules (planned)

- Self-attention: context windows, Q/K/V, causal masks, scaled dot-product attention, multi-head attention.
- Transformer: feed-forward layers, activations, residual connections, layer normalization and GPT architecture.
- Mini-GPT training: real datasets, batches, validation, AdamW, MPS, improved tokenization and generation controls.

The examples fit a tiny training phrase and are not a production LLM. Numeric output may differ across PyTorch versions and hardware.
