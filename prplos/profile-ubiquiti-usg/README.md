---
title: Build profile for the Ubiquiti UniFi Security Gateway
project: prplOS
component: prplos
status: ready
found: 2026-12-16
affects: prplWare 5.2.1
checked: 2026-12-27
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# Build profile for the Ubiquiti UniFi Security Gateway

## Symptom

prplOS has the octeon target and this device in its tree, but no profile that
builds for it.

## Cause

Nobody has added one. This is a new board, not a defect.

## Reproduce

Not applicable.

## Fix

[`octeon.yml`](octeon.yml) goes in `profiles/`. Then run
`./scripts/gen_config.py octeon prpl` and `make`. The device also needs
[the libimtp fix](../libimtp-big-endian/README.md) and
[the tr181-time fix](../tr181-time-reload-timeout/README.md).

## Tested

Built and run on a USG-3P (mips64, 512 MB RAM) on prplWare 5.2.1. It boots, is
managed over USP and runs LCM containers. The device has no Wi-Fi. Not built on
5.3.0.

## History

- 2026-12-16: written.
