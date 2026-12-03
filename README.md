# Arm64 temperature monitor

[![Verify on native runners](https://github.com/binu-joy/arm64-temperature-monitor/actions/workflows/verify.yml/badge.svg)](https://github.com/binu-joy/arm64-temperature-monitor/actions/workflows/verify.yml)

The companion code for the [Arm64 Deployment Lab](https://binu-joy.github.io/arm64-deployment-lab/). It contains a small Python service, a container recipe, and a workflow that proves the lab's claims on real hardware.

- **[Learning Path](learning-path/_index.md):** a step-by-step tutorial written in the Arm Learning Paths format. It covers inspecting an image, rebuilding for `linux/arm64`, verifying the runtime, testing the alert boundary, and telling native execution from emulation.
- **[CI evidence](https://github.com/binu-joy/arm64-temperature-monitor/actions/workflows/verify.yml):** every push builds and runs both images on GitHub's native `ubuntu-24.04` and `ubuntu-24.04-arm` runners and checks the exact output.

## Quick start

```bash
docker build --platform linux/arm64 -t monitor:arm64 .
docker run --rm monitor:arm64                                                     # default 28 C threshold
docker run --rm monitor:arm64 --require-arm64 --threshold 26 samples/telemetry.csv  # boundary test
python3 -m unittest discover -v tests
```

`monitor.py` uses only the Python standard library.
