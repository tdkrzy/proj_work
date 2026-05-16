# Containers

Container support for running both framework MCP endpoints:

- Standard MCP endpoint: `http://localhost:8000/mcp`
- OpenAI-compatible `mcpo` endpoint: `http://localhost:8001`
- `mcpo` OpenAPI docs: `http://localhost:8001/docs`
- vLLM OpenAI-compatible model endpoint: `http://localhost:8043/v1`
- Open WebUI: `http://localhost:3000`

## Build And Launch

From this directory:

```powershell
docker compose up --build
```

This builds the `framework-mcp:local` image from the repository root and starts
the MCP, `mcpo`, vLLM, and Open WebUI containers. The compose file publishes
ports `8000`, `8001`, `8043`, and `3000` so the endpoints and web UI are
available from the host machine.

## Stop

Press `Ctrl+C` in the compose terminal, or run:

```powershell
docker compose down
```

## Build Only

```powershell
docker compose build
```

## Run The Image Directly

The launch command lives in the Dockerfile `CMD`, so the built image can also be
run directly:

```powershell
docker run --rm -p 8000:8000 -p 8001:8001 framework-mcp:local
```

## Ports

The container runs `launch_servers.py` with:

```text
--host 0.0.0.0 --mcp-port 8000 --openai-port 8001 --no-api-key
```

Binding to `0.0.0.0` makes both endpoints reachable through the published host
ports.

Open WebUI runs from the upstream `ghcr.io/open-webui/open-webui:main` image.
Its container port `8080` is published on host port `3000`.

Open WebUI is configured to use the vLLM model endpoint at
`http://vllm-launcher:8000/v1` and the `mcpo` tool server at
`http://framework-mcp:8001/openapi.json` inside the Compose network.

Open WebUI is also configured with `ENABLE_PERSISTENT_CONFIG=False` so these
Compose environment values are used on restart instead of stale settings saved
inside the `open-webui` volume.

## vLLM Model

The `vllm-launcher` service runs:

```text
vllm/vllm-openai:latest
```

with the local model mounted read-only from:

```text
C:/Users/tdkrz/models/qwen3-4b-awq
```

The model is served as `qwen3-4b` with tool calling enabled:

```text
--enable-auto-tool-choice --tool-call-parser hermes
```

The vLLM launch settings are tuned for lower memory use:

```text
--max-model-len 4096 --max-num-seqs 1 --gpu-memory-utilization 0.80
```

The vLLM container requires Docker GPU support. It is configured with:

```text
gpus: all
ipc: host
```

Open WebUI waits for the vLLM health endpoint before starting, because model
loading can take a while.
