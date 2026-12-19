<div align="center">
  <img src="docs/icon.gif" alt="barber-shop's icon: a turning barber pole against a brick wall" width="128">
  <h1>barber-shop</h1>
  <p>Agent skills for creating well-groomed codebases</p>
</div>

## Skills

| Skill | Say | What it does |
|---|---|---|
| `good-boy` | "good boy" (also automatic) | Looks upstream and at what is already installed before writing a workaround, a patch or a new helper. Audits ones already written. |

## Install

```bash
cp -R skills/* ~/.claude/skills/
```

Copy again after editing a skill.

## Requirements

- Network access, for looking upstream. An authenticated
  [GitHub CLI](https://cli.github.com) (`gh`) helps with private repositories
  and rate limits.

## License

[MIT](LICENSE)
