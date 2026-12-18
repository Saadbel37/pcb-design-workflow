# PCB-Design von A bis Z

![KI-generiertes Titelmotiv: Ein Chip schwebt über seiner Platine. Von der Idee zum Prototyp mit KiCad und Altium.](docs/bilder/titel.jpg)

**Ein GitHub-Copilot-Workflow für KiCad und Altium Designer.** Beschreibe deine Idee oder öffne ein bestehendes Projekt. Copilot führt dich durch acht Phasen, hält Entscheidungen fest und zeigt, welche Nachweise vor dem nächsten Schritt noch fehlen.

## So läuft dein Projekt

![Acht Phasen: Anforderungen, Bauteile, Schaltplan, Simulation, Layout, Designprüfung, Fertigung und Inbetriebnahme. Änderungen führen zurück zum betroffenen Schritt.](docs/bilder/ablauf.svg)

Der [Hauptskill](skills/pcb-design-workflow/SKILL.md) begleitet das ganze Projekt. Die [Bauteilauswahl](skills/pcb-bauteilauswahl/SKILL.md) ist Schritt 2 und lässt sich auch einzeln nutzen. Jede Revision bekommt ihre eigene Mappe mit Prüfplan, Messwerten und den Ergebnissen der acht Phasen.

## So startest du

Installiere beide Skills mit einer aktuellen [GitHub CLI](https://cli.github.com/). Die lokalen Helfer brauchen Python ab 3.10, keine zusätzlichen Pakete.

```sh
gh skill install Saadbel37/pcb-design-workflow --all --agent github-copilot --scope user
```

Öffne deinen Projektordner in Copilot und starte zum Beispiel so:

> Nutze `pcb-design-workflow`. Ich möchte eine kleine Temperaturmessplatine mit KiCad entwickeln. Sie soll mit 3,3 V arbeiten und per I²C kommunizieren. Begleite mich von den Anforderungen bis zum getesteten Prototyp. Plane zunächst zehn Platinen.

Für ein bestehendes Altium-Projekt kannst du stattdessen Schaltplan, Stückliste, Bestückungsdaten und Prüfberichte derselben Variante bereitstellen.

## Vom Bauteil zur Bestückung

![KI-generiertes Fotomotiv: Bauteile in drei unterschiedlichen Trägergurten.](docs/bilder/bauteile.jpg)

Erst müssen die technischen Grenzen und die Zuverlässigkeit stimmen. Dann zählen Liefertermin und Kosten für die **tatsächlich benötigte Menge**. Pro Typ findest du Herstellerteilenummer, Datenblattlink und Begründung in der Bauteilmappe. Unbestätigte Preise und Lagerbestände bleiben offen.

[Auswahlkriterien und Quellen](skills/pcb-bauteilauswahl/Auswahlhilfe.md) · [Beispiel für einen Spannungsregler](skills/pcb-bauteilauswahl/Beispiel.json)

## Wann ist ein Test bestanden?

Beispiel mit **fiktiven Messwerten**: Eine Versorgung soll zwischen 3,20 und 3,40 V liegen. Erst wenn der Messwert **einschließlich seiner Unsicherheit** in den Bereich passt, gilt der Test als bestanden.

![Bei 3,30 ± 0,01 V ist der Test bestanden, bei 3,21 ± 0,02 V offen und bei 3,16 ± 0,01 V fehlerhaft.](docs/bilder/messung.svg)

Nach einer Änderung öffnet Copilot die betroffenen Prüfungen wieder. Eine Simulation ersetzt keine Messung am Prototyp. Ohne Zugriff auf das CAD-Programm arbeitet der Skill mit Exporten und benennt ausstehende Prüfungen. Über die Fertigung entscheidest du selbst.

<details>
<summary>Projektmappe ohne Copilot ausprobieren</summary>

Im heruntergeladenen Repository mit PowerShell ausführen:

```powershell
python .\skills\pcb-design-workflow\projekt.py neu .\PCB\A_Standard --eda KiCad
python .\skills\pcb-design-workflow\projekt.py status .\PCB\A_Standard
```

Für Altium verwende `--eda Altium`. Beim ersten Aufruf von `status` sind alle Prüfungen offen (Rückgabecode 1). Eine vorhandene Mappe wird nicht überschrieben. Der Helfer liest die Protokolle, steuert aber kein CAD-Programm und bestellt keine Bauteile.

[Details zu Prüfberichten, Messdaten und Sicherheit](skills/pcb-design-workflow/Praxis.md)

</details>

*Beide Fotomotive sind KI-generierte Illustrationen, keine Aufnahmen eines geprüften Prototyps.*
