# YAML Simulation Framework

A small Python simulation framework that reads entity definitions from a YAML
file and advances them through time using their starting location and velocity.

## Input Format

```yaml
simulation:
  start_time: 0
  end_time: 10
  time_step: 1

entities:
  - name: rover
    location: {x: 0, y: 0, z: 0}
    velocity: {x: 1, y: 0.5, z: 0}
  - name: drone
    location: [10, 4, 2]
    velocity: [-0.5, 0, 0.25]
```

`location` and `velocity` may be either mappings with `x`, `y`, `z` keys or
lists of two or three numbers. Two-dimensional vectors default `z` to `0`.

## Run

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the example:

```powershell
python -m simulation examples/scenario.yaml
```

Emit JSON instead of a table:

```powershell
python -m simulation examples/scenario.yaml --format json
```

