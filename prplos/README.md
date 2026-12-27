# prplOS

<https://gitlab.com/prpl-foundation/prplos/prplos>

The prpl Foundation's gateway operating system, based on OpenWrt, and the
components it is built from.

## Sending a change

Code is on GitLab under `prpl-foundation`. A component has its own repository, so
a fix goes to that component and not to prplOS itself.

The code is public, but the list of merge requests answers 403 without an
account in the project (checked 2026-12-27). Someone may already have sent a fix
that we cannot see. The project's rules on AI are not known to us yet.

## Applying a patch from here

Apply patches after `scripts/gen_config.py`, which deletes `feeds/`.

A fix to a component goes in the `patches/` folder of its package:

```
cp prplos/libimtp-big-endian/libimtp-big-endian.patch \
   <prplos>/feeds/feed_prplos/usp/libs/libimtp/patches/
make package/feeds/feed_prplos/libimtp/{clean,compile}
```

The botan fix changes a recipe, so apply it to the feed:
`git -C <prplos>/feeds/feed_lcm apply <patch>`. A build profile is copied into
`profiles/`.

## Fixes

<!-- index start -->
| Fix | Component | Status | Last checked | AI model | Upstream |
|---|---|---|---|---|---|
| [botan does not compile for neon-vfpv4 CPUs](botan-neon-vfpv4/README.md) | feed_lcm | ready | 2026-12-27 | claude-opus-5-6 | - |
| [No LCM container starts](cthulhu-lxc-container-ptys/README.md) | cthulhu-lxc | found | 2026-12-27 | claude-opus-5-5 | - |
| [An app in a container cannot ping](cthulhu-ping-sockets/README.md) | cthulhu | unproven | 2026-12-27 | claude-opus-5-5 | - |
| [No USP service registers on a big-endian CPU](libimtp-big-endian/README.md) | libimtp | ready | 2026-12-27 | claude-opus-5-5 | - |
| [A container cannot connect to the packet interception socket](packet-interception-socket-mode/README.md) | packet-interception | unproven | 2026-12-27 | claude-opus-5-5 | - |
| [Build profile for the Linksys Velop WHW03 V2](profile-linksys-whw03v2/README.md) | prplos | found | 2026-12-27 | claude-opus-5-6 | - |
| [Build profile for the Ubiquiti UniFi Security Gateway](profile-ubiquiti-usg/README.md) | prplos | unproven | 2026-12-27 | claude-opus-5-5 | - |
| [A multi-architecture image cannot be pulled](rlyeh-multi-arch/README.md) | rlyeh | unproven | - | claude-opus-5-5 | - |
| [The clock is never set on a slow CPU](tr181-time-reload-timeout/README.md) | tr181-time | ready | 2026-12-27 | claude-opus-5-5 | - |
<!-- index end -->
