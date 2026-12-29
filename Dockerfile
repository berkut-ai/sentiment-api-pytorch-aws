FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
docke
COPY requirements.txt ./
RUN pip install --upgrade pip && \
    grep -vE '^(torch|nvidia|triton|cuda|accelerate)([=<>!~;[:space:]]|$)' requirements.txt > /tmp/req.txt && \
    pip install --index-url https://download.pytorch.org/whl/cpu torch && \
    pip install -r /tmp/req.txt

ARG MODEL_NAME=distilbert-base-uncased-finetuned-sst-2-english
ENV HF_HOME=/opt/hf_cache \
    MODEL_NAME=${MODEL_NAME}

RUN python -c "import os; from transformers import AutoTokenizer, AutoModelForSequenceClassification; m=os.environ['MODEL_NAME']; AutoTokenizer.from_pretrained(m); AutoModelForSequenceClassification.from_pretrained(m)" && \
    rm -rf /usr/local/lib/python3.12/site-packages/nvidia \
           /usr/local/lib/python3.12/site-packages/triton \
           /usr/local/lib/python3.12/site-packages/cuda*


FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    HF_HOME=/opt/hf_cache \
    HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1 \
    MODEL_NAME=distilbert-base-uncased-finetuned-sst-2-english

WORKDIR /app

RUN useradd --create-home --shell /usr/sbin/nologin appuser

COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --from=builder --chown=appuser:appuser /opt/hf_cache /opt/hf_cache
COPY --chown=appuser:appuser src ./src

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]