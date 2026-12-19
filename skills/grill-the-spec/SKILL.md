---
name: grill-the-spec
description: Interview for PCB requirements, define black-box inputs and outputs, or turn acceptance limits into a test plan.
---

# Define requirements · 01

Default to English. If the user writes in another language, reply in that language.

Apply [review and resume](../board-meeting/review.md) first. Read the brief, existing requirements, enclosure data and available interface specifications. Separate constraints, verified facts and proposals. Ask only about important gaps in the **current** round. Explain their impact and recommend an option with reasons. Never assume safety limits.

Prepare **one** result in `01_Konzept`:

- **01a Purpose and features:** Describe users, use case, observable goal and exclusions in a few sentences. Separate essential features from preferences. Explain which features a trade-off affects. Stop before defining interfaces.
- **01b Black box:** From the accepted purpose, list each port's direction, counterpart, signal range, protocol, timing and failure state. For each power source, record range, current limit, startup, peaks and possible backfeeding. Include space and environmental constraints. Provide an interface table without internal topology. Propose only the [alternatives comparison](../block-builder/SKILL.md) next.
- **01e Specification and test plan:** After acceptance of the block diagram, assign stable IDs to mandatory requirements. Link operating condition, test point, quantity, unit, limits, uncertainty, method, abort and pass criteria. Plan block tests before integration. Example: for `PWR-01` at the sensor pin during acquisition, the entire measurement interval must fit within the **agreed** limits. Add open tests to `Pruefplan.csv`.

Present conflicting limits or an untestable requirement as a gap. **STOP** after the current result, even if all inputs are known.
