FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
RUN pip install "metrecept-sdk[mcp]" && useradd -m app
USER app
ENTRYPOINT ["metrecept-mcp"]
