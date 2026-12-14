<p align="center">
  <img src="plugins/superstacks/assets/logo.png" width="76" height="76" alt="">
</p>

<h1 align="center">Superstacks</h1>

<p align="center">
  <strong>24 AI agent skills for Claude Code, Codex and Cursor</strong><br>
  Teach your coding agent how your team makes decisions, plans changes and proves they work.
</p>

<p align="center">
  <a href="https://github.com/KunanonJ/superstacks/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/KunanonJ/superstacks?color=2563eb"></a>
  <a href="https://github.com/KunanonJ/superstacks/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/KunanonJ/superstacks/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-0B1F33.svg"></a>
</p>

<p align="center">
  <a href="#find-a-skill">Find a skill</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#skills">All 24 skills</a> ·
  <a href="https://www.skills.sh/kunanonj/superstacks">skills.sh</a> ·
  <a href="https://github.com/KunanonJ/superstacks/releases/latest">Downloads</a> ·
  <a href="https://github.com/KunanonJ/superstacks/discussions">Discussions</a> ·
  <a href="https://github.com/KunanonJ/superstacks/releases.atom">Release feed</a>
</p>

## Find a skill

Pick a task to read the skill, or [install Superstacks](#quick-start) and try a prompt in your project.

| I want to… | Try this prompt |
| --- | --- |
| [Learn from founder decisions](plugins/superstacks/skills/learn/SKILL.md) | Use Learn to recommend an approach. Cite the closest prior decision, its outcome and what changed. |
| [Stress-test an idea](plugins/superstacks/skills/grilling/SKILL.md) | Grill me on this proposal. Check the repo first, then ask one question that could change the plan. |
| [Plan a feature](plugins/superstacks/skills/writing-plans/SKILL.md) | Turn this issue into small steps with a test for each. Stop before editing. |
| [Split work across agents](plugins/superstacks/skills/swarm/SKILL.md) | Use Swarm to identify independent tasks, shared files and one check for the combined result. |
| [Debug a failure](plugins/superstacks/skills/diagnosing-bugs/SKILL.md) | Reproduce this failure and isolate its cause before proposing a fix. |
| [Review a pull request](plugins/superstacks/skills/code-review/SKILL.md) | Compare this PR with the issue. Show missed requirements and regressions with file and line references. |

## Quick start

**Browse online.** The first six groups on [skills.sh](https://www.skills.sh/kunanonj/superstacks) cover the current collection. Its “Other skills” section includes older entries. You can also [browse by name on Agent-Skills.md](https://agent-skills.md/authors/kunanonj) or preview [Learn](https://agentskill.sh/@kunanonj/learn) and [Swarm](https://agentskill.sh/@kunanonj/swarm) on AgentSkill.sh.

**Try one skill with the [skills.sh CLI](https://skills.sh/docs/cli).** The first command lists what you can install from the repository today. The second installs Learn in your project. Choose your agent when prompted.

```sh
npx skills add KunanonJ/superstacks --list
npx skills add KunanonJ/superstacks --skill learn
```

Replace `learn` with any [skill name](#skills). The CLI reports anonymous install counts to [skills.sh](https://skills.sh/docs/faq) by default. To opt out, prefix the command with `DISABLE_TELEMETRY=1`.

**Prefer a ZIP?** [Download Learn](https://github.com/KunanonJ/superstacks/releases/latest/download/learn.zip) and extract the `learn/` folder into your agent's skills directory. For an uploader that needs `SKILL.md` at the ZIP root, use [Learn flat](https://github.com/KunanonJ/superstacks/releases/latest/download/learn-flat.zip).

**Install the collection.** Choose one method for your setup.

| Setup | Install |
| --- | --- |
| Claude Code skills | Run `/plugin marketplace add KunanonJ/superstacks`, then `/plugin install superstacks@superstacks`. |
| Codex skills | Run `codex plugin marketplace add KunanonJ/superstacks`, then select Superstacks in the plugin directory. |
| Cursor skills | Copy [the plugin folder](plugins/superstacks) to `~/.cursor/plugins/local/superstacks/`. |
| ZIP or manual | Download the [full plugin ZIP](https://github.com/KunanonJ/superstacks/releases/latest/download/superstacks-plugin.zip) or choose [individual skill ZIPs](https://github.com/KunanonJ/superstacks/releases/latest). |

<details>
<summary>Other install options and building from source</summary>

Copy a folder from [skills](plugins/superstacks/skills) to your agent's skills directory, or build all nested and flat ZIPs with `python scripts/build_zips.py`. Outputs go to `dist/` and `dist/flat/`.

If you already use the third-party skills installer, this command copies the full collection globally with telemetry disabled.

```sh
DISABLE_TELEMETRY=1 npx skills add KunanonJ/superstacks -g -s '*' --copy -y
```

</details>

## Try it on a real decision

> We need a CSV export. Learn from our previous decisions, ask me only what still matters, then propose a plan and show what would prove it works. Stop before editing.

Suppose the team chose to export all filtered matches. The last file had 12 rows, but the first six appeared twice. A row count alone would pass.

1. [Learn](plugins/superstacks/skills/learn/SKILL.md) finds the earlier choice and the failed export. [Owner decisions](plugins/superstacks/skills/owner-decisions/SKILL.md) checks whether that choice covers the current audience.
2. [Grilling](plugins/superstacks/skills/grilling/SKILL.md) asks about pagination only if the project leaves it open.
3. [Writing plans](plugins/superstacks/skills/writing-plans/SKILL.md) specifies a two-page test. Compare the exported IDs with all 12 expected IDs and check that each appears once.
4. [Swarm](plugins/superstacks/skills/swarm/SKILL.md) identifies what the export and preview must agree on before parallel work starts, such as column order.

## Follow updates

- **GitHub notifications** — On the repository page, select **Watch → Custom → Releases** to hear about new versions.
- **Feed reader** — Subscribe to the [Atom feed](https://github.com/KunanonJ/superstacks/releases.atom) or browse the [changelog](CHANGELOG.md).
- **Community** — [Ask a question](https://github.com/KunanonJ/superstacks/discussions/categories/q-a), [share a workflow](https://github.com/KunanonJ/superstacks/discussions/categories/show-and-tell) or [report a bug](https://github.com/KunanonJ/superstacks/issues/new?template=bug_report.yml).

## What this plugin runs, sends or fetches

Skills can guide an agent to run optional local checks, including Git commands, a test command you choose or an existing Playwright installation. The plugin has no background collector, telemetry, credential access or network calls of its own. Third-party installers and commands your agent runs have their own behavior.

`learn` uses permitted project records. If there is no writable private record, it identifies which lessons last only for the session. A past preference cannot authorize a new action. [Replay a fictional history](plugins/superstacks/skills/learn/references/history.md) or [try the decision scenarios](evals/decision-to-delivery.md).

## Pipeline

```mermaid
flowchart LR
  A[Clarify] --> B[Plan]
  B --> C[Test and implement]
  C --> D[Verify]
  D --> E[Review]
  E --> F[Draft PR]
```

Ask for [ticket-pipeline](plugins/superstacks/skills/ticket-pipeline/SKILL.md) to run the sequence. The [verify loop](plugins/superstacks/skills/verify-loop/SKILL.md) defines a check, reproduces the failure, then verifies the change. For a one-way door, pause for a human and [interrogate](plugins/superstacks/skills/interrogate/SKILL.md) before proceeding.

## Skills

The agent can select **model** skills when they match the task. Request **user** skills by name. Open any skill to read its instructions before installing it.

| Skill | Use it to | Invocation | Source |
| --- | --- | --- | --- |
| [verify-loop](plugins/superstacks/skills/verify-loop/SKILL.md) | Reproduce a failure and check the fix | model | this repo |
| [owner-decisions](plugins/superstacks/skills/owner-decisions/SKILL.md) | Check prior decisions and who may act | model | this repo |
| [learn](plugins/superstacks/skills/learn/SKILL.md) | Recommend a solution from past choices and outcomes | model | this repo |
| [ama](plugins/superstacks/skills/ama/SKILL.md) | Clarify an assignment before starting | model | this repo |
| [writing-plans](plugins/superstacks/skills/writing-plans/SKILL.md) | Turn a decision into tasks and acceptance checks | model | obra/superpowers |
| [swarm](plugins/superstacks/skills/swarm/SKILL.md) | Check parallel assignments for conflicts | model | this repo |
| [test-driven-development](plugins/superstacks/skills/test-driven-development/SKILL.md) | Write a focused failing test before the fix | model | obra/superpowers |
| [verification-before-completion](plugins/superstacks/skills/verification-before-completion/SKILL.md) | Check the final revision before claiming success | model | obra/superpowers |
| [diagnosing-bugs](plugins/superstacks/skills/diagnosing-bugs/SKILL.md) | Reproduce a bug and isolate its cause | model | mattpocock/skills |
| [code-review](plugins/superstacks/skills/code-review/SKILL.md) | Review both the implementation and the requirements | model | mattpocock/skills |
| [pr](plugins/superstacks/skills/pr/SKILL.md) | Prepare a draft pull request with evidence | model | mattpocock/skills |
| [writing-for-agents](plugins/superstacks/skills/writing-for-agents/SKILL.md) | Write instructions another agent can follow | model | mattpocock/skills |
| [grilling](plugins/superstacks/skills/grilling/SKILL.md) | Stress-test a proposal with focused questions | model | mattpocock/skills |
| [domain-modeling](plugins/superstacks/skills/domain-modeling/SKILL.md) | Agree on terms, rules and boundaries | model | mattpocock/skills |
| [grill-with-docs](plugins/superstacks/skills/grill-with-docs/SKILL.md) | Stress-test a design and record decisions and vocabulary | user | mattpocock/skills |
| [how](plugins/superstacks/skills/how/SKILL.md) | Trace how a subsystem works | user | pstack (cursor/plugins) |
| [interrogate](plugins/superstacks/skills/interrogate/SKILL.md) | Challenge assumptions before a risky change | user | pstack (cursor/plugins) |
| [ticket-pipeline](plugins/superstacks/skills/ticket-pipeline/SKILL.md) | Take a ticket from discovery to a draft PR | user | this repo |
| [workflow-profile](plugins/superstacks/skills/workflow-profile/SKILL.md) | Check trust levels and project conventions | user | this repo |
| [mistake-to-constraint](plugins/superstacks/skills/mistake-to-constraint/SKILL.md) | Turn repeated mistakes into checks | user | this repo |
| [steer-miner](plugins/superstacks/skills/steer-miner/SKILL.md) | Find repeated corrections in selected transcripts | user | this repo |
| [intake-triage](plugins/superstacks/skills/intake-triage/SKILL.md) | Sort incoming work into actionable briefs | user | this repo |
| [gardening](plugins/superstacks/skills/gardening/SKILL.md) | Clean up one source of maintenance debt | user | this repo |
| [sample-review](plugins/superstacks/skills/sample-review/SKILL.md) | Review a sample of merged changes | user | this repo |

## Safety

The [safety overrides](plugins/superstacks/rules/safety-overrides.mdc) apply throughout the workflow. The default trust level leaves merges to a human.

- Draft pull requests. Never mark ready. Merge only as `trust_level` allows (default 1: humans merge everything). Authority to merge or mark ready comes from the owner's decision record (`owner-decisions`); with none, a human merges.
- `Refs #N` never `Closes` / `Fixes` / `Resolves`.
- Push the working branch only. `--force-with-lease` only.
- No production credentials, live infrastructure, runtime installs, or secret CI jobs.
- Plans go in the PR body. "Done" needs pasted command output.
- One-way doors (money, schema or data migrations, auth, data deletion, infra or prod config, licences) always need a human plus `interrogate`.

See [SECURITY.md](SECURITY.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Run `python -m app.plugin_lint` and `python -m pytest` before opening a pull request. Pull requests from the owner's account merge by themselves when the required check passes; pull requests from other people are safety-reviewed by an agent and then merged by the owner. See [DECISIONS.md](DECISIONS.md).

## Credits

Superstacks records upstream revisions and hashes in [sources.lock.json](sources.lock.json) and local adjustments in [patches](patches). Its approach to reproducible checks and durable constraints draws on [Matt Pocock’s conversation with Poteto](https://www.youtube.com/watch?v=MN9dGgmLyso).

Vendored under MIT from Jesse Vincent, Matt Pocock, Lauren Tan / pstack, and a confirmed MIT excerpt of HumanLayer `show-me` inside `pr`. Full notices: [plugins/superstacks/THIRD_PARTY.md](plugins/superstacks/THIRD_PARTY.md).

## License

[MIT](LICENSE) © 2026 Kunanon Jarat.
