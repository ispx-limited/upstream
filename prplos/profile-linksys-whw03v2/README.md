---
title: Build profile for the Linksys Velop WHW03 V2
project: prplOS
component: prplos
status: found
found: 2026-12-27
affects: prplWare 5.3.0
reproduced: 2026-12-27
checked: 2026-12-27
ai_model: claude-opus-5-6
ai_tool: Claude Code 2.1.358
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

## Evidence

Size of the kernel built with this profile, against the 6,291,456 bytes that the
device definition allows:

```
-rwxr-xr-x 1 build build 3621288 Dec 27 20:15 linux-6.6.144/arch/arm/boot/zImage
```

## Reproduce

1. Clone prplOS at tag `prplware-v5.3.0`.
2. Run `grep -l whw03v2 profiles/*`. Nothing is found.
3. Run `grep whw03v2 target/linux/ipq40xx/image/generic.mk`. The device is there.

## Fix

[`whw03v2.yml`](whw03v2.yml) goes in `profiles/`. Then run
`./scripts/gen_config.py whw03v2 prpl` and `make`. The build also needs
[the botan fix](../botan-neon-vfpv4/README.md).

## Tested

The kernel builds with every LCM option on and takes 3.6 MB of the 6 MB this
device allows. It boots, both Ethernet ports work, and Wi-Fi comes up on 2.4 GHz
and on the lower 5 GHz radio. The upper 5 GHz radio does not start with the
country set to GB, so it was turned off. An LCM container runs.

Add [the PHY reset fix](../whw03v2-phy-reset/README.md) too, or the device loses
Ethernet after a reboot.

## Sources

- prplOS 5.3.0, the existing ipq40xx profile:
  <https://gitlab.com/prpl-foundation/prplos/prplos/-/blob/prplware-v5.3.0/profiles/ipq40xx.yml>
- The device in prplOS 5.3.0:
  <https://gitlab.com/prpl-foundation/prplos/prplos/-/blob/prplware-v5.3.0/target/linux/ipq40xx/image/generic.mk>

## AI use

- claude-opus-5-6, in Claude Code 2.1.358: wrote the profile and this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-27: written.
- 2026-12-28: booted and tested on the device.
