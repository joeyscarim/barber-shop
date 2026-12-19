---
name: comb
description: >-
  Same change, every place it belongs. Use after changing how something
  looks, reads or behaves in one place, when the same thing probably exists
  elsewhere: the other half of an add and edit pair, the same row or button
  on another screen, a renamed word, another platform's app, a doc that
  describes it. Also use when the user says "do the same for", "everywhere",
  "like the others", "like the other project does it", or "comb".
---

# Comb

Same change, every place it belongs. Most things in an app exist more than
once: the edit page mirrors the add page, the row repeats on another tab, the
word shows up in a guide. A fix that lands on one of them leaves the user to
find the rest, one screenshot at a time. You can find them faster.

## Guardrails

- Get it right in one place first. While the user is still tuning ("a bit
  more", "try 22"), wait. Comb when it settles, so a wrong fix is not copied
  five times.
- The user's words set the scope. After "only here" or "just this page",
  list the rest and change nothing else.
- Make the same change in each place. Do not merge the places into one
  shared piece unasked; say so when that would stop the drift.
- Another repo is for reading, unless the user asks for the change there
  too.
- Keep the look to a few searches. This is not an audit of the whole app.

## Look

Nearest first.

1. **The other half.** Add and edit, light and dark, list and grid, and the
   empty, loading and error states of the same view.
2. **Siblings.** The same row, button, header, spinner or menu on the other
   tabs and pages.
3. **The same value.** Search for the literal: the string, the color, the
   size, the icon name. A copied value is a twin.
4. **The same word.** After a rename, every label, menu, alert, footer and
   help text that used the old word.
5. **Other targets.** Another platform's app, a widget, an extension or a
   command-line tool in the same repo.
6. **Words about it.** README, docs, in-app guides, tests and screenshots
   that describe or assert the old way.

## Choose a disposition for each place

- **SAME:** The same thing shown twice: one component, value or string, or
  the two halves of one feature. Change it with the first. Half a fix reads
  as a bug.
- **SIMILAR:** Looks alike but was built separately, or the change would
  alter what it does. Leave it and list it.
- **ON PURPOSE:** Differs for a reason: a comment, a platform rule, an
  earlier request from the user. Leave it and say why.
- **WORDS:** A doc, guide or test the change made false. Correct the
  sentence or the assertion in its own voice and length. List screenshots
  to retake.

## Like the other one

When the user points at another screen, app or project as the model, open it
and read the real code or markup before writing. Copy the approach down to
the small parts: the exact attributes, flags and spacing. Working from an
impression of it is what takes three tries.

## Audit

When the user says "comb" with no change in hand, comb the session's diff:
run the same look for each change made. When they name a thing instead
("comb the spinners"), survey it: list every place it appears and how the
places differ, and change nothing until told.

## Report

Lead with what changed and where, as clickable file and line references.
Then each SIMILAR place with one line on what the change would take there,
then anything left ON PURPOSE. If you found no twins, say where you looked.
