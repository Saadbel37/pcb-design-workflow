# PCB Design from A to Z

Use GitHub Copilot with **KiCad** or **Altium Designer** to plan a printed circuit board, review an existing design or test a prototype. Keep each revision and assembly variant in its own folder so you can see what passed, what failed and what still needs evidence.

## Start with Copilot

Start with **`/board-meeting`**. Copilot presents **one result at a time**, even within a phase. It shows the evidence, what remains uncertain, where the work is saved and one proposed next step. Only your explicit approval of that result authorizes that step.

| Skill | What to ask for |
| --- | --- |
| [`/board-meeting`](skills/board-meeting/SKILL.md) | Start or resume a project. The coordinator selects the specialists for the current decision. |
| [11 direct specialist commands](docs/board-meeting.md#who-does-what) | Ask for one task, e.g. `/net-detective` for a pin check or `/spice-lab` for a simulation. |
| [`/pcb-design-workflow`](skills/pcb-design-workflow/SKILL.md) | Keep using the original eight-phase entry point with the same review stops. |
| [`/pcb-bauteilauswahl`](skills/pcb-bauteilauswahl/SKILL.md) | Research parts independently or in phase 02. Keep the existing reports and supplier comparisons. |

Install **all 14 skills together** with a recent [GitHub CLI](https://cli.github.com/) that supports `gh skill`. The skills read shared files from neighboring directories; no server is needed.

```sh
gh skill install Saadbel37/pcb-design-workflow --all --agent github-copilot --scope user
gh skill list --agent github-copilot --scope user
```

If upgrading, back up local edits before replacing the old copies. Check the list against the entries above. Open a fresh Copilot session in a new project folder or a working copy of your design. The instructions and helper messages are in German; you can ask for English:

> /board-meeting Reply in English. I need ten 3.3 V temperature sensor boards in KiCad. Each sends readings over I²C. Start revision A with the purpose and essential features.

The first review is about the goal, not the circuit. “The board has two layers” adds information. “OK, but change the connector” requests a revision. Neither advances the design. [See how to approve, edit, pause or resume](docs/board-meeting.md#what-your-answer-authorizes).

Already have a board? [Resume from your KiCad files or Altium exports](docs/guide.md#open-your-project-folder-and-give-copilot-a-goal). Without the design tools, Copilot can review exports but cannot claim that a design check ran.

## Follow the eight steps

![Eight PCB phases from requirements through prototype testing, with two example review stops.](docs/diagrams/workflow.svg)

*The pause marks are examples. Each reviewable result gets its own stop, including five separate decisions in phase 01.*

[Follow the temperature sensor walkthrough](docs/guide.md#follow-the-eight-steps) to see what belongs in each folder. A simulation predicts how the board might behave. Without measurements from the actual prototype, hardware verification stays open.

## Read a test result

A reading of **3.21 ± 0.02 V** could be as low as 3.19 V. With a 3.20 V minimum, the check stays open. [Compare pass, open and fail examples](docs/guide.md#read-a-test-result) or [see which checks to repeat after a part change](docs/guide.md#when-the-design-changes).

## Try it without Copilot

The [Python quickstart](docs/guide.md#try-it-without-copilot) shows how to create a revision folder and check the records with Python 3.10 or newer. The scripts do not draw a board, approve a design or order parts.
