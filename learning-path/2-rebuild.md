---
title: Rebuild for linux/arm64
weight: 3

### FIXED, DO NOT MODIFY
layout: learningpathall
---

## Choose the build target

The `--platform` flag tells Docker which variant of the base image to pull and which architecture to stamp on the result. The device needs `linux/arm64`:

```bash
docker build --platform linux/arm64 -t monitor:arm64 .
```

Nothing in the `Dockerfile` changes. `python:3.12-slim` is a multi-platform image, so Docker pulls its Arm64 variant automatically.

{{% notice Note %}}
On an x86-64 machine, Docker needs emulation for the build. Docker Desktop includes it. On Linux Docker Engine, register QEMU once:

```bash
docker run --privileged --rm tonistiigi/binfmt --install arm64
```
{{% /notice %}}

## One architecture, several names

Different tools use different names for the same two architectures. This trips people up when they compare output from Docker and Linux:

| Architecture | Docker and Go | Linux kernel (`uname -m`) | Python `platform.machine()` on Linux |
|---|---|---|---|
| 64-bit Arm | `arm64` | `aarch64` | `aarch64` |
| 64-bit x86 | `amd64` | `x86_64` | `x86_64` |

So `linux/arm64` in image metadata and `Linux/aarch64` from Python are the same architecture, described by two different tools.

## Confirm the new image's target

```bash
docker image inspect monitor:arm64 --format '{{.Os}}/{{.Architecture}}'
```

```output
linux/arm64
```

The image now matches the device. Next, check what actually runs.
