---
title: LAN and WAN are dead after a reboot on the Linksys WHW03 V2
project: prplOS
component: prplos
status: ready
found: 2026-12-27
affects: prplWare 5.3.0, OpenWrt 24.10.8
reproduced: 2026-12-27
checked: 2026-12-28
ai_model: claude-opus-5-6
ai_tool: Claude Code 2.1.358
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# LAN and WAN are dead after a reboot on the Linksys WHW03 V2

OpenWrt has already fixed this, on its main branch and in 25.12.7. prplOS is
based on OpenWrt 24.10, which does not have the fix. What is needed is a
backport, not a new patch.

## Symptom

After `reboot`, the start takes about two minutes longer than usual. Both
Ethernet ports show a link and pass no traffic. Wi-Fi comes up, without internet.
Cutting the power recovers it.

## Cause

The device tree describes the reset line of the QCA8072 Ethernet PHY as
`phy-reset-gpios` on the `mdio` node. No driver reads that name, so the PHY is
never reset and keeps the state the last run left it in. The calibration of the
PSGMII link, which both ports share, can then fail. The driver tries 101 times
and gives up.

The unused property and the undriven line were seen on our device. The failing
calibration is OpenWrt's finding. Our device could not be reached while it was in
that state, so its kernel log was lost.

## Evidence

GPIO 19 is the reset line. Before the patch, from `/sys/kernel/debug/gpio`:

```
 gpio19  : in  high func1 2mA pull down
```

After the patch:

```
 gpio19  : out high func0 2mA pull down
```

A failed reboot without the patch, seen from the computer on the LAN port, with
the host and interface names cut. The gap from 23:16:09 to 23:18:37 is the delay.
After it the link stayed up, and the computer received no packets until the power
was cut at 23:23:48:

```
Dec 27 23:15:55 kernel: carrier off
Dec 27 23:16:05 kernel: carrier on
Dec 27 23:16:09 kernel: carrier off
Dec 27 23:18:37 kernel: carrier on
```

The control is the same device with the patch, after a reboot:

```
[    8.139575] qca8k-ipq4019 c000000.switch: PSGMII calibration!
[   43.464199] qca8k-ipq4019 c000000.switch wan: Link is Up - 1Gbps/Full - flow control off
[   50.715082] qca8k-ipq4019 c000000.switch lan: Link is Up - 100Mbps/Full - flow control rx/tx
```

| Firmware | Restarts without a power cut | Both ports worked |
|---|---|---|
| 5.3.0 | 2 | 0 |
| 5.3.0 with this patch | 9 | 9 |

## Reproduce

1. Build prplWare 5.3.0 with [the WHW03 V2 profile](../profile-linksys-whw03v2/README.md)
   and [the botan fix](../botan-neon-vfpv4/README.md), and install it.
2. Run `grep 'gpio19 ' /sys/kernel/debug/gpio`. The line is an input.
3. Run `reboot`. Wait five minutes. Neither port passes traffic. It may take more
   than one reboot.
4. Cut the power for ten seconds. Both ports work again.
5. Apply the patch in the prplOS tree, rebuild and install.
6. Repeat step 2. The line is an output.
7. Reboot several times. Both ports work each time.

## Fix

[`whw03v2-phy-reset.patch`](whw03v2-phy-reset.patch) uses `reset-gpios` with the
delays that OpenWrt chose, so the MDIO core resets the PHY before it looks for it.

It is Jackie Han's OpenWrt commit, moved to the path that the 6.6 kernel uses.
OpenWrt's second change for this device, to `qcom_scm`, is for kernel 6.12 and is
not needed on 6.6.

## Tested

Linksys WHW03 V2 on prplWare 5.3.0: nine restarts with both ports working and no
calibration error in the log. OpenWrt tested the same change on 6.12 and 6.18.
Not tested on OpenWrt 24.10 itself.

## Sources

- The fix in OpenWrt:
  <https://github.com/openwrt/openwrt/commit/25a9767749316d2b037d950b4675a0cc969cd558>
- Its pull request, with serial logs: <https://github.com/openwrt/openwrt/pull/26094>
- The same symptom, reported in May 2025:
  <https://github.com/openwrt/openwrt/issues/18940>
- The unused property in prplOS 5.3.0:
  <https://gitlab.com/prpl-foundation/prplos/prplos/-/blob/prplware-v5.3.0/target/linux/ipq40xx/files-6.6/arch/arm/boot/dts/qcom/qcom-ipq4019-whw03v2.dts#L54>

## AI use

- claude-opus-5-6, in Claude Code 2.1.358: found the cause on our device and the
  OpenWrt commit, moved the patch to 6.6, ran the reboot tests and wrote this
  record.
- The fix itself is OpenWrt's work.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed the backport.

## History

- 2026-10-24: fixed in OpenWrt.
- 2026-12-27: found on prplWare 5.3.0, and the backport tested.
- 2026-12-28: prplOS `latest-24.10` and OpenWrt `openwrt-24.10` still have the old
  property.
