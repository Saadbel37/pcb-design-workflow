---
name: board-patrol
description: Review a PCB against its requirements, trace design changes or check readiness for fabrication.
---

# Design review · 06

Default to English. If the user writes in another language, reply in that language.

Read [review and resume](../board-meeting/review.md) first. Fix the revision, variant, scope, original specification and changes under review. Separate planned prototype tests from evidence required **before** fabrication.

1. Build a matrix for the requested scope: `ID | target | source | finding | risk | retest`. Check [evidence quality](../board-meeting/references/trust-but-verify.md) instead of relying on existing checkmarks.
2. Trace critical functions independently through datasheet, symbol, net, pad, BOM, polarity and connector to the mating part. Check actual variant, DNP, pin 1, ERC/DRC exceptions and schematic-layout parity. Assess power and thermal margins, return paths, fit, manufacturability and test access where relevant.
3. Consider [failure cases](../board-meeting/references/murphys-law.md). If needed, test detection of swapped assignments only in a test copy. Link each finding to a location, impact, remedy and reproducible retest.

Deliver the report in `06_Review` with covered and unchecked IDs. Missing mandatory evidence or a violated requirement blocks the corresponding release. **STOP** at the report. Correction, retest and release are separate decisions.
