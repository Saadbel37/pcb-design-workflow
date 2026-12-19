---
name: block-builder
description: Compare PCB architectures or draw a circuit block diagram with power and signal interfaces. Für Lösungsvarianten, Blockbild und Integrationsgrenzen.
---

# Architektur festlegen · 01

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md). Nutze Funktionsumfang, Blackbox, Energiequellen und mechanische Grenzen. Fehlt ein entscheidender Grenzwert, zeige dessen Auswirkung statt die Auslegung zu raten.

- **01c Alternativen:** Vergleiche mindestens zwei realistische Prinzipien, soweit verfügbar, gegen dieselben Muss-Kriterien. Belege bewährte Referenzlösungen und kennzeichne abweichende Bedingungen. Vergleiche Aufwand, [Leistungsbedarf](../board-meeting/references/watt-budget.md), Platz, Beschaffung, Testbarkeit und [Fehlerverhalten](../board-meeting/references/murphys-law.md). Verwirf ungeeignete Varianten mit konkretem Grund. Empfehle die einfachste tragfähige Lösung; wenn nur eine belegt ist, nenne die Lücke. **STOPP** beim Vergleich, vor dem Blockbild.
- **01d Blockbild:** Nur für die akzeptierte Lösung. Zeichne in `01_Konzept` ein beschriftetes Diagramm mit Systemgrenze, Energiefluss, Rückleitungen, Datenrichtung, Takten und Schutzgrenzen. Lege je Block Ein-/Ausgangsbereiche, Last, Startzustand, Abhängigkeiten und getrennte Prüfmöglichkeit fest. Ordne jeden externen Anschluss und jede Muss-Funktion zu. Prüfe, ob Ausgänge die Eingänge der Folgestufe unter Last treiben können.

Liefere genau den angefragten Stand mit Quellen und ungeklärten Übergängen. **STOPP** vor Spezifikation, Bauteilwahl oder Integration. Ein Blockbild ist kein geprüfter Schaltplan.
