---
title: A container cannot connect to the packet interception socket
project: prplOS
component: packet-interception
status: unproven
found: 2026-12-22
affects: packet-interception 0.14.1, in prplWare 5.3.0
reproduced:
checked: 2026-12-27
ai_model: claude-opus-5-5
ai_tool: Claude Code 2.1.353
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

## Evidence

None kept. The refused connection was not saved. Run the steps above and save the
output before this is sent.

## Reproduce

1. Boot prplWare and enable a packet interception socket.
2. Run `ls -l` on the socket. Only its owner can write to it.
3. Install an app in an unprivileged container, with the socket passed in through
   `HostObject`.
4. Connect to the socket from the app. It is refused.

## Fix

[`packet-interception-socket-mode.patch`](packet-interception-socket-mode.patch)
adds a `Mode` parameter to the socket configuration, an octal permission such as
`0666`. It is applied each time the socket is created. Empty is the default and
keeps the current behaviour.

## Tested

An earlier layout of the same change is used in the prplOS image of
[cpe-labs](https://github.com/ispx-limited/cpe-labs), on x86-64. Not tested on
physical hardware.

## Sources

- packet-interception v0.14.1, the socket code:
  <https://gitlab.com/prpl-foundation/components/core/plugins/packet-interception/-/blob/v0.14.1/src/comm-config/socket.c>

## AI use

- claude-opus-5-5, in Claude Code 2.1.353: found the cause and wrote the patch.
- claude-opus-5-6, in Claude Code 2.1.358: moved the new function out of another one's comment and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-22: written for cpe-labs.
