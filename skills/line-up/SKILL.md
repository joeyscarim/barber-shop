---
name: line-up
description: >-
  Docs say what the code does. Use when asked whether a README, a docs
  folder, in-app help, or a security or privacy page is up to date or still
  true, when asked to bring docs in line with the code, and for a last check
  before a release or before making a repo public. Also use when the user
  says "line up" or "check the docs".
---

# Line Up

Docs say what the code does. Every sentence in a README or a security page is
a claim, and code moves while claims stay put. A claim that used to be true
reads exactly like one that still is, so check each against the code, not
against your memory of the project.

## Guardrails

- A question ("is the README still true?") ends at the report. An
  instruction ("line up the docs") also fixes what is STALE, and nothing
  else.
- Never change code to match a doc, or soften a doc to match the code,
  unasked. When a doc promises more than the code does, the doc may be the
  intent. Report it and let the user choose.
- A claim is checked when you have read the code that decides it, or run the
  command. A matching name is not proof, and "could not check" must never
  read as "true".
- Fix the false sentence and leave the true ones. Keep the doc's voice,
  length and order.
- Run only commands that read: `--help`, a dry run, a listing. Nothing that
  installs, uploads, signs or deletes.
- A changelog is history and a roadmap is intent. Check a roadmap only for
  items already shipped or dropped.

## Look

Start from what moved: for each doc, the commits since it was last edited.
Then take the claims in this order, the most often wrong first.

1. **Names and paths.** Files, folders, types, settings, menu paths,
   commands, flags, make targets. Each still exists under that name.
2. **Lists and counts.** Features, formats, dependencies, pages. Compare
   with the real list (the enum, the lockfile, the folder), both ways:
   listed but gone, present but unlisted.
3. **Steps.** Setup, build and release instructions. Every command and file
   they mention exists and takes those arguments.
4. **Behavior.** "Retries three times", "cached for a week". Find the code
   that decides it and read it.
5. **Promises.** Security, privacy and data claims: where secrets live, what
   leaves the machine, what is encrypted, what is never deleted. Check
   every door, not only the front one: backups, logs, caches and their file
   names, temporary files, crash reports, data left by older versions.
6. **Versions.** OS and tool requirements, the version shown, the license,
   third-party notices against the lockfile.
7. **Twice-told facts.** The same fact in two docs that now disagree.
8. **Pictures.** Screenshots and diagrams of screens that have changed.

## Choose a disposition for each claim

- **TRUE:** Checked against the code. Count these; do not list them.
- **STALE:** Was true, then the code moved. Fix the doc.
- **CODE FALLS SHORT:** The doc states something the code does not do, and
  it reads as intent: a promise, a safety property, a documented flag.
  Report it with both locations. Touch neither.
- **MISSING:** Shipped, and absent from a doc meant to cover it. Propose one
  line in the doc's voice.
- **CAN'T CHECK:** Needs a device, an account or a judgment call. Say what
  would settle it.

History tells STALE from CODE FALLS SHORT. If the code once did it and a
later change removed it on purpose, the doc is stale. If it never did, or
lost it by accident, the code falls short. When unsure, treat a promise as a
promise.

## Report

Lead with the counts and the worst finding. Then CODE FALLS SHORT, each with
the sentence, where the doc says it and where the code decides it. Then
STALE (fixed or waiting), MISSING, CAN'T CHECK and pictures to retake. Name
the docs you covered and any you did not.
