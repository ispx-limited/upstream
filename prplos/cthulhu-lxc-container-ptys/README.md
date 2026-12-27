---
title: No LCM container starts
project: prplOS
component: cthulhu-lxc
status: found
found: 2026-12-17
affects: prplWare 5.2.1 with LXC 5.0.3
checked: 2026-12-27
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

## Reproduce

Install any app on prplWare 5.2.1. It happened on x86-64 as well as mips64.

## Fix

[`cthulhu-lxc-container-ptys.patch`](cthulhu-lxc-container-ptys.patch) sets
`lxc.pty.max` and `lxc.tty.max` to 0 in the default configuration, which skips
the mount. An app then has no terminal inside its container.

## Tested

Ubiquiti UniFi Security Gateway and x86-64, on prplWare 5.2.1.

prplWare 5.3.0 has LXC 6.0.5 and the same configuration. Whether it still fails
there is not known. That has to be tested without the patch before this is sent.

## History

- 2026-12-17: found and fixed on 5.2.1.
- 2026-12-27: configuration unchanged on the main branch.
