from pathlib import Path
import sys


REPO_ROOT = Path(__file__).resolve().parents[2]
FRAMEWORK_ROOT = REPO_ROOT / "framework"

if str(FRAMEWORK_ROOT) not in sys.path:
    sys.path.insert(0, str(FRAMEWORK_ROOT))

from simulation.config import load_config  # noqa: E402
from simulation.engine import Simulation  # noqa: E402


def run_framework_simulation(scenario_path: str) -> dict:
    input_path = resolve_scenario_path(scenario_path)
    config = load_config(input_path)
    frames = Simulation(config).run()
    return {"frames": [frame.to_dict() for frame in frames]}


def resolve_scenario_path(scenario_path: str) -> Path:
    path = Path(scenario_path).expanduser()
    candidates = [path]

    if not path.is_absolute():
        candidates = [
            REPO_ROOT / path,
            FRAMEWORK_ROOT / path,
        ]

    for candidate in candidates:
        if candidate.is_file():
            return candidate

    checked = ", ".join(str(candidate) for candidate in candidates)
    raise FileNotFoundError(f"scenario_path does not exist. Checked: {checked}")
