# Building an LLM from Scratch

A practical, English-language course using Python and PyTorch. Start with a character-level bigram and progressively build toward a GPT-style Transformer.

**Current release:** lessons 01–44. Build a causal decoder-only GPT from scratch, then explore dataset training, BPE, evaluation and a toy instruction-tuned chat interface.

## Run with GitHub Codespaces or locally

[**Open in GitHub Codespaces**](https://codespaces.new/itakamkdot/llm-from-scratch?ref=main) · [GitHub Codespaces documentation](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository)

1. Sign in to GitHub and create a codespace (or choose **Code → Codespaces → Create codespace on main** on the GitHub repo).
2. Wait for the initial build to download the Python 3.12 image and CPU-only PyTorch dependencies. Open the integrated terminal and, from the repository root, run:

   ```bash
   python -m lessons.lesson_01_setup
   ```

3. Continue with the commands in the lesson tables below. Run prerequisite training lessons in the same codespace so later lessons can read the checkpoints left in `checkpoints/`. Stop the codespace when you're done to avoid using GitHub compute time.

To use the **same container on your own machine**, install Docker and the [VS Code Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers), then run:

```bash
git clone https://github.com/itakamkdot/llm-from-scratch.git
cd llm-from-scratch
code .
```

In VS Code, run **Dev Containers: Reopen in Container** from the Command Palette. Use the same lesson commands. Codespaces runs on GitHub's machines; this Docker option runs on your machine. Both use CPU PyTorch; if you want native Apple MPS or CUDA, use the Python setup below instead.

### Local Python without Docker

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run all commands from the repository root, with the virtual environment active. In PyCharm, use the existing `.venv/bin/python` interpreter. CPU is sufficient for the default demonstrations; lesson 38 also supports MPS and CUDA.

## Course

### Lessons 01–16 — Foundations, Bigram and Embeddings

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

### Module 4 — Self-Attention

| Lesson (PDF) | Python source | Run from the repository root |
|---|---|---|
| [17. Context Window](docs/lesson_17_context_window.pdf) | [Python](lessons/lesson_17_context_window.py) | `python -m lessons.lesson_17_context_window` |
| [18. Context Aggregation](docs/lesson_18_context_aggregation.pdf) | [Python](lessons/lesson_18_context_aggregation.py) | `python -m lessons.lesson_18_context_aggregation` |
| [19. Dot Product and Similarity](docs/lesson_19_dot_product.pdf) | [Python](lessons/lesson_19_dot_product.py) | `python -m lessons.lesson_19_dot_product` |
| [20. Query, Key and Value](docs/lesson_20_query_key_value.pdf) | [Python](lessons/lesson_20_query_key_value.py) | `python -m lessons.lesson_20_query_key_value` |
| [21. Attention Scores](docs/lesson_21_attention_scores.pdf) | [Python](lessons/lesson_21_attention_scores.py) | `python -m lessons.lesson_21_attention_scores` |
| [22. Causal Masking](docs/lesson_22_causal_masking.pdf) | [Python](lessons/lesson_22_causal_masking.py) | `python -m lessons.lesson_22_causal_masking` |
| [23. Scaled Dot-Product Attention](docs/lesson_23_scaled_attention.pdf) | [Python](lessons/lesson_23_scaled_attention.py) | `python -m lessons.lesson_23_scaled_attention` |
| [24. Multi-Head Attention](docs/lesson_24_multi_head_attention.pdf) | [Python](lessons/lesson_24_multi_head_attention.py) | `python -m lessons.lesson_24_multi_head_attention` |

### Module 5 — Transformer Architecture

| Lesson (PDF) | Python source | Run from the repository root |
|---|---|---|
| [25. Feed-Forward Neural Networks](docs/lesson_25_feed_forward.pdf) | [Python](lessons/lesson_25_feed_forward.py) | `python -m lessons.lesson_25_feed_forward` |
| [26. Activation Functions: ReLU and GELU](docs/lesson_26_activations.pdf) | [Python](lessons/lesson_26_activations.py) | `python -m lessons.lesson_26_activations` |
| [27. Residual Connections](docs/lesson_27_residual_connections.pdf) | [Python](lessons/lesson_27_residual_connections.py) | `python -m lessons.lesson_27_residual_connections` |
| [28. Layer Normalization](docs/lesson_28_layer_normalization.pdf) | [Python](lessons/lesson_28_layer_normalization.py) | `python -m lessons.lesson_28_layer_normalization` |
| [29. Dropout](docs/lesson_29_dropout.pdf) | [Python](lessons/lesson_29_dropout.py) | `python -m lessons.lesson_29_dropout` |
| [30. Building a Transformer Block](docs/lesson_30_transformer_block.pdf) | [Python](lessons/lesson_30_transformer_block.py) | `python -m lessons.lesson_30_transformer_block` |
| [31. Stacking Transformer Blocks](docs/lesson_31_stacking_blocks.pdf) | [Python](lessons/lesson_31_stacking_blocks.py) | `python -m lessons.lesson_31_stacking_blocks` |
| [32. Building Our GPT Model](docs/lesson_32_gpt_model.pdf) | [Python](lessons/lesson_32_gpt_model.py) | `python -m lessons.lesson_32_gpt_model` |
| [33. Training and Generating Text with GPT](docs/lesson_33_train_gpt.pdf) | [Python](lessons/lesson_33_train_gpt.py) | `python -m lessons.lesson_33_train_gpt` |

### Module 6 — Training and Optimization

| Lesson (PDF) | Python source | Run from the repository root |
|---|---|---|
| [34. Working with Real Datasets](docs/lesson_34_datasets.pdf) | [Python](lessons/lesson_34_datasets.py) | `python -m lessons.lesson_34_datasets` |
| [35. Training and Validation Splits](docs/lesson_35_validation_split.pdf) | [Python](lessons/lesson_35_validation_split.py) | `python -m lessons.lesson_35_validation_split` |
| [36. Batch Training](docs/lesson_36_batch_training.pdf) | [Python](lessons/lesson_36_batch_training.py) | `python -m lessons.lesson_36_batch_training` |
| [37. Adam and AdamW Optimizers](docs/lesson_37_adamw.pdf) | [Python](lessons/lesson_37_adamw.py) | `python -m lessons.lesson_37_adamw` |
| [38. GPU Acceleration and Dataset Training](docs/lesson_38_gpu_training.pdf) | [Python](lessons/lesson_38_gpu_training.py) | `python -m lessons.lesson_38_gpu_training` |
| [39. Advanced Tokenization: Byte-Pair Encoding](docs/lesson_39_bpe.pdf) | [Python](lessons/lesson_39_bpe.py) | `python -m lessons.lesson_39_bpe` |
| [40. Hyperparameters and Model Scaling](docs/lesson_40_model_scaling.pdf) | [Python](lessons/lesson_40_model_scaling.py) | `python -m lessons.lesson_40_model_scaling` |
| [41. Temperature, Top-K and Top-P Sampling](docs/lesson_41_sampling.pdf) | [Python](lessons/lesson_41_sampling.py) | `python -m lessons.lesson_41_sampling` |
| [42. Model Evaluation and Overfitting](docs/lesson_42_model_evaluation.pdf) | [Python](lessons/lesson_42_model_evaluation.py) | `python -m lessons.lesson_42_model_evaluation` |
| [43. Instruction Fine-Tuning](docs/lesson_43_instruction_tuning.pdf) | [Python](lessons/lesson_43_instruction_tuning.py) | `python -m lessons.lesson_43_instruction_tuning` |
| [44. Building a Chat Interface](docs/lesson_44_chat_interface.pdf) | [Python](lessons/lesson_44_chat_interface.py) | `python -m lessons.lesson_44_chat_interface --demo` |

## Dataset training and chat

The bundled `data/excerpt.txt` is a short public-domain excerpt, suitable only for an offline smoke test. To train on your own legally usable UTF-8 text:

```bash
python -m lessons.lesson_38_gpu_training --text /path/to/book.txt --steps 200 --device auto
```

Use `--device cpu` or `--device mps` to select the device explicitly. The default training example writes `checkpoints/mini_gpt.pt`. Lesson 39 is a separate BPE experiment; existing character-level checkpoints are not compatible with BPE token IDs.

For the toy chat model, run these commands in order:

```bash
python -m lessons.lesson_43_instruction_tuning
python -m lessons.lesson_44_chat_interface --demo
python -m lessons.lesson_44_chat_interface
```

Lesson 43 pretrains a separate model on tiny factual text and fine-tunes four question-answer pairs. Lesson 44 loads its checkpoint; it is a single-turn terminal demo, not a general-purpose assistant. Never rely on it for factual answers. Generated checkpoints are intentionally excluded from Git. Numerical results vary by backend and PyTorch version.

## Verification

All 28 new scripts (17–44) were smoke-tested on CPU with PyTorch 2.10.0; lesson 44 was run with `--demo` after lesson 43. MPS and CUDA were not tested. No pretrained model weights or external AI APIs are used.
