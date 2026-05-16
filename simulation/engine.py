from dataclasses import dataclass

from .config import SimulationConfig
from .models import Vector3


@dataclass(frozen=True)
class SimulationFrame:
    time: float
    positions: dict[str, Vector3]

    def to_dict(self) -> dict:
        return {
            "time": self.time,
            "positions": {
                name: position.to_dict() for name, position in self.positions.items()
            },
        }


class Simulation:
    def __init__(self, config: SimulationConfig) -> None:
        self.config = config

    def run(self) -> list[SimulationFrame]:
        frames: list[SimulationFrame] = []
        time = self.config.start_time
        epsilon = self.config.time_step / 1_000_000

        while time <= self.config.end_time + epsilon:
            frames.append(self.frame_at(time))
            time += self.config.time_step

        return frames

    def frame_at(self, time: float) -> SimulationFrame:
        elapsed = time - self.config.start_time
        positions = {
            entity.name: entity.location + (entity.velocity * elapsed)
            for entity in self.config.entities
        }
        return SimulationFrame(time=time, positions=positions)

