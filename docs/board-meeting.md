# Board Meeting: one result, one decision

[Install all 14 skills](../README.md#install-the-skills) together for any AI coding agent that supports the open [Agent Skills format](https://agentskills.io/specification). Start with `/board-meeting` or ask your agent to use the `board-meeting` skill by name. You can also call a specialist directly or keep using `/pcb-design-workflow` and `/pcb-bauteilauswahl`.

All skills use **English by default**. If you write in German or another language, your agent replies in that language. The same review rules apply in every language.

## Who does what

The [coordinator](../skills/board-meeting/SKILL.md) selects only the instructions needed for the current decision. The specialists are skills your agent reads, not separate services or eleven agents running in parallel. `/paper-trace` keeps engineering records up to date across all eight phases.

![The coordinator connects 11 specialists to five shared references. Two built-in mechanisms stop work for approval and record decisions and revisions.](diagrams/architecture.svg)

*The specialists divide the work, not the timeline. For example, part selection and layout can both use the same thermal checks.*

| Specialist | Example of one result |
| --- | --- |
| [`/grill-the-spec`](../skills/grill-the-spec/SKILL.md) | A measurable requirement and its acceptance test |
| [`/block-builder`](../skills/block-builder/SKILL.md) | A comparison of architectures or the selected block diagram |
| [`/part-scout`](../skills/part-scout/SKILL.md) | A documented part recommendation with alternatives |
| [`/ohms-lawyer`](../skills/ohms-lawyer/SKILL.md) | A worst-case calculation with margins |
| [`/net-detective`](../skills/net-detective/SKILL.md) | A pin-to-connector trace or an electrical rules report |
| [`/spice-lab`](../skills/spice-lab/SKILL.md) | A simulation compared with a prediction |
| [`/route-master`](../skills/route-master/SKILL.md) | A layout, return path or enclosure fit check |
| [`/board-patrol`](../skills/board-patrol/SKILL.md) | Findings against the original requirements |
| [`/fab-ready`](../skills/fab-ready/SKILL.md) | A checked manufacturing or assembly export |
| [`/reality-check`](../skills/reality-check/SKILL.md) | A safe test plan or a measurement compared with its target |
| [`/paper-trace`](../skills/paper-trace/SKILL.md) | A revision-specific report linking requirements, decisions and evidence |

Five shared references ship **inside** the coordinator, not as additional commands: [watt-budget](../skills/board-meeting/references/watt-budget.md) for power, [keep-it-cool](../skills/board-meeting/references/keep-it-cool.md) for temperature, [ground-control](../skills/board-meeting/references/ground-control.md) for return paths, [murphys-law](../skills/board-meeting/references/murphys-law.md) for failures and [trust-but-verify](../skills/board-meeting/references/trust-but-verify.md) for evidence.

Two [mandatory mechanisms](../skills/board-meeting/review.md) govern the work. `circuit-breaker` stops for a decision. `design-diary` records the revision, variant, review ID, decision and pending step. For a new board, the [first five reviews](guide.md#1-decide-what-the-board-must-do) separate the goal, external interfaces, alternatives, block diagram and acceptance plan.

## One part, two checks

Suppose a linear regulator supplies **3.3 V** from **5 V** at **100 mA**. Ignoring the regulator's own supply current, its estimated loss is `(5 V − 3.3 V) × 0.10 A = 0.17 W`. That number alone cannot tell us how hot the part will get on this board.

![A regulator datasheet feeds a power estimate and a thermal check. The documentation specialist brings the estimate and missing board conditions to the user for review.](diagrams/part-selection.svg)

*The proposed next step is to check the thermal assumptions, not to accept or buy the regulator.*

Use `/part-scout` for the [part comparison](guide.md#2-choose-parts-that-fit-the-job). Once the loss calculation is the agreed task, `/ohms-lawyer` uses the selected package and datasheet to estimate the loss. `/paper-trace` records the calculation separately from any simulation or measurement. The thermal check stays open until the board conditions are known and the check is authorized.

## What your answer authorizes

Your agent stops after **one reviewable result**, even in the middle of a phase. It shows the revision, result, evidence, file location where applicable, uncertainty and one proposed next step.

![Only an explicit OK permits the named next step. Edits return for review, rejection stops progress, pause saves the review, and a technical answer leaves approval pending.](diagrams/approval.svg)

*“The board has two layers” supplies information. “OK, check the thermal assumptions” authorizes just that check.*

“OK, but use a different package” requests an edit and a fresh review, not the thermal check. Rejection stops work. Silence, a technical answer or a check marked `OK` in a file cannot authorize a step. After a pause you see the same pending result again.

**An OK cannot waive safety limits or missing checks.** Releasing a design, sending files to a recipient, ordering parts and authorizing assembly each require a separate decision. Approving one does not approve the others.

## What carries forward

The [evidence trail](guide.md#trace-a-requirement-through-the-project) stays in the existing project formats. The [local review helper](../skills/board-meeting/review.py) appends decisions to `Review.jsonl` in the working folder. It rejects stale IDs, mismatched scopes and invalid transitions. It neither interprets human intent nor executes a step. Your agent must interpret your reply and check the actual files; the log is not a permission system or a safety interlock.

[Resume in the same folder](guide.md#pause-and-resume). If a session ended during an action, verify what actually happened before considering a retry. If you change the regulator, preserve the original revision and [reopen the affected checks](guide.md#when-the-design-changes). Approval of the old package does not cover a different one.
