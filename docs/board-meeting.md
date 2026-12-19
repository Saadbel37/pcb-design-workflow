# Board Meeting: a proposed review process

**Design proposal only.** Today you can [install two skills](../README.md#start-with-copilot): one for the [eight-step workflow](../README.md#follow-the-eight-steps) and one for part selection. The names in the diagram below describe proposed roles, not commands. The example follows one decision: which regulator to use on a temperature sensor board.

## Who does what

The coordinator, `board-meeting`, would ask only the specialists needed for the current decision. Several could contribute to the same step. One specialist, `paper-trace`, would keep the formal documentation up to date across all eight steps.

![The coordinator connects 11 specialists to five shared references. Two built-in mechanisms stop work for approval and record decisions and revisions.](diagrams/architecture.svg)

*The specialists divide the work, not the timeline. For example, part selection and layout can both use the same thermal checks.*

| Work | Proposed specialists |
| --- | --- |
| Define the board | `grill-the-spec` turns needs into testable requirements. `block-builder` maps the circuit blocks and interfaces. |
| Design the circuit | `part-scout` compares parts. `ohms-lawyer` calculates limits. `net-detective` checks the schematic and connections. |
| Predict and inspect | `spice-lab` runs simulations. `route-master` handles layout. `board-patrol` reviews the design against the requirements. |
| Prepare and verify | `fab-ready` checks manufacturing files. `reality-check` compares prototype measurements with the targets. |
| Document every step | `paper-trace` links requirements, sources and reports to the relevant revision. |

The five shared references cover power budgets (`watt-budget`), thermal limits (`keep-it-cool`), grounding and return paths (`ground-control`), failure cases (`murphys-law`) and evidence checks (`trust-but-verify`).

Two mechanisms would always apply. `circuit-breaker` stops work for a decision. `design-diary` records the decision, revision and pending work so a later session can resume at the right point.

## One part, two checks

Suppose a linear regulator supplies **3.3 V** from **5 V** at **100 mA**. Ignoring the regulator's own supply current, its estimated loss is `(5 V − 3.3 V) × 0.10 A = 0.17 W`. That number alone cannot tell us how hot the part will get on this board.

![A regulator datasheet feeds a power estimate and a thermal check. The documentation specialist brings the estimate and missing board conditions to the user for review.](diagrams/part-selection.svg)

*The proposed next step is to check the thermal assumptions, not to accept or buy the regulator.*

`part-scout` would record the exact part number, package and manufacturer’s datasheet revision. `ohms-lawyer` would use the two references to check losses and temperature rise. If the datasheet assumes more copper than the board provides, `paper-trace` would flag the difference, link the source and leave the thermal check open.

With today's skills, ask `pcb-bauteilauswahl` for the [part comparison](guide.md#2-choose-parts-that-fit-the-job). Use `pcb-design-workflow` to follow up on the electrical and layout checks.

## What your answer authorizes

The coordinator would stop after **one reviewable result**, even in the middle of a phase. It would show the evidence, the uncertainty and one proposed next step. You could then decide what happens to that result.

![Only an explicit OK permits the named next step. Edits return for review, rejection stops progress, pause saves the review, and a technical answer leaves approval pending.](diagrams/approval.svg)

*“The board has two layers” supplies information. “OK, check the thermal assumptions” authorizes just that check.*

An edit requires a fresh review. If you pause, the saved review stays pending when you return. If you reject the result, work does not advance. A technical answer is never approval, and a check marked `OK` in a file is not your permission to act.

**An OK cannot waive safety limits or missing checks.** Releasing a design, sending files to a recipient, ordering parts and authorizing assembly each require a separate decision. Approving one does not approve the others.

## What carries forward

The proposed roles would use the [same evidence trail](guide.md#trace-a-requirement-through-the-project) as the current workflow. If you change the regulator, preserve the original revision and [reopen the affected checks](guide.md#when-the-design-changes). A decision about the old package does not approve a different one.
