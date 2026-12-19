# Walkthrough: ten temperature sensor boards

[Install the skills](../README.md#install-the-skills) · [Eight steps](#follow-the-eight-steps) · [Test results](#read-a-test-result) · [Python commands](#use-python-without-an-agent) · [Revisions](#when-the-design-changes)

This guide follows “use 3.3 V” from a design request to a test on the finished board. Use [Board Meeting](board-meeting.md) for coordination, a specialist for a single question or either original command. Each pauses after one reviewable result.

## Open your project folder and give your agent a goal

Use any AI coding agent that supports the open [Agent Skills format](https://agentskills.io/specification). The examples use slash commands. If your agent starts skills by name, replace `/board-meeting` with “Use the `board-meeting` skill” and do the same for other skills.

The skills use **English by default**. Write in German or another language and your agent replies in that language. The Python helpers use English messages. For compatibility with existing projects, keep the original command names, folder and file names, CSV headers, JSON keys and status codes exactly as shown.

**For a new KiCad board**, open an empty project folder and try this prompt:

> /board-meeting I want to build ten temperature sensor boards in KiCad. Each board runs on 3.3 V and sends readings to a controller over I²C. Start with revision A. Guide me through all eight steps, one decision at a time.

**For an existing Altium board**, open a working copy of the project and try:

> /pcb-design-workflow Review revision B of my Altium Designer board with the standard set of parts fitted. Read the existing reports. Tell me what has passed, what is still open, and which check to do next. Leave the original files unchanged.

**For parts only**, give your agent a parts list or a set of requirements:

> /pcb-bauteilauswahl Compare temperature sensors for ten boards plus two spares. Check the voltage range, package and availability. Link the manufacturer’s datasheet for each candidate and flag anything you cannot verify.

For a standalone comparison, look under `Bauteile` rather than `02_Bauteile`. For a single check you can also call a specialist directly, for example `/net-detective Trace SDA from the sensor to the cable connector.`

Use files from the **same revision and assembly variant**. A revision is a version of the design. A variant tells you which parts are fitted to that version.

- **KiCad:** Keep the project (`.kicad_pro`), schematic (`.kicad_sch`), board (`.kicad_pcb`), and libraries together.
- **Altium Designer:** If your agent cannot open the project in Altium, provide a PDF schematic, a list of connections, a parts list, part positions, and check reports.

Without access to the design software, your agent can review exports and list the checks you still need to run. Ask for the report before treating a check as complete.

## Follow the eight steps

Each step has a folder. The [workflow map](diagrams/workflow.svg) shows the order, not a batch job. Your agent checks available sources first, asks a few related questions and explains its recommendation. Review the result, evidence, uncertainties, file location and proposed action before approving that action alone.

### 1. Decide what the board must do

Expect **five separate stops** before selecting parts:

1. Confirm the purpose and essential features, such as sending temperature readings to a controller.
2. Define the board as a black box: inputs, outputs, power source and limits.
3. Compare alternatives, favoring a simple proven design that meets the constraints.
4. Review the chosen block diagram, interfaces and power paths.
5. Agree on measurable requirements and the test plan. Test individual blocks before integrating them.

For example, after the first review, “OK, define the inputs, outputs and power” authorizes only the second result. “OK, but add a local display” revises the first result and brings it back for review. Never guess missing safety limits.

“Use 3.3 V” does not tell us when to pass or fail a test. Give the requirement a name and set limits. For our example:

> **PWR-01:** While the sensor takes a reading at room temperature, the voltage at its power pin must be between **3.20 V and 3.40 V**.

Also decide how accurate the temperature reading must be, how much space the board has, and how it gets power. Save the requirements, a drawing of the main parts and their connections, and the planned checks in `01_Konzept`.

### 2. Choose parts that fit the job

Check the manufacturer's data sheet first. Can the sensor work across the full voltage and temperature range? Does its package fit the board? Record the exact manufacturer part number and the reason for your choice.

Ten boards with one sensor each plus two spares need **12 sensors**. If a supplier only sells packs of eight, you pay for **16 sensors**. Check that they can arrive on time, then compare the cost of the full order. If you cannot confirm the price or stock level, leave it open rather than entering zero.

In `02_Bauteile`, the parts skill saves the decision in `Auswahl.md`, supplier offers in `Angebote.csv`, and source links for each part. See the [selection guide](../skills/pcb-bauteilauswahl/Auswahlhilfe.md) and a [sample record for a voltage regulator](../skills/pcb-bauteilauswahl/Beispiel.json).

### 3. Draw the circuit

A **schematic** shows how the parts connect. Our sensor uses I²C, a link with two signals: data (`SDA`) and clock (`SCL`). Follow each signal from the sensor pin to the correct connector pin.

Run an **electrical rules check (ERC)** to find problems such as missing connections. Review each warning. Save the schematic, pin list, and ERC report in `03_Schaltplan`.

### 4. Predict what will happen

Write down the expected result before running a simulation. For example, will the supply drop below 3.20 V when the sensor starts a reading? Use a model that covers those conditions and compare its result with `PWR-01`.

Save the model, settings, results, and comparison in `04_Simulation`. If you only have a calculation, label it as a calculation. Neither a calculation nor a simulation replaces a measurement on the board.

### 5. Place the parts and connect them on the board

The **layout** shows where the parts sit and how copper tracks connect them. Check each **footprint**, the pattern of pads where a part is soldered. Keep the temperature sensor away from parts that get hot, or it may measure their heat instead of the room.

Run a **design rule check (DRC)** for issues such as tracks too close together. Check separately that the connector fits the case. Save the layout, rules, DRC report, and fit checks in `05_Layout`.

### 6. Review the design against the original goal

Compare the schematic, board, parts list, and cable. For example, the board can pass its rule checks even if the cable swaps the data and clock signals. Check the pins at **both ends**.

In `06_Review`, record each problem, its effect, the fix, and the result of checking again. Resolve open requirements before releasing the design.

### 7. Prepare the manufacturing files

The board maker needs the layer drawings (often **Gerber files**) and drill files. The assembler needs a **bill of materials (BOM)** listing the parts and a **pick-and-place file** showing where each part goes and which way it faces.

Open the exported files in a separate viewer. Check the outline, holes, part positions, and orientation. Keep the checked package for this revision and variant in `07_Fertigung`. **Release, sending files, ordering and assembly each need your separate permission.**

### 8. Test the real board

Before applying power, agree on safe voltage, current, and temperature limits and when to stop. If the risks are unclear, stop at the test plan and get qualified help.

On the prototype, check `PWR-01` under the conditions from step 1. Compare the sensor reading with a reference thermometer. Save the board ID, test conditions, instrument details, raw readings, and report in `08_Hardwaretest`. If you have no prototype yet, leave the hardware checks open.

## Trace a requirement through the project

Keep `PWR-01` in the project log, the test plan and the report. Give each run its own ID, such as `PWR-01-1`. That way a new run does not erase the reason for an earlier decision.

![PWR-01 links the project log and test plan to separate records for calculations, simulations and board measurements. Reviewers use the linked reports to update the check.](diagrams/documentation.svg)

*A plan says what to test. Only a reading from an identified board counts as a hardware measurement.*

After a change, `/paper-trace` records the reason in `Projekt.md`, updates affected checks in `Pruefplan.csv` and checks the records again. It maintains this trail throughout the design. The [Python example](#use-python-without-an-agent) shows the file formats.

## Pause and resume

Say “Pause here.” Reopen the same working folder and start with `/board-meeting Resume revision A, Standard variant. Show the pending review.` Your agent checks the saved scope and files before presenting the result again. Resuming does not approve it. If the design changed, [reopen the affected checks](#when-the-design-changes) instead.

The review helper adds `Review.jsonl` when there is a review to record. It does not change the three files created by `projekt.py neu`. With no Python, the agent keeps the history in `Projekt.md` or, for standalone parts research, `Bauteile/Review.md`. A technical `OK` in a report is never a decision to advance.

## Read a test result

A reading of **3.21 V** looks like a pass. But if the measurement uncertainty is **±0.02 V**, the range to check is **3.19 to 3.23 V**. Part of that range is below 3.20 V, so the reading does not prove a pass.

![Three example readings with their uncertainty ranges. The shaded area runs from 3.20 V to 3.40 V.](bilder/messung.svg)

These are **example readings**, not measurements from a real prototype. Both limits count as allowed values.

| Reading | Range to check | Result | Why |
| --- | --- | --- | --- |
| 3.30 ± 0.01 V | 3.29 to 3.31 V | `OK` (pass) | The whole range is inside the limits. |
| 3.21 ± 0.02 V | 3.19 to 3.23 V | `OFFEN` (open) | The range crosses a limit. |
| 3.16 ± 0.01 V | 3.15 to 3.17 V | `FEHLER` (fail) | The whole range is outside the limits. |

## Use Python without an agent

You can create a project folder and check its records with **Python 3.10 or newer**. No extra packages are needed. The scripts do not draw a board, run KiCad or Altium, or order parts.

Download or clone this repository. Open PowerShell in the folder that contains `skills` and run:

```powershell
python .\skills\pcb-design-workflow\projekt.py neu .\PCB\A_Standard --eda KiCad
python .\skills\pcb-design-workflow\projekt.py status .\PCB\A_Standard
```

`neu` means “new”. It creates `PCB\A_Standard` for revision A and will not overwrite an existing folder. Use `--eda Altium` for Altium Designer or `--eda Offen` if you have not chosen a tool yet.

**Check your result:** Open `PCB\A_Standard`. You should see the eight step folders and these three files:

| File | What to put in it |
| --- | --- |
| `Projekt.md` | The goal, requirements, assumptions, and changes to the design. |
| `Pruefplan.csv` | The test plan. Keep the eight required checks (`P01` to `P08`) and add checks for your own requirements. |
| `Messwerte.csv` | One row per calculation (`Berechnung`), simulation (`Simulation`), or real measurement (`Messung`). |

The first `status` run shows `OFFEN` and returns **exit code 1**. This is expected: you have a plan, but no test results yet.

### Record a result and check again

Keep both CSV files in UTF-8 with semicolons between fields. In `Pruefplan.csv`, set `Status` to `OK` only when a report shows that the check passed. In `Beleg` (evidence), enter the path to that report **relative to the revision folder**, such as `08_Hardwaretest\PWR-01.txt`.

<details>
<summary>Example: how to read a row in Messwerte.csv</summary>

This example uses the 3.21 V reading above. The first line is the header already in the file. Use your own readings and reports for a real project.

```csv
ID;Art;Pruefpunkt;Bedingung;Einheit;Min;Max;Ist;Unsicherheit;Beleg
PWR-01-1;Messung;Sensor supply;Taking a reading at room temperature;V;3.20;3.40;3.21;0.02;08_Hardwaretest\PWR-01.txt
```

`ID` identifies this test run. `Art` says where the result came from. `Pruefpunkt` is what you checked, `Bedingung` describes the conditions, and `Einheit` is the unit. Use the same unit for the limits (`Min`, `Max`), reading (`Ist`), and uncertainty (`Unsicherheit`).

The result stays `OFFEN` because 3.21 minus 0.02 is 3.19 V, below the minimum. A report can document an open result without turning it into a pass.

</details>

After you update the files, run **only the `status` command** again. It reads the records without changing them. It returns `0` when all recorded checks pass, `1` when a check is open or failed, and `2` for invalid input.

Step 8 needs at least one passing `Messung` with a non-empty evidence file. The tool checks numbers and file links. It cannot judge the quality of a report or approve a board for use.

## When the design changes

Keep revision A and start a separate folder for revision B. Log the reason, affected requirement IDs and changed parts. If you replace the sensor, go back to step 2. Reopen the checks that depend on the old part, including downstream checks that previously passed.

![Revision B branches from preserved revision A. A sensor change reopens pin, footprint and supply checks. Repeat affected tests and review the new evidence before closing them.](diagrams/revisions.svg)

*An old report still describes revision A. Record why it applies before you use it for B.*

If only a limit changed, you may be able to compare the original raw readings with the new limit under the same conditions. A new sensor needs new checks on the changed board. Repeat the original failure case and test nearby functions. If the fix affects another check, reopen that check too.

For more detail, see the [design, safety, and test guide](../skills/pcb-design-workflow/Praxis.md).
