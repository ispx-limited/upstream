---
title: The clock is never set on a slow CPU
project: prplOS
component: tr181-time
status: ready
found: 2026-12-16
affects: prplWare 5.2.1 and 5.3.0
checked: 2026-12-27
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# The clock is never set on a slow CPU

## Symptom

chronyd is not running and the clock stays at the image build date.
time-manager logs:

```
Reload config script stuck. Kill it
Failed to write chrony config to file
```

obuspa then never contacts its controller:

```
Not connecting to Controller ACS as NTP time has not been acquired
```

## Cause

`mod-time-chrony-uci/src/uci.c` runs a shell script to write chrony's
configuration and allows it 400 ms (`CFG_RELOAD_TIMEOUT`). The script loads
OpenWrt's shell libraries and parses a UCI file. On a 1 GHz MIPS CPU that is
busy starting the system it takes longer, so it is killed. The write counts as
failed and chronyd is not started.

## Reproduce

Boot prplOS on a slow device and check for chronyd. The same script finishes
when run by hand once the system is idle.

## Fix

[`tr181-time-reload-timeout.patch`](tr181-time-reload-timeout.patch) raises the
limit to 10 seconds. The limit only matters when the script hangs, so a longer
one costs nothing in normal use.

## Tested

Ubiquiti UniFi Security Gateway (Cavium Octeon III, 1 GHz) on prplWare 5.2.1.
chronyd starts at boot and obuspa connects. The patch applies to v2.16.3, the
version in 5.3.0, but has not been run there.

## History

- 2026-12-16: found and fixed on 5.2.1.
- 2026-12-27: still 400 ms on the component's main branch.
