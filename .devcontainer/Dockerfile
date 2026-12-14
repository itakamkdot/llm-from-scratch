FROM python:3.12-slim-bookworm

# Tools needed by VS Code and Git in the development container.
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl git libgomp1 openssh-client procps \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid 1000 vscode \
    && useradd --uid 1000 --gid vscode --create-home --shell /bin/bash vscode

ENV VIRTUAL_ENV=/opt/llm-course
ENV PATH="/opt/llm-course/bin:${PATH}"

# Use the official CPU wheel rather than pulling in CUDA dependencies.
RUN python3 -m venv "${VIRTUAL_ENV}" \
    && python -m pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch==2.10.0+cpu \
    && python -m pip install --no-cache-dir numpy==2.3.5 \
    && python -m pip check \
    && python -c "import torch, numpy; assert torch.version.cuda is None"

USER vscode
