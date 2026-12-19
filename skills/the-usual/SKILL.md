---
name: the-usual
description: >-
  Ship it the way this repo always ships. Use whenever asked to commit, push,
  merge, tag or release, and when asked whether everything is committed,
  pushed or up to date. It learns the repo's habits from its history before
  writing anything (branch, author, message style, co-author lines, release
  command) and stops if the author or the diff looks wrong. Also use when
  the user says "the usual" or "ship it".
---

# The Usual

Ship it the way this repo always ships. Every repo has habits: which branch
takes commits, who the author is, how messages read, what "release" means.
They are written in its history. A commit that ignores them is one the user
has to redo, and once pushed it is public under their name.

## Guardrails

- Do only the verbs you were given. "Commit" is not "push", and "push" is
  not "merge", "tag" or "release". "The usual" means commit and push, unless
  this repo's notes say it covers more. When the user tells you what it
  covers, save that to the notes.
- The repo's habits outrank your defaults for branches, message format and
  co-author lines. The user's saved instructions outrank the habits.
- Stay on the branch you are on. Do not create, switch or merge branches
  unasked.
- Never amend, rebase or force-push commits that are already pushed, and
  never skip hooks. If a pushed commit is wrong, say so and offer options.
- Use the repo's own commands to build and release, by the names in its
  Makefile or package scripts. Do not rebuild their steps by hand.
- A repo this session did not start in has its own habits. Learn them
  before committing there.

## Learn the habits

Once per repo, before the first commit. All of it is read-only.

1. **Instructions.** The project's instruction file and saved notes.
2. **The log.** The last fifteen commits: author name and email, how
   subjects read (tense, length, prefixes, issue numbers), bodies or none,
   co-author and sign-off lines.
3. **The flow.** Merge commits and branches: straight to the default
   branch, or feature to integration to production.
4. **The commands.** `make help`, package scripts, `scripts/`: what
   "release", "deploy" and "install" mean here.
5. **The state.** Status, ahead and behind, stashes, untracked files.

## Stop before writing when

- **WRONG AUTHOR:** The configured name or email differs from the author of
  the recent commits. In a repo with no commits, show the name and email
  and get a yes before the first push. A wrong email becomes public history.
- **PRIVATE DETAIL:** The diff adds a secret or a personal detail the repo
  does not already show: a password, token, key, webhook, `.env` file,
  signing team ID, personal email, home folder path, hostname or local
  address, or logging that prints one.
- **BEHIND:** The remote has commits this checkout lacks.
- **OFF HABIT:** What was asked would break the repo's pattern, like a
  direct commit to a branch that only takes merges.

Say which, show the evidence, and wait.

## Ship

1. Stage what this session changed and what the user named. Leave other
   changes alone and name them in the report; they may be another session's
   work.
2. Write the message the way the log reads. Add no prefix, body or
   co-author line the log does not have. If the log is mixed, ask.
3. Commit. Push, merge or release only if asked, each with the repo's own
   command, and wait for the real result.

## Report

One line per stage, with proof: the commit hash and subject; the branch and
remote pushed to, or "not pushed"; the release command and its result, or
"not run". Then what is still uncommitted and why, any other branch or
worktree holding commits this one lacks, and what was not built or tested.
When the user only asks whether everything landed, run the read-only checks,
give this report, and change nothing.
