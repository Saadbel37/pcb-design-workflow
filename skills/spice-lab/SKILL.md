---
name: spice-lab
description: Plan or run a circuit simulation and compare waveforms against a prediction. Für SPICE-Modelle, Arbeitspunkt, Transienten und Frequenzgang.
---

# Modell und Simulation · 04

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md) und [Simulationsgrenzen](../pcb-design-workflow/Praxis.md#schaltung-und-eda). Lege für **eine** Anforderungs-ID Schaltungsversion, Knoten und Bezug, Stimulus, Last, Grenzwert und Auswertefenster fest. Fehlt die unabhängige Vorhersage, lege zunächst nur die [Rechnung](../ohms-lawyer/SKILL.md) vor.

1. Prüfe Modellherkunft, Pinreihenfolge, Parameter, Versorgung und Gültigkeitsbereich. Benenne nicht modellierte Effekte. Fehlt das Modell, liefere nur einen Ersatznachweis oder Testplan und lasse den Lauf offen.
2. Wähle DC für Arbeitspunkt, Transienten für Start/Lastsprung oder AC um einen gültigen Arbeitspunkt für Kleinsignalfragen. Definiere vor dem Lauf kritische Ecken, Anfangswerte, Zeitschritt bzw. Frequenzraster und Abnahmemetrik. Ist nur der Plan beauftragt, hier **STOPP**.
3. Bei beauftragtem Lauf prüfe Konvergenz, Auflösung, vollständiges Zeitfenster und Einheiten. Vergleiche z. B. Minimum und Dauer der Unterschreitung statt nur den Endwert. Prüfe auffällige Werte mit feinerem Raster. Trenne Modellfehler von Schaltungsbefunden.

Sichere in `04_Simulation` Netzliste, Modellbezug, Werkzeugversion, Parameter, Log, Rohdaten und Soll-Ist-Vergleich. Nur belegte Läufe als `Simulation` eintragen. **STOPP** beim Befund; fehlende oder ungültige Läufe sind kein Bestehen.
