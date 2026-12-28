# upstream

Patches for open source projects, and what happened to each one: the evidence
for it, where it was sent, whether it was accepted or rejected, when, and why.

Any project can be here. Each has its own folder, and every fix follows the same
rules.

## Projects

<!-- index start -->
| Project | Fixes | Not sent | Waiting | Accepted | Closed without a merge |
|---|---|---|---|---|---|
| [prplOS](prplos/README.md) | 11 | 11 | 0 | 0 | 0 |
| [Rust](rust/README.md) | 1 | 0 | 0 | 0 | 1 |
<!-- index end -->

## Rules for every record

`make lint` enforces what a script can check.

1. **Hard evidence.** Raw output from the real failure. A claim about the cause
   needs a control that works when the one thing is changed.
2. **Sources.** Where it was found, and links to the exact code at a fixed
   version.
3. **Steps to recreate it**, numbered, from a clean checkout of a named release.
4. **The AI model.** The exact model ID, the tool and its version, and what it
   did. Write `none` if none was used.

A record without raw evidence is marked unproven and is not sent.

## What a status means

| Status | Meaning |
|---|---|
| unproven | The raw evidence is missing. It must not be sent |
| found | The problem is proven, but the fix is missing or needs another test |
| question | The behaviour may be deliberate, so we will ask before sending a patch |
| ready | The fix works, and the project still had the problem when last checked |
| submitted | Sent, waiting for an answer |
| accepted | Merged. The record names the version that has it |
| rejected | Turned down. The record gives the reason |
| fixed elsewhere | The project fixed it another way |
| withdrawn | We were wrong, or it no longer matters |

A record stays after it is closed. A rejection with its reason saves the next
person the same work.

## Layout

```
<project>/README.md               the project: how to send it a change, its fixes
<project>/<short-name>/README.md  one fix: the record
<project>/<short-name>/           the patch, and evidence too long for the record
template/                         what a new record starts from
```

The header of a record holds the tracking fields:

| Field | Holds |
|---|---|
| title | What goes wrong, in one line |
| project, component | Where the fix belongs |
| status | One of the statuses above |
| found | Date we found it |
| affects | Versions it was seen on |
| reproduced | Date it was last seen to fail |
| checked | Date we last confirmed that upstream still has it |
| ai_model, ai_tool | Model ID, and the tool with its version |
| upstream_url | The merge request, issue or mailing list post |
| submitted, decided | Dates it was sent and answered |
| fixed_in | First upstream version with a fix |
| reason | Why it was rejected, withdrawn or replaced |

A status needs its fields. A rejected record, for example, needs a link, both
dates and a reason.

## Add a fix

```
make new FIX=<project>/<short-name>
# fill in the record, add the evidence and the patch
make index
make lint
```

The first fix for a project also creates the project's page. Fill in how that
project takes changes.

## Use a patch

Read "Tested" in the record first. Some patches have run in the field and others
have only been compiled. The project's page says how to apply them. For most, run
this in a checkout of the version the record names:

```
git apply <patch>
```

## AI use

Most of this work is done with large language models, directed by a person. Each
record names the model. Check a patch as you would any patch from a stranger: the
evidence and the steps are there so that you do not have to trust us or the model.

When we send a change, we say that a model was used, and we follow the project's
own rules on it. If a project does not accept such changes, we send a report of
the problem without a patch, if its rules allow that.

## Limits

- These are not maintained forks. A patch fits the version named in its record
  and may need work on another.
- Nothing here is endorsed by the projects it concerns.
- Security problems are not listed here before the project has had a private
  report and time to fix them.

## Licence

A patch is offered under the licence of the project it changes. Everything else
here is under the [Apache License 2.0](LICENSE).
