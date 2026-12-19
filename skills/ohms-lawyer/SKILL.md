---
name: ohms-lawyer
description: Size a circuit block, calculate PCB power or thermal margins and check tolerance corners. Für Dimensionierung, Pegel und Worst-Case-Rechnungen.
---

# Dimensionierung und Grenzfälle · 03/04

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md). Grenze eine Frage durch Anforderungs-ID, Block, Topologie, Bezugsknoten, Betriebsfall und Grenzwert ein. Lies relevante Datenblattzeilen einschließlich Temperatur, Last, Toleranzen und Einheit. Typische Werte sind keine Garantien.

1. Zeichne das Ersatzbild mit Stromrichtungen. Leite die Gleichung symbolisch ab, setze Werte mit Einheiten ein. Prüfe über Knotenströme, Maschenspannungen und Leistungsbilanz oder einen unabhängigen Grenzfall.
2. Für Versorgung nutze [Leistungsbilanz](../board-meeting/references/watt-budget.md), für Wärmereserven [Temperatur](../board-meeting/references/keep-it-cool.md). Für digitale Pegel vergleiche `VOH_min − VIH_min` und `VIL_max − VOL_max` bei realer Last und Bezugspotentialdifferenz. Prüfe bei Pull-ups sowohl zulässigen Senkenstrom als auch Anstiegszeit an der Buskapazität.
3. Berechne Nennfall und physikalisch mögliche ungünstige Kombinationen. Zeige je Grenze Soll, Ist-Intervall, Reserve mit Vorzeichen und dominierende Unsicherheit. Fehlende Eingangsdaten als Variable oder offene Schranke ausweisen.

Speichere ein Rechenblatt in `03_Schaltplan` (Auslegung) oder `04_Simulation` (Vorhersage), Zahlen als `Berechnung`. **STOPP** bei dieser Rechnung oder der ersten entscheidenden Lücke. Kein Modelllauf, keine Messung und keine Bauteiländerung daraus ableiten.
