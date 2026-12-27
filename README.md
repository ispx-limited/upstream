# upstream

Fixes that ispx has made to other people's open source projects, and what
happened to each one: where it was sent, whether it was accepted or rejected,
when, and why.

We run projects such as prplOS on real broadband hardware and in test images.
When something breaks, the fix usually belongs in that project and not in ours.
This repo keeps the patch, the explanation and the outcome together until the
project has a fix of its own.

It is useful if you have hit the same problem and want a patch today, or if you
maintain one of these projects and want the background to a change we sent.

## Fixes

None of these has been sent upstream yet.

<!-- index start -->
### prplOS

| Fix | Component | Status | Last checked | Upstream |
|---|---|---|---|---|
| [botan does not compile for neon-vfpv4 CPUs](prplos/botan-neon-vfpv4/README.md) | feed_lcm | ready | 2026-12-27 | - |
| [No LCM container starts](prplos/cthulhu-lxc-container-ptys/README.md) | cthulhu-lxc | found | 2026-12-27 | - |
| [An app in a container cannot ping](prplos/cthulhu-ping-sockets/README.md) | cthulhu | question | 2026-12-27 | - |
| [No USP service registers on a big-endian CPU](prplos/libimtp-big-endian/README.md) | libimtp | ready | 2026-12-27 | - |
| [A container cannot connect to the packet interception socket](prplos/packet-interception-socket-mode/README.md) | packet-interception | ready | 2026-12-27 | - |
| [Build profile for the Linksys Velop WHW03 V2](prplos/profile-linksys-whw03v2/README.md) | prplos | found | 2026-12-27 | - |
| [Build profile for the Ubiquiti UniFi Security Gateway](prplos/profile-ubiquiti-usg/README.md) | prplos | ready | 2026-12-27 | - |
| [A multi-architecture image cannot be pulled](prplos/rlyeh-multi-arch/README.md) | rlyeh | found | - | - |
| [The clock is never set on a slow CPU](prplos/tr181-time-reload-timeout/README.md) | tr181-time | ready | 2026-12-27 | - |

<!-- index end -->

## What a status means

| Status | Meaning |
|---|---|
| found | The problem is understood, but the fix is missing or not proven |
| question | The behaviour may be deliberate, so we will ask before sending a patch |
| ready | The fix works, and the project still had the problem when last checked |
| submitted | Sent, waiting for an answer |
| accepted | Merged. The record names the version that has it |
| rejected | Turned down. The record gives the reason |
| fixed elsewhere | The project fixed it another way |
| withdrawn | We were wrong, or it no longer matters |

A record stays after it is closed. A rejection with its reason saves the next
person the same work.

## Use a patch

Each folder has a `README.md` that names the component, the versions it was seen
on and what was tested. Read "Tested" first. Some patches have run on hardware
and others have only been compiled.

For an OpenWrt or prplOS package, copy the patch into the `patches/` folder of
that package and build it again:

```
cp prplos/libimtp-big-endian/libimtp-big-endian.patch \
   <prplos>/feeds/feed_prplos/usp/libs/libimtp/patches/
make package/feeds/feed_prplos/libimtp/clean
make package/feeds/feed_prplos/libimtp/compile
```

Two kinds are different:

- The botan fix changes a recipe. Apply it in the feed itself, with
  `git -C <prplos>/feeds/feed_lcm apply <patch>`.
- A build profile is copied into `profiles/`.

prplOS deletes `feeds/` each time `scripts/gen_config.py` runs, so apply the
patches after it.

## How a record works

One folder per fix, `<project>/<short-name>/`, with a `README.md` and the patch.
The header of the `README.md` holds the tracking fields:

| Field | Holds |
|---|---|
| title | What goes wrong, in one line |
| project, component | Where the fix belongs |
| status | One of the statuses above |
| found | Date we found it |
| affects | Versions it was seen on |
| checked | Date we last confirmed that upstream still has it |
| upstream_url | The merge request, issue or mailing list post |
| submitted, decided | Dates it was sent and answered |
| fixed_in | First upstream version with a fix |
| reason | Why it was rejected, withdrawn or replaced |

`make lint` refuses a record that is missing what its status needs. A rejected
one needs a link, both dates and a reason.

To add one:

```
make new FIX=prplos/short-name
# fill in the record and add the patch
make index
make lint
```

## Limits

- These are not maintained forks. A patch fits the version named in its record
  and may need work on another.
- Nothing here is endorsed by the projects it concerns.
- Security problems are not listed here before the project has had a private
  report and time to fix them.

## Licence

A patch is offered under the licence of the project it changes. Everything else
here is under the [Apache License 2.0](LICENSE).
