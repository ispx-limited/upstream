---
title: One line, what goes wrong
project: the project
component: name of the repository or package the fix belongs to
status: found
found: YYYY-MM-DD
affects: version it was seen on
reproduced: YYYY-MM-DD
checked: YYYY-MM-DD
ai_model: exact model ID, or none
ai_tool: tool and version, or none
upstream_url:
submitted:
decided:
fixed_in:
reason:
---

# One line, what goes wrong

## Symptom

What a person sees, with the exact error text.

## Cause

The mechanism, with file and function names. If it is a theory, say so.

## Evidence

Raw output that proves it, in a code block, with the date. Put long output in a
file beside this one. For a claim about the cause, include a control: what works
when the one thing is changed. If there is none, say so and use status unproven.

## Reproduce

1. Every step, from a clean checkout of a named release.
2. Exact commands, and what each should show.

## Fix

What the patch changes and why this way. Say so if it is a workaround.

## Tested

Hardware, version and result. Say what has not been tested.

## Sources

- Where it was found and what proves the cause: a link to the exact line at a
  fixed version, a specification, or an existing report.
  <https://example.org/>

## AI use

- Exact model ID, in tool and version: what it did.
- What a person did, and who has reviewed it.

## History

- YYYY-MM-DD: found.
