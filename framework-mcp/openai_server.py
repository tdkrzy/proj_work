import argparse
import os
import shutil
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Expose the framework MCP server as an OpenAPI-compatible HTTP server via mcpo."
    )
    parser.add_argument("--host", default="127.0.0.1", help="Host for the OpenAPI proxy.")
    parser.add_argument("--port", type=int, default=8000, help="Port for the OpenAPI proxy.")
    parser.add_argument(
        "--api-key",
        default=os.environ.get("FRAMEWORK_MCPO_API_KEY"),
        help="Bearer token required by mcpo. Defaults to FRAMEWORK_MCPO_API_KEY.",
    )
    parser.add_argument(
        "--no-api-key",
        action="store_true",
        help="Run mcpo without requiring an API key.",
    )
    parser.add_argument(
        "--python",
        default=sys.executable,
        help="Python executable used to launch framework_mcp.server.",
    )
    args = parser.parse_args()

    mcpo_command = shutil.which("mcpo")
    command = [mcpo_command] if mcpo_command else [sys.executable, "-m", "mcpo"]
    command.extend(
        [
            "--host",
            args.host,
            "--port",
            str(args.port),
        ]
    )

    if args.api_key and not args.no_api_key:
        command.extend(["--api-key", args.api_key])

    command.extend(
        [
            "--",
            args.python,
            "-m",
            "framework_mcp.server",
            "--transport",
            "stdio",
        ]
    )

    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())

