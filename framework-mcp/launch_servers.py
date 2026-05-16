import argparse
import os
import shutil
import signal
import subprocess
import sys
import time


def build_mcpo_command(args: argparse.Namespace) -> list[str]:
    mcpo_command = shutil.which("mcpo")
    command = [mcpo_command] if mcpo_command else [sys.executable, "-m", "mcpo"]
    command.extend(
        [
            "--host",
            args.host,
            "--port",
            str(args.openai_port),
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
    return command


def terminate(processes: list[subprocess.Popen]) -> None:
    live_processes = [process for process in processes if process.poll() is None]
    for process in live_processes:
        process.terminate()

    deadline = time.time() + 5
    for process in live_processes:
        remaining = max(0, deadline - time.time())
        try:
            process.wait(timeout=remaining)
        except subprocess.TimeoutExpired:
            process.kill()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Launch the framework MCP server and mcpo OpenAI-compatible endpoint."
    )
    parser.add_argument("--host", default="127.0.0.1", help="Host for both HTTP servers.")
    parser.add_argument("--mcp-port", type=int, default=8000, help="Port for the MCP server.")
    parser.add_argument(
        "--openai-port",
        type=int,
        default=8001,
        help="Port for the mcpo OpenAI-compatible server.",
    )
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

    mcp_command = [
        args.python,
        "-m",
        "framework_mcp.server",
        "--host",
        args.host,
        "--port",
        str(args.mcp_port),
    ]
    mcpo_command = build_mcpo_command(args)
    processes: list[subprocess.Popen] = []

    def handle_signal(signum: int, _frame: object) -> None:
        terminate(processes)
        raise SystemExit(128 + signum)

    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, handle_signal)
    signal.signal(signal.SIGINT, handle_signal)

    print(f"MCP server: http://{args.host}:{args.mcp_port}/mcp")
    print(f"OpenAI-compatible server: http://{args.host}:{args.openai_port}")
    print(f"OpenAI-compatible docs: http://{args.host}:{args.openai_port}/docs")

    try:
        processes.append(subprocess.Popen(mcp_command))
        processes.append(subprocess.Popen(mcpo_command))

        while True:
            for process in processes:
                return_code = process.poll()
                if return_code is not None:
                    terminate(processes)
                    return return_code
            time.sleep(0.5)
    finally:
        terminate(processes)


if __name__ == "__main__":
    raise SystemExit(main())
