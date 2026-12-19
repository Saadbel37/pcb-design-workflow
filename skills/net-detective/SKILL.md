---
name: net-detective
description: Create or inspect PCB schematics, trace pin-to-net connections and interpret ERC in KiCad or Altium. Für Schaltplan, Pinbelegung und Netzliste.
---

# Schaltung und Verbindungen · 03

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md) und [Schaltung und EDA](../pcb-design-workflow/Praxis.md#schaltung-und-eda). Nutze Blockbild, Dimensionierung, genaue Bauteilvarianten, Symbolbibliothek sowie Stecker- und Gegenstückzeichnung derselben Revision.

Wähle nur den beauftragten Befund:

- **Schaltungsblock:** Ordne Versorgung, Referenz, Schutz, Abblockung, Reset, Boot-Pegel und Testpunkte zu. Prüfe unversorgte Zustände und Rückspeisung. Bearbeite nur eine freigegebene Kopie im passenden Editor; sonst liefere eine Verbindungstabelle und markiere die EDA-Umsetzung offen.
- **Signalweg:** Verfolge Funktion → Datenblattpin → Symbolnummer → hierarchisches Netz → Pad → Steckkontakt → Gegenstück. Unterscheide Stecker- und Kabelansicht. Prüfe Richtung, Pegel, [Rückweg](../board-meeting/references/ground-control.md), versteckte Versorgungspins, NC-Vorgaben und Pin-1-Markierung unabhängig vom Netznamen.
- **ERC:** Bewerte einen zur Revision gehörenden Lauf einschließlich Warnungen, Ausnahmen und unverbundener Pins. Ordne jeden Befund einer Referenz, Ursache und Nachprüfung zu. Ohne Lauf nur manuelle Prüfung ausweisen.

Lege den jeweiligen Stand in `03_Schaltplan` mit Blatt, Referenz, Pin und Quelle ab. Ungeklärte Pins, Versorgung oder Bibliothekszuordnung blockieren die Abnahme. **STOPP** vor einer separaten Korrektur oder Folgeprüfung.
