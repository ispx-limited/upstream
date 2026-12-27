---
title: A container cannot connect to the packet interception socket
project: prplOS
component: packet-interception
status: ready
found: 2026-12-22
affects: packet-interception 0.14.1, in prplWare 5.3.0
checked: 2026-12-27
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# A container cannot connect to the packet interception socket

## Symptom

An app in an unprivileged container is refused when it connects to the
interception socket.

## Cause

The socket is created with the process umask, so only the user that runs
packet-interception can connect. An app in an unprivileged container runs as
another user.

## Reproduce

Give a container the socket with `HostObject`, then connect to it from the app.

## Fix

[`packet-interception-socket-mode.patch`](packet-interception-socket-mode.patch)
adds a `Mode` parameter to the socket configuration, an octal permission such as
`0666`. It is applied each time the socket is created. Empty is the default and
keeps the current behaviour.

## Tested

An earlier layout of the same change is used in the prplOS image of
[cpe-labs](https://github.com/ispx-limited/cpe-labs), on x86-64. Not tested on
physical hardware.

## History

- 2026-12-22: written for cpe-labs.
