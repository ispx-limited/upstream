---
title: A container sometimes does not start at boot
project: prplOS
component: cthulhu-syslog
status: unproven
found: 2026-12-28
affects: cthulhu-syslog 0.4.2, in prplWare 5.3.0
reproduced: 2026-12-28
checked: 2026-12-28
ai_model: claude-opus-5-6
ai_tool: Claude Code 2.1.358
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# A container sometimes does not start at boot

## Symptom

After a reboot an installed container stays stopped, although `Autostart` is on.
Its execution unit is `Idle` with `NoFault`. Nothing starts it later.

## Cause

Before a container starts, `cthulhu_syslog_ctr_prestart` in `cthulhu_syslog.c`
asks for the container's entry under `Device.Syslog.Source`, to find its log
socket. If it gets no answer it returns an error. `cthulhu_ctr_start` treats an
error from any plugin as fatal and drops the start.

The plugin's own message says that only logging is lost: "Syslog for this
container will probably not be enabled".

Theory: the lookup timed out because the system was busy. The log has a gap of 10
seconds before the error, and the entry existed when we looked four minutes later.
There is no control yet, because the lookup has not failed again.

## Evidence

From the system log on 2026-12-28, with the container's ID replaced by `<id>`:

```
00:02:54 prplOS cthulhu: capabil - [i]CTR[<id>] capabilities [none] - (cthulhu_capabilities_ctr_prestart@cthulhu-capabilities-v0.6.0/src/cthulhu_capabilities.c:677)
00:03:04 prplOS cthulhu: syslog  - [x]Syslog source for alias [cpe-<id>] does not exit - (syslog_socket_path_get@cthulhu-syslog-v0.4.2/src/cthulhu_syslog_object.c:177)
00:03:04 prplOS cthulhu: syslog  - [x]CTR[<id>]: SocketPath is empty - (cthulhu_syslog_ctr_prestart@cthulhu-syslog-v0.4.2/src/cthulhu_syslog.c:508)
00:03:04 prplOS cthulhu: plugins - [x]Failed to execute CtrPreStart on cthulhu-syslog.so - (cthulhu_plugin_exec@cthulhu-v4.14.3/src/cthulhu_plugins.c:148)
00:03:04 prplOS cthulhu: rpc     - [x]Container prestart hook on a plugin failed - (cthulhu_ctr_start@cthulhu-v4.14.3/src/cthulhu_ctr_rpc.c:1049)
```

The entry, read at 00:07:17 with no restart in between:

```
Syslog.Source.4.Alias="cpe-<id>"
Syslog.Source.4.UnixDomainSocket.Enable=1
Syslog.Source.4.UnixDomainSocket.Path="file:///var/run/cthulhu/syslog/<id>/log.sock"
```

## Reproduce

1. Install any container on prplWare 5.3.0 with `Autostart` on.
2. Reboot and wait five minutes.
3. Run `ubus-cli 'Cthulhu.Container.Instances.*.Status?'`. If it is `Stopped`, the
   errors above are in `/var/log/messages`.
4. If it is running, repeat from step 2. We saw it on one reboot of three.

A reliable way to make the lookup fail is still to be found.

## Fix

[`cthulhu-syslog-prestart.patch`](cthulhu-syslog-prestart.patch) looks the entry up
a second time. If that fails too, the container starts without a log socket.

The component's unit test for this function has not been run or changed.

## Tested

Linksys WHW03 V2 on prplWare 5.3.0: the container started on five reboots of five.
The lookup worked first time on each one, so the changed code has not run yet.

## Sources

- The error return, in 0.4.2:
  <https://gitlab.com/prpl-foundation/lcm/plugins/cthulhu/cthulhu-syslog/-/blob/v0.4.2/src/cthulhu_syslog.c#L508>
- Where cthulhu drops the start, in 4.14.3:
  <https://gitlab.com/prpl-foundation/lcm/applications/cthulhu/-/blob/v4.14.3/src/cthulhu_ctr_rpc.c#L1049>

## AI use

- claude-opus-5-6, in Claude Code 2.1.358: found the cause in the log and source,
  wrote the patch, ran the reboots and wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-28: found, and the patch installed on one device. The error return is
  still on the component's main branch.
