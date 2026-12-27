---
title: The clock is never set on a slow CPU
project: prplOS
component: tr181-time
status: ready
found: 2026-12-16
affects: prplWare 5.2.1 and 5.3.0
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

## Evidence

From the device's log on 2026-12-16. The date in it is wrong because the clock was
never set.

```
2026 Nov  8 21:24:06 prplOS time-manager: mod-chr - [x]align chrony config failed - (update_ntp_config@mod_time_chrony_uci.c:111)
2026 Nov  8 21:24:08 prplOS time-manager: uci     - [x]Reload config script stuck. Kill it - (uci_service_reload@uci.c:100)
2026 Nov  8 21:24:09 prplOS time-manager: uci     - [x]Reload config script stuck. Kill it - (uci_service_reload@uci.c:100)
```

## Reproduce

1. Build prplWare 5.2.1 for a slow device, for example with the
   [USG profile](../profile-ubiquiti-usg/octeon.yml).
2. Boot it and wait for the services to settle.
3. Run `logread | grep time-manager`. The two errors above appear.
4. Run `pgrep chronyd`. It is not running, and `date` shows the build date.
5. Run `/usr/bin/time-manager_uci` by hand on the idle system. It finishes.
6. Rebuild with the patch and boot. chronyd runs and the clock is set.

## Fix

[`tr181-time-reload-timeout.patch`](tr181-time-reload-timeout.patch) raises the
limit to 10 seconds. The limit only matters when the script hangs, so a longer
one costs nothing in normal use.

## Tested

Ubiquiti UniFi Security Gateway (Cavium Octeon III, 1 GHz) on prplWare 5.2.1.
chronyd starts at boot and obuspa connects. The patch applies to v2.16.3, the
version in 5.3.0, but has not been run there.

## Sources

- tr181-time v2.16.3, the 400 ms limit:
  <https://gitlab.com/prpl-foundation/components/core/plugins/tr181-time/-/blob/v2.16.3/mod-time-chrony-uci/src/uci.c#L72>

## AI use

- claude-opus-5-5, in Claude Code 2.1.348: found the cause and wrote the patch.
- claude-opus-5-6, in Claude Code 2.1.358: checked the current source and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-16: found and fixed on 5.2.1.
- 2026-12-27: still 400 ms on the component's main branch.
