import argparse

from mcp.server.fastmcp import FastMCP

from .simulation_runner import run_framework_simulation


mcp = FastMCP(
    "framework-simulation",
    stateless_http=True,
    json_response=True,
)


@mcp.tool()
def run_simulation(scenario_path: str) -> dict:
    """Run a YAML simulation scenario and return its frames."""
    return run_framework_simulation(scenario_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the framework simulation MCP server.")
    parser.add_argument(
        "--transport",
        choices=("streamable-http", "stdio", "sse"),
        default="streamable-http",
        help="MCP transport to use. Defaults to streamable-http for agent integrations.",
    )
    args = parser.parse_args()

    mcp.run(transport=args.transport)


if __name__ == "__main__":
    main()
