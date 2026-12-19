---
name: route-master
description: Plan or inspect PCB placement, routing, stack-up, DRC or enclosure fit in KiCad or Altium. Für Leiterbahnführung, Lagenaufbau und mechanische Passung.
---

# Layout und Einbau · 05

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md) und [Layout und Passung](../pcb-design-workflow/Praxis.md#layout-und-passung). Gleiche Schaltplan, Platine, Footprints, bestückte Variante, Gehäuse und Fertigerregeln ab. Arbeite nur in einer freigegebenen Kopie. Ohne Editor liefere konkrete Vorgaben statt eines angeblich geänderten Boards.

Bearbeite **einen** Ausschnitt:

- **Platzierung:** Fixiere Umriss, Schrauben, Sperrflächen, Steckrichtung und Höhen. Ordne kritische Stromschleifen und Entkopplung zuerst an. Trenne Wärmequellen von Sensoren und prüfe [Kupfer und Wärmeabfuhr](../board-meeting/references/keep-it-cool.md).
- **Routing:** Leite Netzklassen aus realem Lagenaufbau, Strom, Spannungsfall, Abständen und Schnittstellenvorgaben ab. Verfolge [Hin- und Rückstrom](../board-meeting/references/ground-control.md) einschließlich Vias. Prüfe Engstellen, Referenzwechsel und Testzugang. Keine geratenen Impedanzbreiten.
- **DRC oder Passung:** Nutze die [passende EDA-Prüfung](../pcb-design-workflow/Praxis.md#schaltung-und-eda) mit gefüllten Zonen, Parität und tatsächlichen Regeln oder vergleiche bestückte Geometrie samt Toleranzen mit der Hülle. Liste Ausnahmen, fehlende Körper und kleinste belegte Abstände.

Speichere den Stand in `05_Layout` mit Netz/Referenz, Lage, Koordinaten, Regelquelle und Befund. Fehlende Fertigerdaten, Modelle oder Berichte offenlassen. **STOPP** nach der gewählten Vorlage, vor Umsetzung weiterer Änderungen.
