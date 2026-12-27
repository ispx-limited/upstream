---
title: An app in a container cannot ping
project: prplOS
component: cthulhu
status: unproven
found: 2026-12-17
affects: prplWare 5.2.1
reproduced:
checked: 2026-12-27
ai_model: claude-opus-5-5
ai_tool: Claude Code 2.1.348
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# An app in a container cannot ping

This may be a deliberate limit, so it goes upstream as a question first.

## Symptom

An app that measures latency cannot open an ICMP socket. Adding `CAP_NET_RAW`
through `RequiredUserRoles` does not help one that uses unprivileged ping
sockets (`SOCK_DGRAM`).

## Cause

The kernel starts each network namespace with `net.ipv4.ping_group_range` set to
`1 0`, which allows no group. The app cannot change it, because `/proc/sys` is
read-only in its container.

## Evidence

None kept. The result was written down at the time, but the output from prplOS was
not saved. Run the steps above and save it before this is sent.

## Reproduce

1. Boot prplWare and install an app that has its own network namespace.
2. Inside the container, run `cat /proc/sys/net/ipv4/ping_group_range`.
3. Open an ICMP socket with `SOCK_DGRAM` from the app. It is refused.

## Fix

[`cthulhu-ping-sockets.patch`](cthulhu-ping-sockets.patch) sets the range from
the sandbox process, inside the new namespace and never in the host's. A setting
per execution environment may suit prplOS better.

## Tested

An earlier layout of the same change ran on a Ubiquiti UniFi Security Gateway on
prplWare 5.2.1. The patch applies to v4.14.3, the version in 5.3.0, but has not
been run there.

## Sources

- cthulhu v4.14.3, the sandbox process:
  <https://gitlab.com/prpl-foundation/lcm/applications/cthulhu/-/blob/v4.14.3/src/cthulhu_namespace.c>
- Linux documentation, ping_group_range:
  <https://docs.kernel.org/networking/ip-sysctl.html>

## AI use

- claude-opus-5-5, in Claude Code 2.1.348: found the cause and wrote the patch.
- claude-opus-5-6, in Claude Code 2.1.358: moved the new function out of another one's comment and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-17: found and patched on 5.2.1.
