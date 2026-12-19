<div align="center">
  <img src="docs/icon.gif" alt="barber-shop's icon: a turning barber pole against a brick wall" width="128">
  <h1>barber-shop</h1>
  <p>Agent skills for creating well-groomed codebases</p>
</div>

## Skills

| Skill | Say | What it does |
|---|---|---|
| `good-boy` | "good boy" (also automatic) | Looks upstream and at what is already installed before writing a workaround, a patch or a new helper. Audits ones already written. |
| `comb` | "comb" (also automatic) | Gives a change's twins the same change: the other half of a pair, the same row on another screen, a renamed word, another platform's app. Lists look-alikes instead of touching them. |
| `line-up` | "line up the docs" | Checks every claim in the README, docs and in-app help against the code. Reports what went stale and where the code falls short of a promise, and fixes the docs when asked. |
| `the-usual` | "the usual" (also on any commit or push) | Commits, pushes and releases the way the repo already does. Checks the author and the diff first, and ends by saying what landed and what didn't. |
| `lookbook` | "how does X do it?" | Compares a feature with a named app from its source or docs, and marks each gap ADD, SKIP or ON PURPOSE. Answers "is this normal?" from what other projects do. |

## Install

```bash
cp -R skills/* ~/.claude/skills/
```

Copy again after editing a skill.

## Requirements

- Network access, for `good-boy` and `lookbook`. An authenticated
  [GitHub CLI](https://cli.github.com) (`gh`) helps with private repositories
  and rate limits.

## License

[MIT](LICENSE)
