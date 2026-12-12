# LLM from Scratch Lab

This browser viewer uses the original 44 Python scripts and PDF links from [javixeneize/llm-from-scratch](https://github.com/javixeneize/llm-from-scratch/tree/b1e7d3f19f41df1c6e437c73a015fd6d97c00386). Files are loaded directly from a pinned GitHub commit rather than copied into the app. There are no substitute examples.

## Browser compatibility

Lessons 02 (character tokenizer) and 39 (byte-pair encoding) execute locally as Python scripts in a dedicated Web Worker using pinned Pyodide. The 42 lessons that depend on native PyTorch, directly or through a local module, display the original source and PDF but cannot be executed on this site. The original repository describes how to run them with PyTorch. The site does not send any code for server-side execution; user changes and runnable-lesson progress remain browser-local.

## Development

Run `npm test` with Node 22+ and Python 3.10+ to build the worker, validate the catalog and run route tests. Run `npm run dev` after building to preview. A Sites hosting manifest is optional for local use and belongs to the deployer's own site.
