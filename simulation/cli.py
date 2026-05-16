import argparse
import json
from pathlib import Path
from typing import Sequence

from .config import load_config
from .engine import Simulation


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run a YAML-driven entity simulation.")
    parser.add_argument("input", type=Path, help="Path to a YAML simulation file.")
    parser.add_argument(
        "--format",
        choices=("table", "json"),
        default="table",
        help="Output format.",
    )
    args = parser.parse_args(argv)

    config = load_config(args.input)
    frames = Simulation(config).run()

    if args.format == "json":
        print(json.dumps([frame.to_dict() for frame in frames], indent=2))
    else:
        _print_table(frames)

    return 0


def _print_table(frames) -> None:
    print("time\tentity\tx\ty\tz")
    for frame in frames:
        for entity_name, position in frame.positions.items():
            print(
                f"{frame.time:g}\t{entity_name}\t"
                f"{position.x:g}\t{position.y:g}\t{position.z:g}"
            )

