---
name: part-scout
description: Select a PCB component, verify an exact replacement or compare BOM sourcing and datasheets. Für Bauteile, Ersatztypen und Liefervergleich in KiCad oder Altium.
---

# Bauteilentscheidung · 02

Lies zuerst [Review und Wiedereinstieg](../board-meeting/review.md). Begrenze die Entscheidung auf eine Funktion, einen Ersatz oder den ausdrücklich beauftragten Stücklistenvergleich. Nutze Betriebsfälle, Stückliste der Variante, Platzgrenzen, Los und Liefertermin. Erhalte vorgegebene Typen als Vergleichsbasis.

1. Wende für diese Entscheidung die [Recherche- und Mappenregeln](../pcb-bauteilauswahl/SKILL.md) einschließlich `Auswahlhilfe.md` und `mappe.py` aus **jenem** Ordner an. Bei fehlendem Projekt verwende dessen Einzelmodus. Führe nur ein gemeinsames Review.
2. Stelle pro Kandidat vollständige MPN mit Suffix, Gehäuse, Herstellerbeleg mit Revision und Fundstelle, garantierten Arbeitsbereich, Reserve und verbleibende Risiken gegenüber. Prüfe bei Ersatz Pinfolge, Padbild, Höhe, Beschaltung, Software und [thermische Randbedingungen](../board-meeting/references/keep-it-cool.md). Kennzeichne nicht austauschbare Varianten.
3. Stelle Zuverlässigkeit und Lieferfähigkeit vor Preis. Trenne technische Eignung von datierten Händlerangeboten. Zeige fehlende Menge und tatsächliche Loskosten oder die konkrete Beleglücke.

Liefere Empfehlung, Alternative bzw. Ausschlussgrund und Pfad zu `Auswahl.md` unter `02_Bauteile` oder `Bauteile`. Bei ungeklärtem Muss bleibt die Auswahl offen. **STOPP** vor Übernahme in Bibliothek, Schaltplan, Stückliste oder Einkauf.
