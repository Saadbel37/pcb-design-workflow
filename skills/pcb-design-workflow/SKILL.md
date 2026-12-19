---
name: pcb-design-workflow
description: Begleite ein PCB-Projekt von der Idee bis zum geprüften Prototyp und zur nächsten Revision. Bei Leiterplattenentwurf, Projektstart oder Fortsetzung mit KiCad oder Altium, Schaltplan, Simulation, Layout, Design Review, Fertigung, Inbetriebnahme und Messauswertung verwenden. Für reine Bauteilrecherche gibt es pcb-bauteilauswahl.
---

# PCB-Design von A bis Z

Lies bei vollständiger Installation zuerst [Review und Wiedereinstieg](../board-meeting/review.md) und verwende [board-meeting](../board-meeting/SKILL.md) für die Auswahl des aktuellen Schritts. Erkläre Entscheidungen in einfacher Sprache. Bei einem Teilauftrag bleibe im angefragten Umfang. Die Phasen unten sind eine Referenz, keine automatisch abzuarbeitende Liste.

**STOPP nach jedem prüfbaren Ergebnis, auch innerhalb einer Phase.** Auch bei Einzelinstallation: Notiere in `Projekt.md` Stand, Vorlagen-ID, Ergebnis, Beleg und Pfad, Unsicherheit, Entscheidung und genau einen vorgeschlagenen Schritt. Zeige die Vorlage und warte. Nur ausdrückliche Zustimmung zur aktuellen Vorlage erlaubt genau diesen Schritt. Sachantwort, Prüfstatus `OK`, Schweigen, Pause, Ablehnung oder alte Zustimmung erlauben kein Weiterarbeiten. Bei „OK, aber …“ nur korrigieren und neu vorlegen. Beim Wiedereinstieg offene Vorlage zuerst zeigen. Sicherheit und Pflichtnachweise bleiben verbindlich.

## Start und Wiedereinstieg

1. Suche im freigegebenen Projekt nach bestehender Revision, Bestückungsvariante, Vorgaben, EDA-Quellen und Prüfberichten. Trenne verschiedene Stände. Bei einer Erklärungsfrage nichts anlegen. Bei einem bestehenden Projekt ohne Review-Verlauf zuerst Stand und früheste relevante Lücke vorlegen.
2. Recherchiere verfügbare Fakten selbst. Kläre nur entscheidende Lücken der aktuellen Entscheidung in kleinen Fragerunden. Empfehle eine Lösung mit Grund. Kennzeichne Annahmen, setze keine Sicherheitswerte voraus. Bevor du konkrete Anschluss- oder Messanweisungen gibst, lies die Sicherheitsgrenzen in **Praxis.md**.
3. Lege pro Revision und Variante eine neue Mappe an, z. B. `PCB\A_Standard`. Führe `python "<Skill-Ordner>\projekt.py" neu "<neue Mappe>" --eda KiCad` aus. Erlaubt sind auch `Altium` und `Offen`. Nie in das Originalprojekt hinein neu initialisieren. Für eine vorhandene Mappe nutze `python "<Skill-Ordner>\projekt.py" status "<Mappe>"`. Ohne Python nutze dieselben Ordner und Prüfregeln aus `projekt.py` manuell und benenne diese Einschränkung.
4. Pflege `Projekt.md` (Anforderungen, Annahmen, Änderungsverlauf), `Pruefplan.csv` (Aufgaben und Nachweise) und `Messwerte.csv` selbst. Der Nutzer soll keine Vorlagen von Hand abschreiben müssen. Ein leerer Ordner ist kein Arbeitsergebnis.

## Acht Phasen

### 01 · Anforderungen und Konzept

Fünf getrennte Vorlagen in `01_Konzept`, jeweils mit **STOPP**: (a) Zweck und Funktionen, (b) Blackbox mit Ein-/Ausgängen und Versorgung, (c) Alternativen und begründete Empfehlung einer möglichst einfachen bewährten Lösung, (d) Blockbild mit Schnittstellen und Strompfaden, (e) prüfbare Spezifikation samt Prüfplan. Pro Muss-ID Sollwert, Einheit, Toleranz, Betriebsbedingungen und Abnahmetest festhalten. Berücksichtige Start und Spitzenlast, Gehäuse, Steckerpositionen, Fertigerregeln und Risiken. Erst einzelne Blöcke prüfen, danach integrieren.

### 02 · Bauteile und Datenblätter

Nutze [pcb-bauteilauswahl](../pcb-bauteilauswahl/SKILL.md) mit dem Ausgabeordner `02_Bauteile` der aktuellen Mappe. Fehlt das Modul, führe die Recherche mit den verfügbaren Mitteln aus: exakte Herstellerteilenummer, Gehäuse, Originaldatenblatt mit Revision, technische Reserven und Zuverlässigkeit, Lebenszyklus, autorisierte Lieferquellen, verfügbare Menge und Preisstaffeln zum Bedarf. Lege je Typ die Herstellerlinks, erlaubte PDFs und pro Los einen datierten Vergleich ab. Benenne Beleglücken und Alternativen. **STOPP vor 03.** Plane den erneuten Abgleich mit der realen Bestückung nach Schaltplan und Layout ein.

### 03 · Schaltung und Schaltplan

