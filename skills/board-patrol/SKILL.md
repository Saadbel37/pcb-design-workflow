---
name: board-patrol
description: Review a PCB against its requirements, trace design changes or check readiness for fabrication. Für Design Review, Fehlermöglichkeiten und Nachprüfung.
---

# Entwurfsprüfung · 06

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md). Fixiere Revisions- und Variantenstand, Prüfumfang, ursprüngliche Spezifikation und Änderungen. Trenne geplante Prototyptests von den Nachweisen, die **vor** Fertigung erforderlich sind.

1. Erstelle für den beauftragten Umfang eine Matrix `ID | Soll | Quelle | Befund | Risiko | Nachprüfung`. Prüfe [Nachweisqualität](../board-meeting/references/trust-but-verify.md) statt übernommener Häkchen.
2. Verfolge kritische Funktionen unabhängig über Datenblatt, Symbol, Netz, Pad, BOM, Polung und Stecker bis zur Gegenstelle. Gleiche tatsächliche Variante, DNP, Pin 1, ERC/DRC-Ausnahmen und Schaltplan-Layout-Parität ab. Prüfe Leistungs- und Temperaturreserve, Rückwege, Passung, Fertigbarkeit und Prüfzugang, soweit betroffen.
3. Prüfe [Fehlerfälle](../board-meeting/references/murphys-law.md). Bei Bedarf prüfe die Erkennung einer vertauschten Zuordnung ausschließlich in einer Testkopie. Verknüpfe jeden Befund mit Fundort, Auswirkung, Abhilfe und reproduzierbarem Wiederholungstest.

Liefere den Bericht in `06_Review` mit abgedeckten und ungeprüften IDs. Ein fehlendes Pflichtdokument oder verletztes Muss blockiert die entsprechende Freigabe. **STOPP** beim Bericht. Änderung, erneute Prüfung und Freigabe sind eigene Entscheidungen.
