# LLM from Scratch Lab

An independent, in-browser companion to [javixeneize/llm-from-scratch](https://github.com/javixeneize/llm-from-scratch). Its 44 original, Python-standard-library labs follow the upstream course topics and link to the author’s PDFs. It does not reproduce those PDFs, upstream source, data, weights, checkpoints, or native PyTorch training. The GPU lesson is a CPU-sized model of relevant performance tradeoffs; run the original course for CUDA/MPS.

Choose a lesson, edit its Python, and click **Run Python**. A successful run marks the lesson complete. Drafts and progress are browser-local. The first run fetches the runtime; no packages or Python installation are required on the device. Pasting unfamiliar Python is not recommended.

## Runtimes

- **WebContainer:** The client mounts a pinned Pyodide distribution and a runner in StackBlitz’s WebContainer filesystem, then spawns Node inside the WebContainer. The Node process executes real CPython compiled to Wasm through Pyodide, not native Linux Python. No code is sent to the Pages Worker for execution.
- **Python worker:** On browsers without WebContainer support, a separate browser Web Worker runs CPython/Wasm directly. The UI identifies which engine ran the code. Use **WebContainer only** to test the named backend without fallback.
- The Pages Worker sets COOP and COEP on its own HTTP responses. Open the deployed site in a top-level tab for WebContainer compatibility. CSP, framing, storage settings and browser support can vary. Use desktop Chromium for the primary path. Do not disable browser protections.
- The first run needs access to StackBlitz (WebContainer only) and jsDelivr (pinned runtime files). There is no server execution, model API, or analytics.

## Development

Run `npm test` with Node 22+ and Python 3.10+. This builds and tests the Worker and smoke-tests the 44 Python starters. Run `npm run dev` after building and open http://localhost:8787. The local worker sets the isolation headers. The `.openai/hosting.json` manifest is optional for local use and belongs to the deployer's own Sites project.

This folder can be proposed as a self-contained upstream addition without modifying its existing Python examples, PDFs or installation instructions. The deployment project ID is not part of the proposed change.
