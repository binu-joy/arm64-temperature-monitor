---
title: Diagnose and fix an Arm64 container mismatch for an edge device

minutes_to_complete: 20

who_is_this_for: This is an introductory topic for software developers who build containers on x86-64 laptops or CI and deploy them to Arm64 Linux devices.

learning_objectives:
    - Read a container image's target platform and explain why an x86-64 image is wrong for an Arm64 device.
    - Rebuild a Python container for linux/arm64 and verify what the running process sees.
    - Explain why arm64, aarch64, amd64 and x86_64 name only two architectures.
    - Test an alert rule at its exact boundary value.
    - Tell native Arm64 execution apart from emulation, and prove it in CI on native Arm64 runners.

prerequisites:
    - Docker Engine or Docker Desktop with BuildKit (any recent version).
    - Git and a terminal.
    - To build for Arm64 on an x86-64 machine, you need emulation. Docker Desktop includes it. On Linux Docker Engine, step 2 shows how to register QEMU.

author: Binu Joy

### Tags
skilllevels: Introductory
subjects: Containers and Virtualization
armips:
    - Cortex-A
    - Neoverse
tools_software_languages:
    - Docker
    - Python
    - GitHub Actions
operatingsystems:
    - Linux

further_reading:
    - resource:
        title: Docker multi-platform builds
        link: https://docs.docker.com/build/building/multi-platform/
        type: documentation
    - resource:
        title: GitHub-hosted Arm64 runners
        link: https://docs.github.com/en/actions/using-github-hosted-runners/using-github-hosted-runners/about-github-hosted-runners
        type: documentation
    - resource:
        title: Interactive version of this lab
        link: https://binu-joy.github.io/arm64-deployment-lab/
        type: website

### FIXED, DO NOT MODIFY
# ================================================================================
weight: 1                       # _index.md always has weight of 1 to order correctly
layout: "learningpathall"       # All files under learning paths have this same wrapper
learning_path_main_page: "yes"  # This should be surfaced when looking for related content. Only set for _index.md of learning path content.
---
