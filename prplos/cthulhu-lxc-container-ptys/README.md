---
title: No LCM container starts
project: prplOS
component: cthulhu-lxc
status: found
found: 2026-12-17
affects: prplWare 5.2.1 with LXC 5.0.3
reproduced: 2026-12-17
checked: 2026-12-27
ai_model: claude-opus-5-5
ai_tool: Claude Code 2.1.348
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# No LCM container starts

## Symptom

An app installs, then stays `Idle`. cthulhu reports `Container started: 0`. The
LXC log says:

```
Failed to prepare new devpts instance
```

## Cause

LXC 5.0.3 mounts a container's `/dev/pts` with `gid=5`. The containers here are
unprivileged and map one user and one group, so group 5 does not exist inside
them and the mount fails.

## Evidence

From the device's log on 2026-12-17, with the container's name shortened:

```
lxc[1]: 44223381: conf - ../src/lxc/conf.c:lxc_setup_devpts_child:1540 - Invalid argument - Failed to finalize filesystem context 41
lxc[1]: 44223381: conf - ../src/lxc/conf.c:lxc_setup:3962 - Failed to prepare new devpts instance
lxc[1]: 44223381: start - ../src/lxc/start.c:do_start:1273 - Failed to setup container "44223381"
```

## Reproduce

1. Boot prplWare 5.2.1.
2. Install any single-architecture app with
   `Device.SoftwareModules.InstallDU()`.
3. Read the status of its execution unit. It stays `Idle`.
4. Run `logread | grep lxc`. The error above appears.
5. Set `lxc.pty.max = 0` and `lxc.tty.max = 0` in
   `/etc/amx/cthulhu-lxc/default.conf` and start it again. It runs.

## Fix

[`cthulhu-lxc-container-ptys.patch`](cthulhu-lxc-container-ptys.patch) sets
`lxc.pty.max` and `lxc.tty.max` to 0 in the default configuration, which skips
the mount. An app then has no terminal inside its container.

## Tested

Ubiquiti UniFi Security Gateway and x86-64, on prplWare 5.2.1.

prplWare 5.3.0 has LXC 6.0.5 and the same configuration. Whether it still fails
there is not known. That has to be tested without the patch before this is sent.

## Sources

- cthulhu-lxc v1.6.1, default configuration:
  <https://gitlab.com/prpl-foundation/lcm/modules/cthulhu-lxc/-/blob/v1.6.1/config/default.conf#L7>

## AI use

- claude-opus-5-5, in Claude Code 2.1.348: found the cause and wrote the patch.
- claude-opus-5-6, in Claude Code 2.1.358: checked the current source and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-17: found and fixed on 5.2.1.
- 2026-12-27: configuration unchanged on the main branch.
