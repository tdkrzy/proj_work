import textwrap

import pytest

from simulation.config import ConfigError, load_config
from simulation.engine import Simulation


def test_load_config_and_run_simulation(tmp_path):
    scenario = tmp_path / "scenario.yaml"
    scenario.write_text(
        textwrap.dedent(
            """
            simulation:
              start_time: 2
              end_time: 4
              time_step: 1
            entities:
              - name: ship
                location: {x: 10, y: 0, z: 1}
                velocity: [2, 3, -0.5]
            """
        ),
        encoding="utf-8",
    )

    config = load_config(scenario)
    frames = Simulation(config).run()

    assert [frame.time for frame in frames] == [2, 3, 4]
    assert frames[0].positions["ship"].to_dict() == {"x": 10.0, "y": 0.0, "z": 1.0}
    assert frames[2].positions["ship"].to_dict() == {"x": 14.0, "y": 6.0, "z": 0.0}


def test_rejects_invalid_time_range(tmp_path):
    scenario = tmp_path / "scenario.yaml"
    scenario.write_text(
        textwrap.dedent(
            """
            simulation:
              start_time: 10
              end_time: 0
            entities:
              - name: rover
                location: [0, 0]
                velocity: [1, 1]
            """
        ),
        encoding="utf-8",
    )

    with pytest.raises(ConfigError, match="end_time"):
        load_config(scenario)


def test_rejects_duplicate_entity_names(tmp_path):
    scenario = tmp_path / "scenario.yaml"
    scenario.write_text(
        textwrap.dedent(
            """
            simulation:
              start_time: 0
              end_time: 1
            entities:
              - name: rover
                location: [0, 0]
                velocity: [1, 1]
              - name: rover
                location: [1, 1]
                velocity: [0, 0]
            """
        ),
        encoding="utf-8",
    )

    with pytest.raises(ConfigError, match="unique"):
        load_config(scenario)

