---
title: Verify what runs and test the alert boundary
weight: 4

### FIXED, DO NOT MODIFY
layout: learningpathall
---

## Run the monitor

```bash
docker run --rm monitor:arm64
```

```output
Runtime: Linux/aarch64 (64-bit Python)
ALERT at 15s: 29.2 C
ALERT at 20s: 28.1 C
Readings: 5 | Alerts: 2 | Threshold: 28 C
```

The `Runtime` line comes from Python itself, inside the running container. Image metadata tells you what the image was built for. The runtime line tells you the environment the process actually sees. A good deployment check uses both.

## Test the boundary

The alert rule in `monitor.py` is:

```python
return [reading for reading in readings if reading[1] >= threshold]
```

A rule like this is easy to get wrong by one character: `>` and `>=` only differ when a reading lands exactly on the threshold. The sample data has a reading of exactly 26.0 °C at 10 seconds. Before you run the next command, predict whether it alerts.

```bash
docker run --rm monitor:arm64 --require-arm64 --threshold 26 samples/telemetry.csv
```

```output
Runtime: Linux/aarch64 (64-bit Python)
ALERT at 10s: 26.0 C
ALERT at 15s: 29.2 C
ALERT at 20s: 28.1 C
Readings: 5 | Alerts: 3 | Threshold: 26 C
```

The 10-second reading alerts, because the rule uses `>=`. The unit tests pin this behaviour down so a later change can't silently flip it:

```bash
python3 -m unittest discover -v tests
```
