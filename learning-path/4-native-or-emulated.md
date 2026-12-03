---
title: Prove native execution in CI
weight: 5

### FIXED, DO NOT MODIFY
layout: learningpathall
---

## Arm64 inside the container doesn't mean an Arm64 host

If you ran the previous step on an x86-64 laptop, you saw `Linux/aarch64` too. Emulation runs Arm64 instructions on x86-64 hardware, so the process inside the container sees Arm64 even though the processor is not.

The container's output can't tell you which happened. Ask the host instead:

```bash
uname -m
docker info --format '{{.Architecture}}'
```

On a native Arm64 host both report `aarch64`. On an x86-64 laptop they report `x86_64`, even while an Arm64 container runs under emulation.

Emulation is fine for building and quick checks. It is slower, and it can hide problems that only appear on real hardware, so verify on a native Arm64 machine before you ship.

## Automate the whole check

The repository's workflow, `.github/workflows/verify.yml`, repeats every step of this Learning Path on GitHub-hosted runners each time you push:

| Job | Runner | What it proves |
|---|---|---|
| Unit tests | `ubuntu-24.04` and `ubuntu-24.04-arm` | The alert rule and the guard behave the same on both architectures. |
| x86-64 image is refused | `ubuntu-24.04` | The `linux/amd64` image fails the guard with exit code 2. |
| Arm64 image runs natively | `ubuntu-24.04-arm` | The host reports `aarch64`, the image reports `linux/arm64`, Python reports `Linux/aarch64`, and the 26 °C boundary reading alerts. |

Each job writes its real output to the run summary, so anyone can check the evidence without running anything.

## What you've learned

- Image metadata (`docker image inspect`) tells you the build target before you deploy.
- `--platform linux/arm64` rebuilds the same `Dockerfile` for Arm64 when the base image is multi-platform.
- `arm64` and `aarch64` are the same architecture, and so are `amd64` and `x86_64`.
- Boundary values decide whether `>=` or `>` is correct. Test them on purpose.
- To know whether the host is really Arm64, check the host itself, and use native Arm64 runners in CI.
