---
title: A multi-architecture image cannot be pulled
project: prplOS
component: rlyeh
status: unproven
found: 2026-12-17
affects: prplWare 5.2.1
reproduced:
checked:
ai_model: claude-opus-5-5
ai_tool: Claude Code 2.1.348
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# A multi-architecture image cannot be pulled

## Symptom

An install fails when the tag covers several architectures. The registry answers
404 to the manifest request.

## Cause

Such a tag is an OCI image index. A registry only returns an index to a client
that accepts one, and rlyeh does not ask:

```
Accept: application/vnd.oci.image.manifest.v1+json  -> 404
Accept: application/vnd.oci.image.index.v1+json     -> 200
```

## Evidence

None kept. The two answers under Cause were written down at the time, but the raw
output was not saved.

## Reproduce

1. Push an image for two platforms under one tag:
   `docker buildx build --platform linux/arm64,linux/arm/v7 --push -t <registry>/app:multi .`
2. Install that tag on prplWare with `Device.SoftwareModules.InstallDU()`. It
   fails.
3. Look at the registry's log. The manifest request gets a 404.
4. Install a tag built for one platform. It works.

## Fix

None written. rlyeh would need to accept an index and pick the entry for its own
platform. Until then, publish one tag per architecture.

## Tested

Seen on a Ubiquiti UniFi Security Gateway on prplWare 5.2.1. 5.3.0 has the same
rlyeh version, 2.10.0.

## Sources

- OCI image index specification:
  <https://github.com/opencontainers/image-spec/blob/main/image-index.md>
- rlyeh v2.10.0:
  <https://gitlab.com/prpl-foundation/lcm/applications/rlyeh/-/tree/v2.10.0>

## AI use

- claude-opus-5-5, in Claude Code 2.1.348: found the cause.
- claude-opus-5-6, in Claude Code 2.1.358: wrote this record.
- A person directed the work and owns the result. No upstream maintainer has
  reviewed it.

## History

- 2026-12-17: found.
