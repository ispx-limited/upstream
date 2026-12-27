---
title: No USP service registers on a big-endian CPU
project: prplOS
component: libimtp
status: ready
found: 2026-12-16
affects: prplWare 5.2.1 and 5.3.0, big-endian CPUs only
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

# No USP service registers on a big-endian CPU

## Symptom

`Device.USPServices.USPServiceNumberOfEntries` is 0. The services log
`imtp - recvmsg failed`. obuspa at `-v 3` shows why it closes each connection:

```
ProcessUdsFrame: Unsupported UDS TLV type (0x00). Ignoring packet
```

## Cause

A message starts with a one byte type. In `src/imtp_message.c` that byte is
copied to and from the enum `imtp_tlv_type_t` with `memcpy(..., sizeof(uint8_t))`.
This takes the first byte of the enum in memory. That is the low byte on a
little-endian CPU, and the high byte, always 0, on a big-endian one. Every
message is sent as type 0.

## Evidence

From the device on 2026-12-16:

```
Device.USPServices.USPServiceNumberOfEntries => 0
```

```
can_mtp_connect: Not connecting to Controller ACS as DeviceInfo is not registerd yet
ProcessUdsFrame: Unsupported UDS TLV type (0x00). Ignoring packet
ProcessUdsFrame: Unsupported UDS TLV type (0x00). Ignoring packet
```

## Reproduce

1. Build prplWare 5.2.1 for a big-endian device, for example with the
   [USG profile](../profile-ubiquiti-usg/octeon.yml).
2. Boot it and wait five minutes for the services to settle.
3. Read `Device.USPServices.USPServiceNumberOfEntries` with `obuspa -c get`.
   It is 0.
4. Run obuspa with `-v 3`. It logs the TLV type error above.
5. Rebuild with the patch and boot. The services register.

## Fix

[`libimtp-big-endian.patch`](libimtp-big-endian.patch) converts the value
instead of copying memory, in the four places it is read or written. Behaviour
on little-endian CPUs does not change.

## Tested

Ubiquiti UniFi Security Gateway (mips64, big-endian) on prplWare 5.2.1.
66 services register at boot, against 0 before. The patch applies to v2.9.1, the
version in 5.3.0, but has not been run there.

## Sources

- libimtp v2.9.1, writing the type:
  <https://gitlab.com/prpl-foundation/components/core/libraries/libimtp/-/blob/v2.9.1/src/imtp_message.c#L73>
- The same line on the main branch:
  <https://gitlab.com/prpl-foundation/components/core/libraries/libimtp/-/blob/main/src/imtp_message.c#L73>

## AI use

- claude-opus-5-5, in Claude Code 2.1.348: found the cause and wrote the patch.
- claude-opus-5-6, in Claude Code 2.1.358: checked the current source and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-16: found and fixed on 5.2.1.
- 2026-12-27: the same code is on the component's main branch.
