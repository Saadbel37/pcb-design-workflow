# PCB Design from A to Z

![From idea to prototype: tweezers hold a chip above a circuit board.](docs/bilder/titel.jpg)

*AI-generated illustration, not a photo of a tested board.*

Use **GitHub Copilot** with **KiCad** or **Altium Designer** to take a printed circuit board (PCB) from an idea to a tested prototype. Start a new design or pick up an existing one. Each version gets its own folder with a test plan, measurements, and reports. You can see what passed, what failed, and what still needs work.

This guide follows one example: **ten small boards that measure temperature**. You will see how a simple request like “use 3.3 V” becomes a test you can run on the finished board.

[Start with Copilot](#start-with-copilot) · [Follow the eight steps](#follow-the-eight-steps) · [Read a test result](#read-a-test-result) · [Try it without Copilot](#try-it-without-copilot)

## Start with Copilot

A **skill** is a set of instructions that Copilot can follow in your project folder. This repository has two:

| Skill | When to use it |
| --- | --- |
| [`pcb-design-workflow`](skills/pcb-design-workflow/SKILL.md) | Start or continue a board design. It covers all eight steps, including parts, manufacturing files, and tests on the real board. |
| [`pcb-bauteilauswahl`](skills/pcb-bauteilauswahl/SKILL.md) | Choose parts, check a parts list, or compare suppliers. The main workflow uses it in step 2. You can also use it on its own. |

### 1. Install both skills

In a terminal, run these commands with a recent [GitHub CLI](https://cli.github.com/) that supports `gh skill`:

```sh
gh skill install Saadbel37/pcb-design-workflow --all --agent github-copilot --scope user
gh skill list --agent github-copilot --scope user
```

The first command makes the skills available across your projects on this computer. The second lists them. **Check that you see both names from the table.**

### 2. Open your project folder and give Copilot a goal

The skill instructions and tool messages are in German. The prompts below ask Copilot to explain the work in English. Keep the command names, file names, and column headings exactly as shown.

**For a new KiCad board**, open an empty project folder and try this prompt:

> Use `pcb-design-workflow` and explain each step in simple English. I want to build ten temperature sensor boards in KiCad. Each board runs on 3.3 V and sends readings to a controller over I²C. Start with revision A. Ask me about missing requirements, then make a test plan. Guide me through all eight steps.

**For an existing Altium board**, open a working copy of the project and try:

> Use `pcb-design-workflow` and reply in simple English. Review revision B of my Altium Designer board with the standard set of parts fitted. Read the existing reports. Tell me what has passed, what is still open, and which check to do next. Leave the original files unchanged.

Use files from the **same revision and assembly variant**. A revision is a version of the design. A variant tells you which parts are fitted to that version.

- **KiCad:** Keep the project (`.kicad_pro`), schematic (`.kicad_sch`), board (`.kicad_pcb`), and libraries together.
- **Altium Designer:** If Copilot cannot open the project in Altium, provide a PDF schematic, a list of connections, a parts list, part positions, and check reports.

Without access to the design software, Copilot can review exports and list the checks you still need to run. Ask for the report before treating a check as complete.

## Follow the eight steps

![Eight steps: requirements, parts, schematic, simulation, layout, design review, manufacturing, and prototype testing.](docs/bilder/ablauf.svg)

Each step has a folder. Save the work there so you can trace a test result back to the design decision behind it.

### 1. Decide what the board must do

“Use 3.3 V” does not tell us when to pass or fail a test. Give the requirement a name and set limits. For our example:

> **PWR-01:** While the sensor takes a reading at room temperature, the voltage at its power pin must be between **3.20 V and 3.40 V**.

Also decide how accurate the temperature reading must be, how much space the board has, and how it gets power. Save the requirements, a drawing of the main parts and their connections, and the planned checks in `01_Konzept`.

### 2. Choose parts that fit the job

![A reel and three strips of electronic parts in different sizes.](docs/bilder/bauteile.jpg)

*AI-generated illustration of parts in carrier tape.*

Check the manufacturer's data sheet first. Can the sensor work across the full voltage and temperature range? Does its package fit the board? Record the exact manufacturer part number and the reason for your choice.

Ten boards with one sensor each plus two spares need **12 sensors**. If a supplier only sells packs of eight, you pay for **16 sensors**. Check that they can arrive on time, then compare the cost of the full order. If you cannot confirm the price or stock level, leave it open rather than entering zero.

In `02_Bauteile`, the parts skill saves the decision in `Auswahl.md`, supplier offers in `Angebote.csv`, and source links for each part. See the [selection guide](skills/pcb-bauteilauswahl/Auswahlhilfe.md) and a [sample record for a voltage regulator](skills/pcb-bauteilauswahl/Beispiel.json) (both in German).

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

Open the exported files in a separate viewer. Check the outline, holes, part positions, and orientation. Keep the checked package for this revision and variant in `07_Fertigung`. **You decide whether to send the files or place an order.**

### 8. Test the real board

Before applying power, agree on safe voltage, current, and temperature limits and when to stop. If the risks are unclear, stop at the test plan and get qualified help.

On the prototype, check `PWR-01` under the conditions from step 1. Compare the sensor reading with a reference thermometer. Save the board ID, test conditions, instrument details, raw readings, and report in `08_Hardwaretest`. If you have no prototype yet, leave the hardware checks open.

## Read a test result

A reading of **3.21 V** looks like a pass. But if the measurement uncertainty is **±0.02 V**, the range to check is **3.19 to 3.23 V**. Part of that range is below 3.20 V, so the reading does not prove a pass.

![Three example readings with their uncertainty ranges. The shaded area runs from 3.20 V to 3.40 V.](docs/bilder/messung.svg)

These are **example readings**, not measurements from a real prototype. Both limits count as allowed values.

| Reading | Range to check | Result | Why |
| --- | --- | --- | --- |
| 3.30 ± 0.01 V | 3.29 to 3.31 V | `OK` (pass) | The whole range is inside the limits. |
| 3.21 ± 0.02 V | 3.19 to 3.23 V | `OFFEN` (open) | The range crosses a limit. |
| 3.16 ± 0.01 V | 3.15 to 3.17 V | `FEHLER` (fail) | The whole range is outside the limits. |

## Try it without Copilot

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

Keep revision A and start a separate folder for revision B. If you replace the sensor, go back to step 2. Check the new part's pin numbers, footprint, and power needs. Repeat the checks affected by the change, including the test on the new board. Record why any earlier results still apply.

For more detail, see the [design, safety, and test guide](skills/pcb-design-workflow/Praxis.md) (in German).
