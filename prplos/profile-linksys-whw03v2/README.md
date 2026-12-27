---
title: Build profile for the Linksys Velop WHW03 V2
project: prplOS
component: prplos
status: found
found: 2026-12-27
affects: prplWare 5.3.0
checked: 2026-12-27
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# Build profile for the Linksys Velop WHW03 V2

## Symptom

prplOS has the device in its tree, but no profile that builds for it. The
ipq40xx profile covers the GL.iNet B1300 only.

## Cause

Nobody has added one. This is a new board, not a defect.

## Reproduce

Not applicable.

## Fix

[`whw03v2.yml`](whw03v2.yml) goes in `profiles/`. Then run
`./scripts/gen_config.py whw03v2 prpl` and `make`. The build also needs
[the botan fix](../botan-neon-vfpv4/README.md).

## Tested

The kernel builds with every LCM option on and takes 3.6 MB of the 6 MB this
device allows. Not yet booted. Wi-Fi with the ath10k-ct driver is untested.

## History

- 2026-12-27: written.
