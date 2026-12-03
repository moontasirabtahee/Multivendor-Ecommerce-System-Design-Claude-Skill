# Multi-Vendor eCommerce Architecture — Agent Skill

**Design your marketplace's architecture with Claude, one explained decision at a time, so you always know what you are building.**

An Agent Skill for Claude that designs a multi-vendor e-commerce marketplace **with** you. Claude works as an architecture team: it explains every important choice in plain language, lets you decide, records why, and turns the approved design into a build plan your coding sessions must follow.

## Quick start (Claude Code)

```bash
git clone https://github.com/moontasirabtahee/Multivendor-Ecommerce-System-Design-Claude-Skill.git
cp -r Multivendor-Ecommerce-System-Design-Claude-Skill/skills/multivendor-ecommerce-architecture ~/.claude/skills/
```

Then, in a new Claude Code session:

```text
/multivendor-ecommerce-architecture We are a UK marketplace for handmade furniture.
```

Windows, claude.ai and API instructions are in [INSTALLATION.md](INSTALLATION.md). To see what a session produces before installing, open the [worked example](examples/handmade-furniture-marketplace/).

## Why it exists

AI tools usually design silently and hand back code nobody understands. This skill reverses that:

- **Strategy first, tactics second.** You approve an architecture strategy (goals, ranked quality priorities, guiding principles, constraints). Every later decision is scored against it, so the individual choices add up to a coherent whole.
- **You decide; Claude informs.** Each material decision is explained with options, trade-offs and strategy fit, then recorded as an Architecture Decision Record (ADR). Claude never picks a default silently.
- **No decision overload.** About 10–15 key decisions are asked one at a time; small settings arrive as batches of proposed defaults that you accept or change.
- **The design reaches the code.** The final stage writes a build plan and proposes architecture rules for your project's `CLAUDE.md`, including a stop rule: if a coding task needs a choice no ADR covers, Claude asks instead of guessing.

## What is in this repository

```text
skills/
└── multivendor-ecommerce-architecture/   ← THE SKILL: copy this folder to install
    ├── SKILL.md                          ← controller: rules, workflow, task list, routing
    ├── references/                       ← 11 topic files, loaded only when needed
    ├── templates/                        ← 13 dossier templates (ADR, charter, build plan…)
    ├── scripts/
    │   ├── validate_dossier.py           ← checks the design documents against the rules
    │   └── capacity_calc.py              ← reproducible capacity and cost model
    └── LICENSE
agents/                               ← OPTIONAL: six specialist subagents for Claude Code
evaluations/                          ← 32-test acceptance suite
examples/                             ← a fictional worked example of a design dossier
project-workspace/architecture/       ← example location for your design dossier
```

## Install

See [INSTALLATION.md](INSTALLATION.md). In short: copy the `skills/multivendor-ecommerce-architecture/` folder into `~/.claude/skills/` (all your projects) or `<your-project>/.claude/skills/` (one project). Optionally copy `agents/*.md` into the matching `agents/` folder. On claude.ai, upload the skill folder as a zip.

## How a session runs

1. Claude reads your existing design documents and runs the validator.
2. You choose **Guided** mode (full explanations, for learning) or **Fast** mode (short options, for momentum).
3. Claude shows a task list covering twelve stages (A–L): business discovery; requirements and strategy; architecture style; data and integration; performance and scale; reliability; security and privacy; networking; DevOps; cloud and cost; independent review; build handoff.
4. Decisions are worked through in order, one question at a time. Each answer is recorded, checked by the validator and ticked off.
5. The task list and your choices are saved in `project-workspace/architecture/project-state.md`, so the next session resumes where you stopped.

Start it in Claude Code with:

```text
/multivendor-ecommerce-architecture
```

or ask Claude to design a multi-vendor marketplace architecture. To add context, put it on the same line, e.g. `/multivendor-ecommerce-architecture We are a UK marketplace for handmade furniture.`

## The optional architecture team (Claude Code only)

| Agent | Role |
|---|---|
| `product-requirements-analyst` | Business model, journeys, requirements; drafts the architecture strategy |
| `domain-system-architect` | Architecture style, domains, module and service boundaries |
| `data-integration-architect` | Data ownership, storage, transactions, APIs and events |
| `security-reliability-architect` | Threats, privacy, availability, recovery, observability |
| `cloud-devops-capacity-engineer` | Infrastructure, delivery pipeline, capacity and cost inputs |
| `independent-architecture-reviewer` | Challenges the whole design, including strategic coherence |

Without the agents, the skill still works: it says so and runs clearly labelled specialist analyses itself. With them, analysis runs in separate contexts and the reviewer gives a more independent challenge. Only the main conversation asks you questions and records decisions; the agents are read-only. They are separate model contexts, not human experts or a guarantee of independent truth, so check and review their findings.

## What it runs, reads and writes

- It reads and writes Markdown and JSON files only in `project-workspace/architecture/` in your project, plus one clearly marked section of your project's `CLAUDE.md`, and only after you approve the text.
- The two scripts need Python 3.9+, use only the standard library, run locally, make **no network calls** and send no data anywhere.
- Claude or the agents may use web search when you ask for current research (for example standards or provider documentation). The skill itself uploads nothing from your project.
- It changes no Claude settings or permissions.

Never store credentials, payment details or real customer data in your design dossier. The validator flags common credential and card-number patterns, but it is not a guarantee. Keep the dossier under version control so you have the history of every decision.

## Testing

`evaluations/acceptance-tests.md` contains 32 tests with pass criteria. Run them on every model you plan to use (at least Haiku, Sonnet and Opus), plus a baseline without the skill, and record the results in the table at the end of that file.

## Example output

[examples/handmade-furniture-marketplace](examples/handmade-furniture-marketplace/) is a fictional dossier part-way through a session: an approved strategy, seven ADRs (including a deferred decision and a detail batch), a capacity model and a provisional build plan. It passes the validator with no errors.

## Author's note

I built this skill to make AI-assisted development understandable for the person who owns the business. Instead of letting an AI silently pick an architecture and generate code you cannot explain, the skill walks you through a proper system design: it explains each decision in plain language, you choose, and the reason is recorded. You end up knowing exactly what architecture your website runs on, and you can control how it evolves.

Because every important choice is written down as an Architecture Decision Record and checked against an agreed strategy, the AI works from your recorded decisions rather than its own assumptions. This greatly reduces guessing and hallucinated design choices. It does not eliminate AI error, but it makes errors visible and easy to correct.

The skill is research-based. It was built with Anthropic's [Agent Skills best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and the [anthropics/skills](https://github.com/anthropics/skills) repository on GitHub, and draws its technical coverage from the [System Design](https://roadmap.sh/system-design) and [DevOps](https://roadmap.sh/devops) roadmaps on roadmap.sh. It follows a staged roadmap (A–L) so that Claude and its specialist agents solve the problem in order, from business discovery to the build plan, instead of jumping straight to code.

This approach has worked well for us. It is my personal experience and opinion, shared openly so others can use and improve it. Feedback and contributions are welcome.

— Moontasir Abtahee

## Support the project

If this skill helped you, a ⭐ on GitHub helps others find it. Issues and pull requests are welcome; see [CHANGELOG.md](CHANGELOG.md) for what has changed.

## Licence

MIT © 2026 Moontasir Abtahee. See [LICENSE](LICENSE).
