# Coverage Policy Assistant: FastAPI demo with the corpus and the hybrid index built in.
#   docker build -t coverage-assistant .
#   docker run --rm -p 127.0.0.1:8000:8000 -e ANTHROPIC_API_KEY coverage-assistant
# then open http://localhost:8000. /search works without credentials; /ask needs them.
FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
WORKDIR /app
ENV UV_SYSTEM_PYTHON=1 \
    UV_NO_CACHE=1 \
    HF_HOME=/app/.hf \
    PYTHONUNBUFFERED=1

# Dependencies from the lock file, with CPU-only PyTorch: the locked Linux build pulls the CUDA
# libraries (several GB) that a CPU container never uses.
COPY pyproject.toml uv.lock README.md ./
RUN uv export --frozen --no-hashes --no-dev --extra llm --extra hybrid --extra api --no-emit-project \
        | grep -v -E '^(nvidia-|cuda-|triton)' > /tmp/requirements.txt \
 && TORCH=$(grep -E '^torch==' /tmp/requirements.txt | cut -d';' -f1) \
 && uv pip install --index-url https://download.pytorch.org/whl/cpu "$TORCH" \
 && uv pip install -r /tmp/requirements.txt

# Editable install so the package finds prompts/ and data/ under /app.
COPY src ./src
COPY prompts ./prompts
RUN uv pip install --no-deps -e .

# Build the corpus at image build time: download the NCDs from the CMS Coverage API, chunk them,
# and embed every chunk, so the container starts ready. The NCDs are whatever CMS serves on the
# day of the build, so they can differ from the corpus the evals were run on.
RUN coverage ingest && coverage chunk \
 && python -c "from pathlib import Path; from coverage_assistant.chunking import read_chunks; from coverage_assistant.retrieval import build_retriever; build_retriever('hybrid', read_chunks(Path('data/processed/chunks.jsonl')), cache_dir=Path('data/processed'))"

RUN useradd --create-home app && mkdir -p logs && chown -R app:app /app
USER app
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')" || exit 1
CMD ["uvicorn", "coverage_assistant.api:app", "--host", "0.0.0.0", "--port", "8000"]
