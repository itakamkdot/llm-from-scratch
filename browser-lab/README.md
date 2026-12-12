# LLM from Scratch Lab

An independent, in-browser companion to [javixeneize/llm-from-scratch](https://github.com/javixeneize/llm-from-scratch). Its 44 original, Python-standard-library labs follow the upstream course topics and link to the author’s PDFs. It does not reproduce those PDFs, upstream source, data, weights, checkpoints, or native PyTorch training. The GPU lesson is a CPU-sized model of relevant performance tradeoffs; run the original course for CUDA/MPS.

Choose a lesson, edit its Python, and click **Run Python**. A successful run marks the lesson complete. Drafts and progress are browser-local. The first run fetches the runtime; no packages or Python installation are required on the device. Pasting unfamiliar Python is not recommended.

## Runtime

Python runs in a dedicated Web Worker on the learner's device. The worker loads pinned Pyodide (CPython compiled to WebAssembly) from jsDelivr; it is the only execution backend. The first run needs an internet connection to load the runtime. The Pages Worker serves the course files and does not receive or execute learner code. There is no model API or analytics.

## Development

Run `npm test` with Node 22+ and Python 3.10+. This builds and tests the Worker and smoke-tests the 44 Python starters. Run `npm run dev` after building and open http://localhost:8787. The `.openai/hosting.json` manifest is optional for local use and belongs to the deployer's own Sites project.

This folder can be proposed as a self-contained upstream addition without modifying its existing Python examples, PDFs or installation instructions. The deployment project ID is not part of the proposed change.
