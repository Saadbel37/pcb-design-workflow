---
name: reality-check
description: Plan safe PCB bring-up, evaluate prototype measurements and uncertainty, or isolate a hardware discrepancy.
---

# Prototype testing · 08

Default to English. If the user writes in another language, reply in that language.

First read [review and resume](../board-meeting/review.md), [safety limits](../pcb-design-workflow/Praxis.md#safety-limits) and [prototype testing](../pcb-design-workflow/Praxis.md#prototype-testing). Identify the unit, revision, variant, firmware, source, current limit, stored energy and test objective. With unclear hazards, limit work to safe planning or document review. Do not assume generic limits.

- **Test plan:** Derive voltage, current and temperature limits and abort conditions from evidence. Plan unpowered checks first, then supply, individual blocks and finally integration. Specify each test point, reference, instrument, range, loading, conditions, expected interval and abort criterion. **STOP** before execution.
- **Evaluation:** Link actual raw data to the unit and test ID. Check time window, units, resolution, setup and absolute uncertainty. Compare against specification, calculation and simulation under matching conditions using the [evidence rules](../board-meeting/references/trust-but-verify.md). Stop testing for overcurrent or unexpected heating. Do not propose further load tests in that state.
- **Discrepancy:** Separate possible measurement errors, model limitations and hardware causes. Propose one safe discriminating test changing one variable. After a correction, reassess the original failure and neighboring functions.

Deliver one result in `08_Hardwaretest` with raw data links. Only real readings count as `Messung`. Without a prototype or data, leave hardware status open. **STOP** after the requested finding. Close only when appropriate evidence covers all mandatory criteria.
