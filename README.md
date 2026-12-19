# Board Meeting · PCB design with AI coding agents

Design or review a board in **KiCad** or **Altium Designer** with any AI coding agent that supports the open [Agent Skills `SKILL.md` standard](https://agentskills.io/specification). All 14 skills use **English by default**. Write in German or another language and your agent replies in that language.

Board Meeting asks your agent to stop after **one reviewable result**, even in the middle of a phase. It shows the evidence, uncertainties, file location and one proposed next step. Your explicit approval authorizes only that step.

[Quick start](#install-the-skills) · [14 skills](#choose-a-skill) · [Eight phases](#follow-the-eight-steps) · [Python only](#use-python-without-an-agent)

## Install the skills

Choose **one** method. Install all 14 skills together because they read files from neighboring skill folders. No server is needed. If upgrading, back up local edits before replacing existing copies.

**Skills CLI** · With Node.js installed, run the [Skills CLI](https://github.com/vercel-labs/skills) and select all 14 skills for your agent:

```sh
npx skills add Saadbel37/pcb-design-workflow
```

**GitHub CLI** · With a recent [GitHub CLI](https://cli.github.com/), replace `<agent>` with `claude-code`, `cursor`, `codex`, `github-copilot`, `gemini-cli`, `opencode`, `universal` or another target listed by `gh skill install --help`:

```sh
gh skill install Saadbel37/pcb-design-workflow --all --agent <agent> --scope user
```

To choose the agent and scope interactively, run `gh skill install Saadbel37/pcb-design-workflow --all` in a terminal.

**Manual install** · Download or clone this repository. Copy all 14 folders inside [`skills/`](skills/) into your agent’s skills directory, such as `.agents/skills/` in your project. Keep each folder intact, including its scripts and references.

## Start a board

Open a fresh agent session in a new project folder or a working copy of your board. Check that your agent can find the [14 skills](#choose-a-skill). If it supports slash commands, use `/board-meeting`. Otherwise, start with “Use the `board-meeting` skill.”

```text
/board-meeting I need ten 3.3 V temperature sensor boards
in KiCad. Each sends readings to a controller over I²C. Start revision A.
Show me the purpose and essential features first, then wait for my review.
```

The first review covers the goal, not the circuit. “OK, define the inputs, outputs and power” approves that next step. “OK, but add a display” brings back a revised goal for review.

Already have a design? [Start from KiCad files or Altium exports](docs/guide.md#open-your-project-folder-and-give-your-agent-a-goal) or [resume a pending review](docs/guide.md#pause-and-resume).

## Choose a skill

The **coordinator** [`/board-meeting`](skills/board-meeting/SKILL.md) starts or resumes a project and selects the specialists for the current decision. You can also call any specialist directly. The same review stops apply.

| 11 specialists | What to ask for |
| --- | --- |
| [`/grill-the-spec`](skills/grill-the-spec/SKILL.md) | Turn a goal into measurable requirements and acceptance tests. |
| [`/block-builder`](skills/block-builder/SKILL.md) | Compare architectures or draw the chosen block diagram. |
| [`/part-scout`](skills/part-scout/SKILL.md) | Compare parts, exact replacements and supplier offers. |
| [`/ohms-lawyer`](skills/ohms-lawyer/SKILL.md) | Calculate worst-case electrical or thermal margins. |
| [`/net-detective`](skills/net-detective/SKILL.md) | Trace a connection or interpret a schematic rules check. |
| [`/spice-lab`](skills/spice-lab/SKILL.md) | Compare a simulation with a prediction. |
| [`/route-master`](skills/route-master/SKILL.md) | Check placement, routing, return paths or enclosure fit. |
| [`/board-patrol`](skills/board-patrol/SKILL.md) | Review the design against the original requirements. |
| [`/fab-ready`](skills/fab-ready/SKILL.md) | Prepare or verify manufacturing and assembly files. |
| [`/reality-check`](skills/reality-check/SKILL.md) | Plan a safe prototype test or evaluate measurements. |
| [`/paper-trace`](skills/paper-trace/SKILL.md) | Link decisions, requirements and reports across revisions. |

| Original skills | Still supported |
| --- | --- |
| [`/pcb-design-workflow`](skills/pcb-design-workflow/SKILL.md) | Continue the eight-phase workflow with your existing project files. |
| [`/pcb-bauteilauswahl`](skills/pcb-bauteilauswahl/SKILL.md) | Research parts independently or in phase 02. |

![The coordinator selects from 11 specialists. Five shared references support their work, and two mechanisms manage reviews and revision history.](docs/diagrams/architecture.svg)

The **five shared references** are reading material, not commands: [power budgets](skills/board-meeting/references/watt-budget.md), [thermal limits](skills/board-meeting/references/keep-it-cool.md), [return paths](skills/board-meeting/references/ground-control.md), [failure cases](skills/board-meeting/references/murphys-law.md) and [evidence checks](skills/board-meeting/references/trust-but-verify.md).

## Review one result at a time

Two [built-in mechanisms](skills/board-meeting/review.md) work without extra commands. **`circuit-breaker`** stops for your decision. **`design-diary`** records the revision, variant, review ID and pending step so you can resume without repeating an action.

![A regulator estimate awaits a decision. Approval permits only the named check, edits require another review, and rejection, pause or a technical answer do not advance the design.](docs/diagrams/approval.svg)

In the [regulator example](docs/board-meeting.md#one-part-two-checks), a **0.17 W** loss estimate does not prove the part will stay cool. “The board has two layers” adds information, not approval. An `OK` in a test report is not permission either. [Release, file sharing, purchasing and assembly](docs/board-meeting.md#what-your-answer-authorizes) each require a separate decision.

## Follow the eight steps

![Eight PCB phases from requirements through prototype testing, with two example review stops.](docs/diagrams/workflow.svg)

The pause marks are examples. [Phase 01 alone has five stops](docs/guide.md#1-decide-what-the-board-must-do): purpose and features, inputs and outputs including power, alternatives, the block diagram, then the testable specification and test plan.

[Follow the sensor walkthrough](docs/guide.md#follow-the-eight-steps). Keep each revision and assembly variant in its own folder. [Trace a requirement](docs/guide.md#trace-a-requirement-through-the-project) from calculation to simulation to measurement, and [reopen affected checks](docs/guide.md#when-the-design-changes) when a part changes. Approval from an older revision does not carry over.

## Read a test result

A reading of **3.21 ± 0.02 V** could be as low as 3.19 V. With a 3.20 V minimum, [the check stays open](docs/guide.md#read-a-test-result). Reviewing an export does not mean a design check ran. A simulation cannot replace a measurement on the actual prototype.

**Approval never overrides safety limits or missing evidence.** If the power source, current limits or stored energy are unclear, stop at safe planning. For mains power or voltages above 50 V DC or 30 V AC RMS, seek qualified supervision. See the [safety rules](skills/pcb-design-workflow/Praxis.md#safety-limits).

## Use Python without an agent

The [Python quickstart](docs/guide.md#use-python-without-an-agent) shows how to create a revision folder and check the records with Python 3.10 or newer. The scripts do not draw a board, approve a design or order parts.
