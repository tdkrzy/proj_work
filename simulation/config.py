from pathlib import Path
from typing import Any

import yaml

from .models import Entity, Vector3


class ConfigError(ValueError):
    """Raised when a YAML input file is missing required simulation data."""


class SimulationConfig:
    def __init__(
        self,
        start_time: float,
        end_time: float,
        time_step: float,
        entities: list[Entity],
    ) -> None:
        if end_time < start_time:
            raise ConfigError("simulation.end_time must be greater than or equal to start_time")
        if time_step <= 0:
            raise ConfigError("simulation.time_step must be greater than 0")
        if not entities:
            raise ConfigError("at least one entity is required")

        self.start_time = start_time
        self.end_time = end_time
        self.time_step = time_step
        self.entities = entities


def load_config(path: str | Path) -> SimulationConfig:
    input_path = Path(path)
    with input_path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise ConfigError("YAML root must be a mapping")

    simulation = _required_mapping(data, "simulation")
    entities_data = data.get("entities")
    if not isinstance(entities_data, list):
        raise ConfigError("entities must be a list")

    start_time = _required_number(simulation, "start_time")
    end_time = _required_number(simulation, "end_time")
    time_step = _number(simulation.get("time_step", 1), "simulation.time_step")

    entities = [_parse_entity(item, index) for index, item in enumerate(entities_data)]
    _validate_unique_names(entities)

    return SimulationConfig(start_time, end_time, time_step, entities)


def _parse_entity(data: Any, index: int) -> Entity:
    if not isinstance(data, dict):
        raise ConfigError(f"entities[{index}] must be a mapping")

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ConfigError(f"entities[{index}].name must be a non-empty string")

    return Entity(
        name=name,
        location=_parse_vector(data.get("location"), f"entities[{index}].location"),
        velocity=_parse_vector(data.get("velocity"), f"entities[{index}].velocity"),
    )


def _parse_vector(value: Any, field: str) -> Vector3:
    if isinstance(value, dict):
        return Vector3(
            x=_number(value.get("x", 0), f"{field}.x"),
            y=_number(value.get("y", 0), f"{field}.y"),
            z=_number(value.get("z", 0), f"{field}.z"),
        )

    if isinstance(value, list) and len(value) in (2, 3):
        z = value[2] if len(value) == 3 else 0
        return Vector3(
            x=_number(value[0], f"{field}[0]"),
            y=_number(value[1], f"{field}[1]"),
            z=_number(z, f"{field}[2]"),
        )

    raise ConfigError(f"{field} must be an object with x/y/z or a list of 2 or 3 numbers")


def _required_mapping(data: dict[str, Any], key: str) -> dict[str, Any]:
    value = data.get(key)
    if not isinstance(value, dict):
        raise ConfigError(f"{key} must be a mapping")
    return value


def _required_number(data: dict[str, Any], key: str) -> float:
    if key not in data:
        raise ConfigError(f"simulation.{key} is required")
    return _number(data[key], f"simulation.{key}")


def _number(value: Any, field: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ConfigError(f"{field} must be a number")
    return float(value)


def _validate_unique_names(entities: list[Entity]) -> None:
    names = [entity.name for entity in entities]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        raise ConfigError(f"entity names must be unique: {', '.join(duplicates)}")

