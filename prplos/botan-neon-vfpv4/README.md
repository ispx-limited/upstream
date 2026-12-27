---
title: botan does not compile for neon-vfpv4 CPUs
project: prplOS
component: feed_lcm
status: ready
found: 2026-12-27
affects: prplWare 5.3.0, Botan 3.12.0, GCC 13.3.0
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

# botan does not compile for neon-vfpv4 CPUs

LCM needs `librnp`, which needs `botan`, so no image with LCM can be built for
these CPUs. That includes every ipq40xx device.

## Symptom

```
serpent_fn.h:35:25: error: inlining failed in call to 'always_inline'
'void Botan::Serpent_F::transform(...)': target specific option mismatch
ERROR: package/feeds/feed_lcm/botan failed to build.
```

## Cause

Botan marks its 32-bit ARM NEON functions with the attribute `fpu=neon`. The
rest of the file is compiled for the target's own FPU, here `neon-vfpv4`. GCC
does not inline a function into a caller that has fewer CPU features, and these
functions are `always_inline`, so it is an error.

## Evidence

The same file was compiled with three FPU settings. Only `neon-vfpv4` fails.
Full output is in [`evidence.txt`](evidence.txt).

```
configure (default), -mfpu=neon-vfpv4: exit 2, errors 288
configure (default), -mfpu=neon: exit 0, errors 0
configure (default), -mfpu=vfpv3-d16: exit 0, errors 0
configure --disable-neon, -mfpu=neon-vfpv4: serpent_simd not built
```

## Reproduce

1. Clone prplOS at tag `prplware-v5.3.0`.
2. Add a profile for any ipq40xx device, for example
   [`whw03v2.yml`](../profile-linksys-whw03v2/whw03v2.yml), in `profiles/`.
3. Run `./scripts/gen_config.py whw03v2 prpl`.
4. Run `make -j$(nproc) tools/install toolchain/install`.
5. Run `make package/feeds/feed_lcm/botan/compile V=s`. It stops with the error
   above.
6. Apply the patch in `feeds/feed_lcm` and run
   `make package/feeds/feed_lcm/botan/{clean,compile} V=s`. It completes.

## Fix

[`botan-neon-vfpv4.patch`](botan-neon-vfpv4.patch) passes `--disable-neon` when
the CPU type has `neon-vfpv4`. The recipe already does this for soft float.

This is a workaround. The full fix belongs in Botan, which should not lower the
FPU that the build already targets.

## Tested

Compiles for `cortex-a7+neon-vfpv4`. Not yet run on a device.

## Sources

- Botan 3.12.0, the `fpu=neon` attribute:
  <https://github.com/randombit/botan/blob/3.12.0/src/lib/utils/isa_extn.h>
- prplOS recipe:
  <https://gitlab.com/prpl-foundation/prplos/feeds/feed_lcm/-/blob/main/libs/botan/Makefile>

## AI use

- claude-opus-5-6, in Claude Code 2.1.358: found the cause, wrote the patch and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-27: found while building for the Linksys WHW03 V2. The recipe on the
  feed's main branch has no fix.
