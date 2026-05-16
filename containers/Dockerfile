FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY framework/requirements.txt framework/requirements.txt
COPY framework-mcp/requirements.txt framework-mcp/requirements.txt

WORKDIR /app/framework-mcp
RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt

WORKDIR /app
COPY framework framework
COPY framework-mcp framework-mcp

WORKDIR /app/framework-mcp

EXPOSE 8000 8001

CMD ["python", "launch_servers.py", "--host", "0.0.0.0", "--mcp-port", "8000", "--openai-port", "8001", "--no-api-key"]
