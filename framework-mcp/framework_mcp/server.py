from mcp.server.fastmcp import FastMCP

from .simulation_runner import run_framework_simulation


def create_mcp(host: str = "127.0.0.1", port: int = 8000) -> FastMCP:
    return FastMCP(
        "framework-simulation",
        host=host,
        port=port,
        stateless_http=True,
        json_response=True,
    )


def run_simulation(scenario_path: str) -> dict:
    """Run a YAML simulation scenario and return its frames."""
    return run_framework_simulation(scenario_path)


def register_tools(server: FastMCP) -> FastMCP:
    server.tool()(run_simulation)
    return server


mcp = register_tools(create_mcp())


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Run the framework simulation MCP server.")
    parser.add_argument(
        "--transport",
        choices=("streamable-http", "stdio", "sse"),
        default="streamable-http",
        help="MCP transport to use. Defaults to streamable-http for agent integrations.",
    )
    parser.add_argument("--host", default="127.0.0.1", help="Host for HTTP transports.")
    parser.add_argument("--port", type=int, default=8000, help="Port for HTTP transports.")
    args = parser.parse_args()

    register_tools(create_mcp(host=args.host, port=args.port)).run(transport=args.transport)


if __name__ == "__main__":
    main()
