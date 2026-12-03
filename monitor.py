#!/usr/bin/env python3
"""Edge temperature monitor for the Arm64 Deployment Lab.

Reads timestamped temperature readings from a CSV file and reports every
reading at or above the alert threshold. With --require-arm64 it refuses to
run unless Python itself is running as 64-bit Arm Linux.
"""
import argparse
import csv
import platform
import struct
import sys

# Docker and Go call 64-bit Arm "arm64"; the Linux kernel reports "aarch64".
ARM64_MACHINES = {"aarch64", "arm64"}


def runtime() -> str:
    """Describe the environment Python actually sees, e.g. Linux/aarch64 (64-bit Python)."""
    bits = struct.calcsize("P") * 8
    return f"{platform.system()}/{platform.machine()} ({bits}-bit Python)"


def is_arm64_linux() -> bool:
    return (
        platform.system() == "Linux"
        and platform.machine().lower() in ARM64_MACHINES
        and struct.calcsize("P") * 8 == 64
    )


def load(path: str) -> list[tuple[int, float]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return [(int(row["seconds"]), float(row["celsius"])) for row in csv.DictReader(handle)]


def alerts(readings: list[tuple[int, float]], threshold: float) -> list[tuple[int, float]]:
    # A reading exactly at the threshold counts as an alert.
    return [reading for reading in readings if reading[1] >= threshold]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Edge temperature monitor for the Arm64 Deployment Lab.")
    parser.add_argument("csv", help="CSV file with seconds,celsius columns")
    parser.add_argument("--threshold", type=float, default=28.0, help="alert at or above this value (default 28)")
    parser.add_argument("--require-arm64", action="store_true", help="exit with code 2 unless running on Arm64 Linux")
    args = parser.parse_args(argv)

    if args.require_arm64 and not is_arm64_linux():
        print(f"Guard: expected Arm64 Linux, found {runtime()}.", file=sys.stderr)
        return 2

    print(f"Runtime: {runtime()}")
    readings = load(args.csv)
    hits = alerts(readings, args.threshold)
    for seconds, celsius in hits:
        print(f"ALERT at {seconds}s: {celsius:.1f} C")
    print(f"Readings: {len(readings)} | Alerts: {len(hits)} | Threshold: {args.threshold:g} C")
    return 0


if __name__ == "__main__":
    sys.exit(main())
