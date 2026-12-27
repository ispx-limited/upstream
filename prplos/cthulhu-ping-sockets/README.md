---
title: An app in a container cannot ping
project: prplOS
component: cthulhu
status: question
found: 2026-12-17
affects: prplWare 5.2.1
checked: 2026-12-27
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

## Reproduce

Install an app with its own network namespace and read
`/proc/sys/net/ipv4/ping_group_range` inside it.

## Fix

[`cthulhu-ping-sockets.patch`](cthulhu-ping-sockets.patch) sets the range from
the sandbox process, inside the new namespace and never in the host's. A setting
per execution environment may suit prplOS better.

## Tested

An earlier layout of the same change ran on a Ubiquiti UniFi Security Gateway on
prplWare 5.2.1. The patch applies to v4.14.3, the version in 5.3.0, but has not
been run there.

## History

- 2026-12-17: found and patched on 5.2.1.