Lies **Praxis.md**, Abschnitt „Schaltung und EDA“. Dimensioniere die Schaltungsblöcke, inklusive Versorgung, Referenzen, Schutz, Abblockung, Pegeln und Startzuständen. Dokumentiere die Rechnung mit Einheiten. Leite aus dem Blockbild eine Pin- und Netzliste sowie Testpunkte ab. Erstelle oder überarbeite den Schaltplan im beauftragten Umfang, wenn ein geeignetes Werkzeug verfügbar ist. Arbeite sonst mit einer umsetzbaren Verbindungstabelle und benenne die noch nötige EDA-Arbeit. Ergebnis in `03_Schaltplan`: Schaltplanstand, Pinliste und bewerteter ERC-Bericht. Offene Pins, unversorgte Baugruppen und ungeklärte Bibliothekszuordnungen blockieren die Abnahme.

### 04 · Rechnung und Simulation

Halte die erwarteten Werte aus 01 und 03 vor der Simulation fest. Wähle je Fragestellung Arbeitspunkt, Einschalten, Lastsprung, Frequenzgang oder Toleranzanalyse. Prüfe die Modellgrenzen und untersuche relevante Kombinationen aus Versorgung, Temperatur und Last. Lege Modelle bzw. Bezugsquellen, Netzliste, Werkzeugversion, Parameter, Rohdaten und Soll-Ist-Vergleich in `04_Simulation` ab. Trage Zahlen mit der passenden Art in `Messwerte.csv` ein. Fehlt ein Modell, dokumentiere die Ersatzrechnung und den ausstehenden Test. Eine bloße Rechnung ist kein Simulationslauf.

### 05 · Platzierung, Routing und Einbau

Lies **Praxis.md**, Abschnitt „Layout und Passung“. Nutze die Grenzen aus 01, die Footprints aus 02 und die kritischen Strompfade aus 03. Lege Umriss, Lagenaufbau, Netzklassen, Platzierungsreihenfolge und Routing fest. Setze den Entwurf im verfügbaren Editor um oder liefere konkrete Platzierungs- und Routingvorgaben mit offenen Punkten. Ergebnis in `05_Layout`: Platinenstand, Lagen und Regeln, Positionsdaten, DRC-Bericht und mechanischer Befund. Ein Screenshot ersetzt keine Abstandsprüfung.

### 06 · Design Review

Vergleiche das Ergebnis mit der ursprünglichen Spezifikation, nicht nur mit dem Schaltplan. Verfolge kritische Signale von der Funktion über Pin, Netz, Pad und Steckerkontakt bis zum tatsächlichen Gegenstück. Prüfe die Zuordnung von Stückliste, Bestückung, Gehäuse, Polung und Pin 1. Prüfe ERC, DRC, Übereinstimmung von Schaltplan und Platine, Thermik, Fertigbarkeit und Testzugang. Bei Bedarf vertausche zwei Zuordnungen **nur in einer Testkopie** und prüfe, ob der Vergleich die Abweichung meldet. Ergebnis in `06_Review`: Befunde mit Referenz, Auswirkung, Abhilfe und Nachprüfung. Keine Fertigungsfreigabe bei ungeklärten Muss-Kriterien.

### 07 · Fertigung und Bestückung

Lies **Praxis.md**, Abschnitt „Fertigung“. Erzeuge für die geprüfte Revision und Variante ein getrenntes Paket in `07_Fertigung`. Kontrolliere die exportierten Dateien selbst, nicht nur die Einstellungen. Liefere ein Inhaltsverzeichnis mit Versionsstand und dokumentiere die Prüfung der Fertigungs- und Bestückungsdaten. Entwürfe deutlich kennzeichnen. Freigabe, Weitergabe, Bestellung und Bestückung sind getrennte Entscheidungen des Nutzers; keine davon allein aus der Existenz eines Pakets ableiten.

### 08 · Inbetriebnahme, Messung und Abschluss

Lies zuerst **Praxis.md**, Abschnitte „Sicherheitsgrenzen“ und „Prototyp“. Erstelle den Prüfablauf mit Abbruchkriterien. Ordne echte Messdaten dem konkreten Prüfling, der Revision und ggf. Firmware zu. Vergleiche Messung, Simulation und ursprüngliche Sollwerte unter gleichen Bedingungen. Ergebnis in `08_Hardwaretest`: Prüfprotokoll, Rohdaten, Abweichungen und wiederholbare Testfälle. Ohne Prototyp oder Messdaten nur den Testplan liefern, Hardwarestatus offenlassen. Schließe erst ab, wenn alle Muss-Anforderungen durch passende Nachweise gedeckt sind.

## Status und Änderungen

Nutze für die Dateien und die Auswertung die Regeln in **Praxis.md**, Abschnitt „Protokoll“. Führe `status` nach jeder wesentlichen Änderung und bei Übergabe aus. Der Helfer prüft die Dokumentation und vergleicht Messintervalle, er erteilt keine Freigabe.

Bei einer Änderung die alte Mappe erhalten. Notiere Ursache, alte und neue Revision, betroffene Anforderungs-IDs und Bauteile. Öffne betroffene Prüfungen samt Folgeschritten wieder. Bei einer reinen Grenzwertänderung vorhandene, passende Rohdaten neu auswerten. Bei geändertem Bauteil auch Gehäuse, Pinbelegung, Simulation, Layout und Bestückungsdaten prüfen. Bei geänderter Geometrie die Passung neu messen. Übernimm alte Nachweise nur mit dokumentierter Begründung ihrer Gültigkeit. Nach der Korrektur denselben Fehlerfall und betroffene Nachbarfunktionen erneut prüfen.

Berichte knapp: **Stand · erledigt mit Nachweis · offen oder fehlerhaft · nächster konkreter Schritt**. Nenne den Pfad zur Mappe. Ein Prüfplan, eine Berechnung, eine Simulation und eine Hardwaremessung sind vier verschiedene Arten von Evidenz.
