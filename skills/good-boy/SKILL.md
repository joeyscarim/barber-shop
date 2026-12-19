---
name: good-boy
description: >-
  Look before you build. Use before writing a workaround, patch or fork for a
  bug or gap in a library, framework or tool, before adding a dependency, and
  before hand-writing something the codebase or an installed package may
  already do. Also use when a bug seems to come from third-party code, or when
  the user says "good boy".
---

# Good Boy

Look before you build. A bug in a dependency has usually been reported, and
often fixed. A helper you are about to write often exists already. A fix you
write is code the user owns forever; a fix upstream costs them nothing.

## Guardrails

- Looking is read-only. Search with the library's own names and error text,
  and keep the user's code, names, and project details out of queries.
- Get an explicit yes before forking or vendoring a dependency, editing its
  installed files, pinning to an unreleased commit, or adding a dependency.
  Each one changes what the user has to maintain.
- Never file or comment on an upstream issue or PR unasked. It is public and
  under the user's name.
- Keep the look to a few minutes. If upstream cannot be reached, say so:
  "could not check" must never read as "found nothing".
- Skip this for bugs plainly in the project's own code, and when the user has
  already chosen the approach.

## Look

Cheapest first. Stop when you have an answer.

1. **The codebase.** An existing helper, or an earlier fix for the same thing.
2. **What is installed.** The exact version from the lockfile, and that
   version's source or docs. Your memory of an API may be of another version,
   so the installed code wins.
3. **The newest release.** The latest tag or registry version, and the
   changelog in between.
4. **The issue tracker.** Open and closed issues and PRs, searched by error
   text, symptom, and the function or file involved.
5. **The default branch.** A fix can be merged but not released yet.
6. **The ecosystem**, when the question is "should I write this?": the
   standard library first, then packages the project already has, then a
   well-maintained package.

## Choose a disposition before writing code

- **FIX OURS:** Our misuse, not their bug. Fix our code. No workaround.
- **USE EXISTING:** The codebase or an installed package already does it.
- **UPDATE:** Fixed in a release. Propose updating, read the changelog for
  breaking changes, then build and test.
- **WAIT:** Fixed upstream but unreleased. Tell the user. Waiting for the
  release is the default when the problem is tolerable; pinning the commit or
  a temporary workaround is their call.
- **WORKAROUND:** Known and unfixed, or not known anywhere. First confirm it
  is the library: read its source and reproduce it small. Then write the
  smallest workaround, and offer to report the fault if nobody has.
- **BUILD:** Nothing exists for what is needed. Write it, or propose a
  package.

## If a workaround is still needed

Make it easy to delete. Keep it in one place and as small as the problem. In
its comment say what it works around, link the upstream issue or PR, and name
when it can go ("remove once foo >= 2.4.1"). Where practical, add a test that
fails without it, so removing it later can be checked.

## Audit

When the user says "good boy" about work already written, or asks whether a
workaround is still needed, list every workaround for third-party behavior
and every hand-written helper in the diff or session. Run the same look for
each. Remove nothing unasked.

## Report

Lead with the disposition and the reason. Include the installed and newest
versions, clickable links to the issue, PR, or commit, and anything you could
not check. If you found nothing, say where you looked and what you searched
for. List workarounds for third-party faults separately from other work, each
with its upstream status.
