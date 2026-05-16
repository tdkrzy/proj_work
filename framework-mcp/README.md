# Framework MCP Server

An MCP server that exposes the sibling YAML simulation framework as a tool.

## Install

From this directory:

```powershell
python -m pip install -r requirements.txt
```

## Run Over HTTP

```powershell
python -m framework_mcp.server
```

By default this starts the server with MCP Streamable HTTP transport. MCP
clients connect to:

```text
http://localhost:8000/mcp
```

Use this mode for agentic frameworks that connect to MCP servers by URL.

You can choose a different HTTP port:

```powershell
python -m framework_mcp.server --port 8000
```

## Run Both HTTP Endpoints

To launch the standard MCP server and the OpenAI-compatible `mcpo` endpoint
together on different ports:

```powershell
python launch_servers.py --no-api-key
```

By default this starts:

```text
http://localhost:8000/mcp
http://localhost:8001
```

OpenAPI docs for the `mcpo` endpoint are available at:

```text
http://localhost:8001/docs
```

You can override the ports:

```powershell
python launch_servers.py --mcp-port 8000 --openai-port 8001 --api-key top-secret
```

## Run As OpenAPI

For clients that expect OpenAI-compatible tool integrations through an OpenAPI
server, run the MCP server through `mcpo`:

```powershell
python openai_server.py --api-key top-secret
```

This launches `mcpo` on:

```text
http://localhost:8000
```

OpenAPI docs are available at:

```text
http://localhost:8000/docs
```

The launcher wraps this MCP server command internally:

```powershell
python -m framework_mcp.server --transport stdio
```

You can also run without a bearer token during local development:

```powershell
python openai_server.py --no-api-key
```

## Run Over Stdio

Some MCP hosts spawn servers as subprocesses and communicate over stdin/stdout.
For those hosts, run:

```powershell
python -m framework_mcp.server --transport stdio
```

In stdio mode, the console waiting for input is expected. Do not type into that
console manually; the MCP client owns the process and sends JSON-RPC messages.

## Inspect

After starting the HTTP server in one terminal, you can test it with the MCP
Inspector in another:

```powershell
npx -y @modelcontextprotocol/inspector
```

Connect the inspector to:

```text
http://localhost:8000/mcp
```

## Tool

### `run_simulation`

Runs a simulation scenario through the sibling `framework` project.

Arguments:

- `scenario_path`: Path to a YAML simulation file. Relative paths are resolved
  from the repository root, then from the `framework` directory.

Returns:

```json
{
  "frames": [
    {
      "time": 0.0,
      "positions": {
        "rover": {"x": 0.0, "y": 0.0, "z": 0.0}
      }
    }
  ]
}
```
