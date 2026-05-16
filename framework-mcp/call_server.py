import argparse
import asyncio
import json

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


async def call_run_simulation(url: str, scenario_path: str) -> None:
    async with streamable_http_client(url) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool(
                "run_simulation",
                arguments={"scenario_path": scenario_path},
            )

            if result.structuredContent is not None:
                print(json.dumps(result.structuredContent, indent=2))
                return

            for item in result.content:
                text = getattr(item, "text", None)
                if text is not None:
                    print(text)


def main() -> None:
    parser = argparse.ArgumentParser(description="Call the framework simulation MCP server.")
    parser.add_argument(
        "--url",
        default="http://localhost:8000/mcp",
        help="Streamable HTTP MCP endpoint.",
    )
    parser.add_argument(
        "--scenario-path",
        default="examples/scenario.yaml",
        help="Simulation YAML path to pass to the run_simulation tool.",
    )
    args = parser.parse_args()

    asyncio.run(call_run_simulation(args.url, args.scenario_path))


if __name__ == "__main__":
    main()
