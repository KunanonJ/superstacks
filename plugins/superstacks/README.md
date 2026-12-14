# Superstacks

![Superstacks](assets/logo.svg)

Superstacks is a small, MIT-licensed plugin of coding-agent skills. It covers discovery, implementation plans, test-driven development, a verify-loop, two-axis review, draft pull requests, optional adversarial review, design grilling, and coordinator skills for constraints, intake, gardening, and sampling.

This plugin does not ship MCP servers, hooks, commands, or custom agents. Skills are markdown plus a few text helpers. Nothing in the pack runs in the background.

## What this plugin runs, sends or fetches

Skills may tell the agent to run optional local helper scripts: `git diff`/`git log`, a user-supplied test command via verify-loop, or an existing Playwright install. The plugin itself makes no network calls, collects no telemetry, and does not read credentials. Installing it copies files. Optional third-party installers such as `npx skills add` are documented below with a telemetry opt-out; they are not part of the plugin itself.

## Install

Install from [`KunanonJ/superstacks`](https://github.com/KunanonJ/superstacks).

| Surface | How |
| --- | --- |
| Claude Code | `/plugin marketplace add KunanonJ/superstacks` then `/plugin install superstacks@superstacks` (marketplace name is `superstacks`) |
| Cursor | Copy `plugins/superstacks/` to `~/.cursor/plugins/local/superstacks/` until the listing is public |
| Codex | `codex plugin marketplace add KunanonJ/superstacks` |
| claude.ai / ChatGPT ZIP upload | Build with `python scripts/build_zips.py` and attach a nested ZIP from `dist/`, a flat ZIP from `dist/flat/` (`SKILL.md` at zip root), or the plugin ZIP |
| `npx skills add` | `DISABLE_TELEMETRY=1 npx skills add KunanonJ/superstacks -g -s '*' --copy -y` |
| Plain copy | Copy any `skills/<name>/` folder into the agent's skills directory |

Nested per-skill ZIPs use a `<skill>/SKILL.md` layout. `dist/flat/` puts `SKILL.md` at the zip root for directories that need that layout. The plugin ZIP is the OpenAI portal bundle. Attach `dist/` artifacts to a GitHub Release when you publish a version; this repository does not create tags for you.

## Skills

User-invoked skills (`disable-model-invocation: true`): `how`, `grill-with-docs`, `interrogate`, `ticket-pipeline`, `workflow-profile`, `mistake-to-constraint`, `steer-miner`, `intake-triage`, `gardening`, `sample-review`.

Model-invoked: `learn`, `owner-decisions`, `ama`, `grilling`, `writing-plans`, `swarm`, `verify-loop`, `test-driven-development`, `verification-before-completion`, `diagnosing-bugs`, `code-review`, `pr`, `writing-for-agents`, `domain-modeling`.

Try “Learn from our project decisions and outcomes. What should we do next, and what would change your recommendation?” The optional `learn/scripts/recall.py` helper reads an index from standard input. Learning uses authorized project context and storage. Nothing watches your sessions.

Try “Grill me on the unsettled choices, then write a plan and check whether the tasks can run in parallel.” The optional `swarm/scripts/check_wave.py` helper compares declared paths and exclusive resources from standard input. It launches no workers.

Always-on rule: `rules/safety-overrides.mdc`.

## License

MIT. Upstream notices are in [THIRD_PARTY.md](THIRD_PARTY.md).
