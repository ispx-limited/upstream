---
title: botan does not compile for neon-vfpv4 CPUs
project: prplOS
component: feed_lcm
status: ready
found: 2026-12-27
affects: prplWare 5.3.0, Botan 3.12.0, GCC 13.3.0
checked: 2026-12-27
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

## Reproduce

Configure any ipq40xx device with the `prpl` profile, then:

```
make package/feeds/feed_lcm/botan/compile V=s
```

## Fix

[`botan-neon-vfpv4.patch`](botan-neon-vfpv4.patch) passes `--disable-neon` when
the CPU type has `neon-vfpv4`. The recipe already does this for soft float.

This is a workaround. The full fix belongs in Botan, which should not lower the
FPU that the build already targets.

## Tested

Compiles for `cortex-a7+neon-vfpv4`. Not yet run on a device.

## History

- 2026-12-27: found while building for the Linksys WHW03 V2. The recipe on the
  feed's main branch has no fix.
