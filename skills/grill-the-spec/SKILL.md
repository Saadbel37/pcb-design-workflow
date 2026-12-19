---
name: grill-the-spec
description: Interview for PCB requirements, define black-box I/O and turn acceptance limits into a test plan. Für Pflichtenheft, Schnittstellen und Abnahmekriterien.
---

# Anforderungen klären · 01

Wende zuerst [Review und Wiedereinstieg](../board-meeting/review.md) an. Lies Auftrag, vorhandene Anforderungen, Gehäusedaten und zugängliche Schnittstellenspezifikationen. Trenne vorgegebene Werte, belegte Fakten und Vorschläge. Frage nur nach entscheidenden Lücken der **aktuellen** Runde; erkläre die Auswirkung und empfehle eine Option mit Grund. Keine Sicherheitsannahmen.

Bearbeite **eine** der folgenden Vorlagen in `01_Konzept`:

- **01a Zweck und Funktionen:** Beschreibe Nutzer, Einsatzfall, beobachtbares Ziel und Ausschlüsse in wenigen Sätzen. Trenne Muss-Funktionen von Wünschen. Zeige bei konkurrierenden Zielen, welche Funktion sich durch Priorisierung ändert. Halt vor der Schnittstellenauslegung.
- **01b Blackbox:** Aus dem akzeptierten Zweck je Anschluss Richtung, Gegenstelle, Signalbereich, Protokoll, Zeitverhalten und Zustand bei Ausfall ableiten. Für jede Energiequelle Bereich, Stromgrenze, Start, Lastspitzen und mögliche Rückspeisung erfassen. Einbauraum und Umgebung begrenzen. Liefere eine Grenztabelle ohne interne Topologie. Als Nächstes nur den [Alternativenvergleich](../block-builder/SKILL.md) vorschlagen.
- **01e Spezifikation und Prüfplan:** Nach akzeptiertem Blockbild jedem Muss eine stabile ID geben. Verknüpfe Betriebsfall, Messpunkt, Größe, Einheit, zulässiges Intervall, Unsicherheit, Methode, Abbruch- und Bestehenskriterium. Plane Blocktests vor Integration. Beispiel: `PWR-01` am Sensorpin während der Erfassung, gesamtes Messintervall innerhalb der **vereinbarten** Grenzen. Trage offene Tests in `Pruefplan.csv` ein.

Bei widersprüchlichen Grenzen oder einem nicht prüfbaren Muss genau diese Lücke vorlegen. **STOPP** nach der aktuellen Vorlage, auch wenn bereits alle Antworten vorliegen.
