---
name: pcb-design-workflow
description: Start or resume a KiCad or Altium PCB project from concept through schematic, simulation, layout, review, manufacturing, prototype testing and revision. For parts research alone use pcb-bauteilauswahl.
---

# PCB design from A to Z

Default to English. If the user writes in another language, such as German, reply in that language.

With the full installation, read [review and resume](../board-meeting/review.md) first and use [board-meeting](../board-meeting/SKILL.md) to choose the current step. Explain decisions plainly. Stay within the requested scope. The phases below are a reference, not a list to run automatically.

**STOP after every reviewable result, even within a phase.** Even when installed alone, record the revision, review ID, result, evidence and path, uncertainty, decision and one proposed step in `Projekt.md`. Present the review and wait. Only explicit approval of the current result permits that one step. A factual answer, an `OK` test status, silence, pause, rejection or stale approval does not advance work. For “OK, but …” make only the correction and present it again. On resume, show the pending review first. Safety and mandatory evidence still apply.

## Start or resume

1. Inspect the authorized project for revision, assembly variant, requirements, EDA sources and test reports. Separate revisions. For explanation-only questions, create nothing. For existing work without review history, first present the current state and earliest relevant gap.
2. Research available facts yourself. Ask short rounds of questions only about critical gaps in this decision. Recommend a solution with reasons. Label assumptions; never assume safety limits. Before connection or measurement instructions read the [safety limits](Praxis.md#safety-limits).
3. Create a separate folder per revision and variant, e.g. `PCB\A_Standard`. Run `python "<skill folder>\projekt.py" neu "<new folder>" --eda KiCad`. Other choices are `Altium` and `Offen` (undecided). Never initialize inside the original project. For an existing folder use `python "<skill folder>\projekt.py" status "<folder>"`. Without Python, follow the same structure and checks in [projekt.py](projekt.py) manually and disclose the limitation.
4. Maintain `Projekt.md` (requirements, assumptions and changes), `Pruefplan.csv` (checks and evidence) and `Messwerte.csv` yourself. Keep the existing names, headers and status codes. Do not ask the user to copy templates. An empty folder is not a result.

## Eight phases

### 01 · Requirements and concept

Prepare five separate reviews in `01_Konzept`, each with a **STOP**: (a) purpose and features, (b) black-box inputs, outputs and power, (c) alternatives with a reasoned recommendation favoring simple proven designs, (d) block diagram with interfaces and current paths, (e) testable specification and test plan. For each mandatory ID record target, unit, tolerance, operating conditions and acceptance test. Consider startup and peak loads, enclosure, connectors, fabrication rules and risks. Test blocks individually before integration.

### 02 · Parts and datasheets

Use [pcb-bauteilauswahl](../pcb-bauteilauswahl/SKILL.md) with the current `02_Bauteile` folder. If unavailable, research the exact manufacturer part number, package, original datasheet revision, margins, reliability, lifecycle, authorized suppliers, available quantity and applicable price breaks. Save manufacturer links, permitted PDFs and a dated lot comparison. Identify evidence gaps and alternatives. **STOP before 03.** Plan to reconcile the preliminary list against the actual assembly after schematic and layout work.

### 03 · Circuit and schematic

Read [circuit design and EDA](Praxis.md#circuit-design-and-eda). Size circuit blocks including power, references, protection, decoupling, levels and startup states. Document calculations with units. Derive pins, nets and test points from the block diagram. Create or update the requested schematic with suitable tools; otherwise provide an actionable connection table and identify remaining EDA work. Keep schematic revision, pin list and assessed ERC report in `03_Schaltplan`. Unresolved pins, unpowered blocks and unclear library mappings block acceptance.

### 04 · Calculation and simulation

Record predictions from 01 and 03 before simulation. Select bias, startup, load step, frequency response or tolerance analysis for the question. Check model limits and relevant combinations of supply, temperature and load. Save models or sources, netlist, tool version, parameters, raw data and target comparison in `04_Simulation`. Record numeric results under the correct type in `Messwerte.csv`. If no model is available, document the alternative calculation and outstanding test. A calculation is not a simulation run.

### 05 · Placement, routing and fit

Read [layout and fit](Praxis.md#layout-and-fit). Use constraints from 01, footprints from 02 and critical current paths from 03. Define outline, stack-up, net classes, placement order and routing. Implement the design in the available editor or deliver precise placement and routing guidance with open issues. Keep the board revision, layers and rules, position data, DRC report and fit findings in `05_Layout`. A screenshot does not verify clearance.

### 06 · Design review

Compare with the original specification, not just the schematic. Trace critical signals from function through pin, net, pad and connector contact to the actual counterpart. Check BOM, fitted parts, package, polarity and pin 1. Review ERC, DRC, schematic-board parity, thermal behavior, manufacturability and test access. If useful, swap two mappings **only in a test copy** to check detection. Record reference, impact, remedy and retest in `06_Review`. No fabrication release with unresolved mandatory criteria.

### 07 · Manufacturing and assembly

Read [manufacturing](Praxis.md#manufacturing). Create a separate package for the reviewed revision and variant in `07_Fertigung`. Inspect the exported files themselves, not just settings. Include a versioned manifest and document checks of fabrication and assembly data. Mark drafts clearly. Release, sending, ordering and assembly each require separate user decisions. A package alone authorizes none of them.

### 08 · Bring-up, measurement and closure

Read [safety limits](Praxis.md#safety-limits) and [prototype testing](Praxis.md#prototype-testing) first. Prepare the test procedure with abort criteria. Tie real readings to a particular unit, revision and firmware where applicable. Compare measurements, simulations and original targets under matching conditions. Store reports, raw data, deviations and reproducible cases in `08_Hardwaretest`. Without a prototype or readings deliver only the test plan, leaving hardware status open. Close only when appropriate evidence covers all mandatory requirements.

## Status and changes

Follow the [record rules](Praxis.md#project-records). Run `status` after significant changes and at handoff. The helper checks records and intervals, not design approval.

Preserve the old folder. Record cause, old and new revisions, affected IDs and parts. Reopen affected checks and downstream work. If only a limit changed, reassess applicable raw data. For changed parts revisit package, pinout, simulation, layout and assembly files. Remeasure fit after geometry changes. Carry evidence forward only with documented justification. Retest the original failure and affected neighboring functions after correction.

Report **state · completed work with evidence · open or failed checks · one concrete next step**. Include the folder path. A test plan, calculation, simulation and hardware measurement are distinct kinds of evidence.
