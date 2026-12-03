---
title: Inspect the starting image
weight: 2

### FIXED, DO NOT MODIFY
layout: learningpathall
---

## The scenario

You maintain a small Python service that watches temperature readings on an edge device and raises an alert when a reading reaches a threshold. The device runs 64-bit Arm Linux. A teammate built the container image on an x86-64 laptop and says it is ready to ship.

Before you deploy it, check what the image actually targets.

## Get the code

```bash
git clone https://github.com/binu-joy/arm64-temperature-monitor.git
cd arm64-temperature-monitor
```

The repository contains:

| File | Purpose |
|---|---|
| `monitor.py` | The monitor. `--require-arm64` makes it refuse to run anywhere except 64-bit Arm Linux. |
| `samples/telemetry.csv` | Five readings, taken every five seconds. |
| `Dockerfile` | Builds the monitor on `python:3.12-slim`, which is published for both architectures. |

## Recreate the teammate's image

Build the image the way it was built on the x86-64 laptop:

```bash
docker build --platform linux/amd64 -t monitor:amd64 .
```

## Read the image's target platform

```bash
docker image inspect monitor:amd64 --format '{{.Os}}/{{.Architecture}}'
```

The output is similar to:

```output
linux/amd64
```

`amd64` is Docker's name for x86-64. The device needs `linux/arm64`, so this image is the wrong build, however well it ran on the laptop.

## Run it with the architecture guard

```bash
docker run --rm monitor:amd64
```

On an x86-64 machine the guard stops the monitor and exits with code 2:

```output
Guard: expected Arm64 Linux, found Linux/x86_64 (64-bit Python).
```

{{% notice Note %}}
If you run this step on an Arm64 machine, you see one of two results. With emulation installed, the container starts under emulation, Python reports `x86_64`, and the guard still refuses it. Without emulation, Docker fails with `exec format error`. Either way, the metadata you read above already told you the image was wrong.
{{% /notice %}}

The guard caught the mismatch, but the image metadata found it first, and that check costs nothing. Next, rebuild the image for the device.
