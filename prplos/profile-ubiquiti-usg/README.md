---
title: Build profile for the Ubiquiti UniFi Security Gateway
project: prplOS
component: prplos
status: unproven
found: 2026-12-16
affects: prplWare 5.2.1
reproduced: 2026-12-16
checked: 2026-12-27
ai_model: claude-opus-5-5
ai_tool: Claude Code 2.1.348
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

## Evidence

None kept here. A boot log from the device has to be added before this is sent.

## Reproduce

1. Clone prplOS at tag `prplware-v5.2.1`.
2. Run `ls profiles`. There is none for octeon.
3. Add `octeon.yml`, run `./scripts/gen_config.py octeon prpl`, then `make`.
4. Write the image to the device's internal USB drive and boot it.

## Fix

[`octeon.yml`](octeon.yml) goes in `profiles/`. Then run
`./scripts/gen_config.py octeon prpl` and `make`. The device also needs
[the libimtp fix](../libimtp-big-endian/README.md) and
[the tr181-time fix](../tr181-time-reload-timeout/README.md).

## Tested

Built and run on a USG-3P (mips64, 512 MB RAM) on prplWare 5.2.1. It boots, is
managed over USP and runs LCM containers. The device has no Wi-Fi. Not built on
5.3.0.

## Sources

- prplOS 5.2.1, the profiles:
  <https://gitlab.com/prpl-foundation/prplos/prplos/-/tree/prplware-v5.2.1/profiles>

## AI use

- claude-opus-5-5, in Claude Code 2.1.348: wrote the profile.
- claude-opus-5-6, in Claude Code 2.1.358: wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-16: written.
