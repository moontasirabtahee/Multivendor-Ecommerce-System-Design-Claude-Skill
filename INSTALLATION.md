# Installation Guide

The skill is the folder `skills/multivendor-ecommerce-architecture/`. Installing means putting a copy of that folder where Claude looks for skills. Skills do not sync between Claude Code, claude.ai and the API, so install separately on each one you use.

| Where | Skill | Optional agents | Scripts |
|---|---|---|---|
| A. Claude Code | ✔ | ✔ | ✔ |
| B. claude.ai | ✔ | ✘ | ✔ (needs code execution) |
| C. Claude API | ✔ | ✘ | ✔ (no network in the API container; the scripts need none) |

## 1. Get the files

Clone the repository, or use GitHub's **Code → Download ZIP** and unzip it:

```bash
git clone https://github.com/moontasirabtahee/Multivendor-Ecommerce-System-Design-Claude-Skill.git
```

## A. Claude Code

Choose a scope:

| Scope | Skill goes to | Agents go to |
|---|---|---|
| **Personal:** all your projects | `~/.claude/skills/multivendor-ecommerce-architecture/` | `~/.claude/agents/` |
| **Project:** one project, shareable with your team through its repository | `<your-project>/.claude/skills/multivendor-ecommerce-architecture/` | `<your-project>/.claude/agents/` |

**macOS / Linux / Git Bash (personal scope):**

```bash
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r Multivendor-Ecommerce-System-Design-Claude-Skill/skills/multivendor-ecommerce-architecture ~/.claude/skills/
cp Multivendor-Ecommerce-System-Design-Claude-Skill/agents/*.md ~/.claude/agents/        # optional: the six agents
```

**Windows PowerShell (personal scope):**

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills", "$HOME\.claude\agents" | Out-Null
Copy-Item -Recurse "Multivendor-Ecommerce-System-Design-Claude-Skill\skills\multivendor-ecommerce-architecture" "$HOME\.claude\skills\"
Copy-Item "Multivendor-Ecommerce-System-Design-Claude-Skill\agents\*.md" "$HOME\.claude\agents\"   # optional: the six agents
```

For project scope, use `<your-project>/.claude/` instead of `~/.claude/`. If a file with the same name already exists there, review it before replacing it.

**Check it.** Start a new Claude Code session, then:
1. Type `/multivendor-ecommerce-architecture`. The skill should start with a short kickoff: what you are building, your team and deadline, and Autopilot, Fast or Guided mode.
2. If you installed the agents, run `/agents` and confirm the six are listed.
3. Optionally, confirm Python can run the scripts:
   ```bash
   python ~/.claude/skills/multivendor-ecommerce-architecture/scripts/capacity_calc.py --example
   ```

**Update:** pull or download the new version and copy the folder again, replacing the old one. Your design dossier is not inside the skill folder, so it is untouched.

**Uninstall:** delete the skill folder and, if installed, the six agent files.

## B. claude.ai

1. Zip the `skills/multivendor-ecommerce-architecture/` folder, so the zip contains that folder with `SKILL.md` inside it.
2. Upload it in Claude's settings (Skills section). Custom skills need a paid plan with code execution enabled; see the Claude Help Center article "How to create custom Skills" for the current steps.

Limits on claude.ai: the agents do not exist there, so the skill runs the specialist analyses itself. The design dossier is written to the conversation's file environment, so download the files you want to keep.

## C. Claude API

Upload the same folder through the Skills API (`/v1/skills`) and use it with the code execution tool. See "Using Agent Skills with the API" in the Claude platform documentation.

## For the maintainer: before each release

1. Run the validator over the skill and agents:
   ```bash
   claude plugin validate --strict skills
   claude plugin validate --strict agents
   ```
2. Run both scripts' self-checks: `capacity_calc.py --example`, and `validate_dossier.py` on a test dossier.
3. Run the acceptance tests in `evaluations/` on the models you support.
4. Add the changes to `CHANGELOG.md`, then tag the release in Git (e.g. `v3.2.1`) so users can tell versions apart.

## Earlier version

`backup-v3-original.zip` holds the previous V3 skill and agents exactly as they were. It is excluded from Git by `.gitignore`, so it is not published. Do not install it alongside V3.2.
