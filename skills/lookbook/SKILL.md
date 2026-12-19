---
name: lookbook
description: >-
  See how they do it before deciding how you will. Use when the user names
  an app, tool or project as a reference ("like X", "how does X do this",
  "check parity with X"), when a result differs from what another app shows,
  when planning a feature that a well-known app already has, and when asked
  "is this normal?" or "what do others do?" about a convention such as a
  license, a layout or an install method. Also use when the user says
  "lookbook".
---

# Lookbook

See how they do it before deciding how you will. For most features an app
already exists that does it well, and its users have already found the edge
cases. Reading it is cheaper than rediscovering them. A comparison made from
memory is a guess about some older version.

## Guardrails

- Look, don't lift. Learn the approach and write your own code. Before
  copying any code, check its license against this project's: copyleft code
  cannot go into a permissively licensed project, and permissive code keeps
  its notice. When unsure, describe the technique and build from that.
- Evidence, not memory. Use the source at its latest release, the docs, the
  release notes, or what the user showed you, and say which. "Could not
  check" must never read as "they don't have it".
- Do not download, install or run another app unasked, and do not decompile
  one. Closed apps are read through their docs and help pages.
- Keep the user's code, names and project details out of searches.
- Parity is not the goal. The reference is a source of ideas and edge cases,
  not a spec, and some gaps are the point. Build nothing from the
  comparison unasked.
- One feature or page at a time, unless asked for the whole app.

## Look

1. **What the user gave you.** Screenshots, links, a description. They show
   what the user likes about it.
2. **The source**, when it is open: the latest release tag, not a stale
   branch or a fork. Read how the feature finds things, what it skips, what
   it asks first and what it refuses to do.
3. **The docs.** Help pages, FAQ, changelog and release notes.
4. **The issue tracker.** Edge cases its users hit, and requests it never
   met.
5. **The field**, for "is this normal?": two or three well-known, maintained
   projects of the same kind, compared on that one point, plus the
   platform's own guidelines.

## Compare, row by row

Line the feature up on both sides: what it covers, how it decides, what it
shows or asks first, what it refuses, how it fails. Give each row a
disposition.

- **ALREADY:** We do it too. Say where.
- **ADD:** They do it, we don't, and it fits. Say roughly how big it is.
- **SKIP:** They do it and we shouldn't: out of scope, unsafe, or against
  how this project works. Say why.
- **ON PURPOSE:** We differ by a decision the user already made. Leave it.
- **OURS ONLY:** We do something they don't. Check it is not a mistake they
  avoided.
- **UNKNOWN:** Could not find out.

For "is this normal?", answer **COMMON**, **MIXED** or **UNUSUAL**, with
what each project actually does and what the difference costs.

## When the two disagree

If another app finds, shows or allows something this one does not, treat it
as a bug report against this project. Reproduce it, find the rule in their
source or docs that makes the difference, and explain it before changing
anything.

## Report

Lead with the answer to what was asked: the gap that matters most, or
COMMON, MIXED or UNUSUAL. Then the table. Then the sources, each with a
clickable link and the version or tag, and anything you could not check.
Note the license if any code would be borrowed. End with a recommendation.
