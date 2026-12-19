---
name: fab-ready
description: Prepare or verify PCB fabrication and assembly exports, Gerbers, drills, BOM and pick-and-place. Für Fertigungsdaten und Bestückungspakete.
---

# Fertigungsunterlagen · 07

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md) und [Fertigung](../pcb-design-workflow/Praxis.md#fertigung). Bestimme geprüften Entwurfsstand, Variante, Fertigervorgaben, Ausgabeformat und offenen Review-Status. Bei fehlenden Voraussetzungen nur eine Lückenliste oder einen klar gekennzeichneten Entwurf liefern.

Wähle genau einen Auftrag:

- **Paket vorbereiten:** Nutze einen neuen Unterordner in `07_Fertigung`. Erfasse Ausgabeauftrag, Werkzeugversion, Datum, Revision, Variante, Umfang, Dateinamen, Prüfsummen und Ausnahmen. Prüfe Vollständigkeit gegen die vereinbarte Dateiliste. Keine alten Exporte beimischen.
- **Leiterplattendaten prüfen:** Öffne die tatsächlichen Exporte in einem unabhängigen Betrachter. Vergleiche Lagenfolge, Maßstab, Umriss, Ausschnitte, Masken, Kupfer, metallisierte und nicht metallisierte Bohrungen mit dem Soll. Dokumentiere offene Viewer- oder Formatgrenzen.
- **Bestückungsdaten prüfen:** Gleiche jede bestückte Referenz genau einmal über BOM, Positionsdatei und Zeichnung ab. Trenne DNP und Handbestückung. Verifiziere Einheit, Ursprung, Unterseitenspiegelung, Rotation, Pin 1 und Polung anhand asymmetrischer Teile in der Vorschau.

Liefere Verzeichnis oder Prüfbericht mit Abweichungen und betroffenen Dateien. Geänderte Exporte erfordern erneute Prüfung. **STOPP** beim Ergebnis. Paket erstellen, technisch prüfen, freigeben, versenden, bestellen und bestücken sind getrennte Handlungen.
