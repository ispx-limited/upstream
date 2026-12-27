---
title: No USP service registers on a big-endian CPU
project: prplOS
component: libimtp
status: ready
found: 2026-12-16
affects: prplWare 5.2.1 and 5.3.0, big-endian CPUs only
checked: 2026-12-27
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

## Reproduce

Boot prplOS on a big-endian device, for example any octeon target.

## Fix

[`libimtp-big-endian.patch`](libimtp-big-endian.patch) converts the value
instead of copying memory, in the four places it is read or written. Behaviour
on little-endian CPUs does not change.

## Tested

Ubiquiti UniFi Security Gateway (mips64, big-endian) on prplWare 5.2.1.
66 services register at boot, against 0 before. The patch applies to v2.9.1, the
version in 5.3.0, but has not been run there.

## History

- 2026-12-16: found and fixed on 5.2.1.
- 2026-12-27: the same code is on the component's main branch.
