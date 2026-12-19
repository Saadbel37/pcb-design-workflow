# PCB Design from A to Z

Use GitHub Copilot with **KiCad** or **Altium Designer** to plan a printed circuit board, review an existing design or test a prototype. Keep each revision and assembly variant in its own folder so you can see what passed, what failed and what still needs evidence.

## Start with Copilot

This repository contains **two installable skills**:

| Skill | What to ask for |
| --- | --- |
| [`pcb-design-workflow`](skills/pcb-design-workflow/SKILL.md) | Start or resume a board design. Follow all eight steps or focus on one, such as layout review. |
| [`pcb-bauteilauswahl`](skills/pcb-bauteilauswahl/SKILL.md) | Check a parts list, compare suppliers or find a replacement. Use it on its own or in step 2 of the workflow. |

Install both with a recent [GitHub CLI](https://cli.github.com/) that supports `gh skill`:

```sh
gh skill install Saadbel37/pcb-design-workflow --all --agent github-copilot --scope user
gh skill list --agent github-copilot --scope user
```

Check that the list includes both names. Open a new project folder or a working copy of your design. The skill instructions and tool messages are in German. You can ask Copilot to reply in English:

> Use `pcb-design-workflow` and reply in English. I need ten 3.3 V temperature sensor boards in KiCad. Each sends readings over I²C. Ask about missing requirements and draft a test plan for revision A.

Already have a board? [Resume from your KiCad files or Altium exports](docs/guide.md#open-your-project-folder-and-give-copilot-a-goal). Without the design tools, Copilot can review exports but cannot claim that a design check ran.

## Follow the eight steps

![From an idea through requirements, parts, schematic, simulation, layout, design review, manufacturing and prototype tests. The marked review stops are proposed, not installed.](docs/diagrams/workflow.svg)

*The numbered steps exist today. The pause marks show where the proposed Board Meeting design could stop for your review.*

[Follow the temperature sensor walkthrough](docs/guide.md#follow-the-eight-steps) to see what belongs in each folder. A simulation predicts how the board might behave. Without measurements from the actual prototype, hardware verification stays open.

## Read a test result

A reading of **3.21 ± 0.02 V** could be as low as 3.19 V. With a 3.20 V minimum, the check stays open. [Compare pass, open and fail examples](docs/guide.md#read-a-test-result) or [see which checks to repeat after a part change](docs/guide.md#when-the-design-changes).

## Try it without Copilot

The [Python quickstart](docs/guide.md#try-it-without-copilot) shows how to create a revision folder and check the records with Python 3.10 or newer. The scripts do not draw a board, approve a design or order parts.

## Board Meeting (proposal)

[Explore the proposed architecture and review process](docs/board-meeting.md). The proposal shows how specialists could share evidence and stop for your decision, even within a step. **Board Meeting is not an installable skill.**
