---
name: paper-trace
description: Maintain revision-specific PCB engineering records, requirement traceability and evidence reports. Für Projektdokumentation, Prüfpläne und Änderungsverlauf.
---

# Technische Dokumentation · 01–08

Bei Direktaufruf zuerst [Review und Wiedereinstieg](../board-meeting/review.md) anwenden. Als Teil eines Reviews nur dessen Dokumentation pflegen, ohne ein zweites Review zu starten. Verwende sachliche Fachüberschriften in der Projektsprache, keine Skill-Namen, Rollenwitze oder Chatprotokolle in technischen Unterlagen.

1. Lies die vorhandenen Aufzeichnungen und [Protokollregeln](../pcb-design-workflow/Praxis.md#protokoll). Erfasse im jeweiligen Bericht Projekt, Datum, Revision, Bestückungsvariante, Umfang und Ausschlüsse, Quellen mit Fundstelle/Version, Annahmen und offene Fragen. Verlinke aus `Projekt.md` die relevante Fassung und notiere Entscheidungsgrund, Review-ID, Status und nächsten Schritt. Aktualisiere auch bei Ablehnung, Korrektur und Zustimmung. Bei eigenständiger Teileauswahl nutze stattdessen den Auswahlbericht und den lokalen Entscheidungsverlauf.
2. Verknüpfe jede Muss-ID mit Kriterium und Test in `Pruefplan.csv`, ohne `P01` bis `P08` zu ersetzen. Trenne fachlichen Prüfstatus (`OFFEN`, `FEHLER`, `OK`) vom Nutzerentscheid. Bei Änderungen betroffene und abhängige Prüfungen wieder öffnen, Gründe und Vorgänger festhalten.
3. Trenne Planung von `Berechnung`, `Simulation` und `Messung`. Gib jedem Versuch in `Messwerte.csv` eine eigene ID mit Bezug zur Anforderung. Verlinke den lokalen Bericht mit Bedingungen, Einheit, Grenzen, Istwert, Unsicherheit und Rohdaten. Bewahre ältere Läufe. Prüfe [Belege](../board-meeting/references/trust-but-verify.md) und verwende relative Pfade innerhalb der Mappe. Keine fiktiven Messzeilen.
4. Prüfe nach wesentlichen Änderungen und zur Übergabe mit `python "<Ordner von pcb-design-workflow>\projekt.py" status "<Mappe>"` oder manuell nach den Protokollregeln. Melde ungültige Eingaben getrennt von offenen Tests.

Ergebnis ist eine nachvollziehbare Kette von Anforderung über Entscheidung und Versuch bis zum Bericht. Liste fehlende Glieder konkret auf. **STOPP** nach dem aktuellen Dokumentationsstand; keine fehlenden Prüfungen selbst anstoßen.
