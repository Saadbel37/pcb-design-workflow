---
name: reality-check
description: Plan safe PCB bring-up, evaluate prototype measurements or isolate a discrepancy. Für Inbetriebnahme, Messunsicherheit und Hardware-Abnahme.
---

# Prototyp prüfen · 08

Lies vor allem anderen [Review und Wiedereinstieg](../board-meeting/review.md), [Sicherheitsgrenzen](../pcb-design-workflow/Praxis.md#sicherheitsgrenzen) und [Prototyp](../pcb-design-workflow/Praxis.md#prototyp). Identifiziere Prüfling, Revision, Variante, Firmware, Energiequelle, Strombegrenzung, gespeicherte Energie und Testziel. Bei ungeklärtem Risiko nur sichere Planung oder Dokumentenprüfung. Keine pauschalen Grenzwerte.

- **Testplan:** Leite zulässige Spannungs-, Strom- und Temperaturgrenzen sowie Abbruchbedingungen aus konkreten Belegen ab. Plane erst spannungslose Prüfung, dann Versorgung, einzelne Funktionsblöcke und zuletzt Integration. Benenne je Test Messpunkt, Bezug, Instrument, Bereich, Belastung, Bedingungen, erwartetes Intervall und Abbruchkriterium. **STOPP** vor Durchführung.
- **Auswertung:** Ordne echte Rohdaten dem Prüfling und der Test-ID zu. Prüfe Zeitfenster, Einheiten, Auflösung, Messaufbau und absolute Unsicherheit. Vergleiche unter gleichen Bedingungen gegen Spezifikation, Rechnung und Simulation nach [Nachweisregeln](../board-meeting/references/trust-but-verify.md). Bei Überstrom oder unerwarteter Erwärmung Versuch abbrechen, keine weiteren Belastungsversuche vorschlagen.
- **Abweichung:** Trenne mögliche Messfehler, Modellgrenzen und Hardwareursachen. Schlage einen sicheren, unterscheidenden Test mit nur einer geänderten Variable vor. Nach einer Korrektur ursprünglichen Fehler und Nachbarfunktionen erneut bewerten.

Liefere eine Vorlage in `08_Hardwaretest`, verlinke Rohdaten und kennzeichne nur reale Messungen als `Messung`. Ohne Prüfling oder Daten bleibt die Hardware offen. **STOPP** nach dem beauftragten Befund. Abschluss nur mit passenden Nachweisen für alle Muss-Kriterien.
