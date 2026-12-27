---
title: A multi-architecture image cannot be pulled
project: prplOS
component: rlyeh
status: found
found: 2026-12-17
affects: prplWare 5.2.1
checked:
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

## Reproduce

Install an app from a tag that was built for more than one platform.

## Fix

None written. rlyeh would need to accept an index and pick the entry for its own
platform. Until then, publish one tag per architecture.

## Tested

Seen on a Ubiquiti UniFi Security Gateway on prplWare 5.2.1. 5.3.0 has the same
rlyeh version, 2.10.0.

## History

- 2026-12-17: found.
