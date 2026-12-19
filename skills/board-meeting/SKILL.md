---
name: board-meeting
description: Start or resume a PCB project in KiCad or Altium with explicit review after each result. Coordinate requirements, circuit design, verification and manufacturing.
---

# Board Meeting

Default to English. If the user writes in another language, such as German, reply in that language. Produce **one reviewable result** even when asked to do everything. Then end the turn. The phases are a map, not a batch job.

1. Read the [mandatory circuit-breaker and design-diary rules](review.md) before starting. Check the current review and the user's decision first. A pending review takes priority over the phase number.
2. Start a new board at **01a**. For a focused request, address only the named question. For existing work without a review history, first present the verified state and earliest relevant gap. Preserve originals. Follow the [practical guide](../pcb-design-workflow/Praxis.md) for EDA, safety and records.
3. Read only the instructions below needed for this decision. Use the same revision, scope and requirement IDs throughout. Work in one context, without running phases in parallel. Stop at any independently reviewable intermediate result.
4. Maintain the [engineering records](../paper-trace/SKILL.md) at every result and decision. Present one combined review using `review.md`, then **STOP**. Documentation and handoff do not start the next task.

## Choose one review

| Phase | Question and instructions |
| --- | --- |
| 01a | [Purpose, users, essential features and exclusions](../grill-the-spec/SKILL.md) |
| 01b | [Black box: inputs, outputs and power](../grill-the-spec/SKILL.md) |
| 01c | [Alternative designs and a reasoned recommendation](../block-builder/SKILL.md) |
| 01d | [Block diagram of the accepted design with interfaces](../block-builder/SKILL.md) |
| 01e | [Testable specification and matching test plan](../grill-the-spec/SKILL.md) |
| 02 | [Check a part or replacement](../part-scout/SKILL.md) |
| 03 | [Size one block](../ohms-lawyer/SKILL.md) or [check the circuit, pins and nets](../net-detective/SKILL.md) |
| 04 | [Predict a limiting case](../ohms-lawyer/SKILL.md) or [test a model against the prediction](../spice-lab/SKILL.md) |
| 05 | [Placement, routing or mechanical fit](../route-master/SKILL.md) |
| 06 | [Review the design independently against requirements](../board-patrol/SKILL.md) |
| 07 | [Prepare or verify fabrication or assembly files](../fab-ready/SKILL.md) |
| 08 | [Plan a prototype test or evaluate measurements](../reality-check/SKILL.md) |

Phase 01 requires **five separate reviews**. Research available facts yourself and ask a few related questions at a time. Prefer the simplest proven solution. Test individual blocks at defined interfaces and loads, then their interaction, then the full system. Leave tests open until they can be performed.

Consult the relevant reference for [power](references/watt-budget.md), [temperature](references/keep-it-cool.md), [return paths](references/ground-control.md), [failure cases](references/murphys-law.md) or [evidence](references/trust-but-verify.md). These are aids, not additional tasks.
