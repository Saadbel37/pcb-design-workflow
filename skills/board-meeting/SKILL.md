---
name: board-meeting
description: Start or resume a PCB project in KiCad or Altium with explicit review after each result. Coordinate requirements, circuit design, verification and manufacturing. Auch für schrittweisen Leiterplattenentwurf auf Deutsch.
---

# Board Meeting

Antworte in der Sprache des Nutzers. Bearbeite **ein prüfbares Ergebnis**, auch bei „alles erledigen“. Beende danach den Zug. Die Phasen sind eine Landkarte, keine Auftragsliste.

1. Lies vor jeder Arbeit die [verbindlichen Regeln für circuit-breaker und design-diary](review.md). Prüfe zuerst die aktuelle Vorlage und die Entscheidung des Nutzers. Ein offenes Review hat Vorrang vor der Phasennummer.
2. Für ein neues Projekt beginne mit **01a**, für einen Einzelauftrag mit der genannten Frage. Bei Bestandsprojekten ohne Protokoll zeige zuerst den belegten Stand und die früheste relevante Lücke. Bewahre Originale. Für EDA-Arbeit, praktische Fragen und Prüfdateien gilt [Praxis](../pcb-design-workflow/Praxis.md).
3. Lies nur die unten verlinkten Anleitungen, die für die aktuelle Entscheidung nötig sind. Gib ihnen denselben Stand, Umfang und die betroffenen Anforderungs-IDs. Arbeite im selben Kontext; keine parallele Abarbeitung der Phasen. Ein eigenständig beurteilbares Zwischenergebnis ist ein eigener Halt.
4. Pflege bei **jedem** Ergebnis und jeder Entscheidung die [Projektdokumentation](../paper-trace/SKILL.md). Zeige eine gemeinsame Vorlage nach `review.md`, dann **STOPP**. Weder Dokumentation noch Übergabe starten den nächsten Auftrag.

## Auswahl für genau einen Halt

| Phase | Frage und Anleitung |
| --- | --- |
| 01a | [Zweck, Nutzer, Muss-Funktionen und Abgrenzung](../grill-the-spec/SKILL.md) |
| 01b | [Blackbox: Eingänge, Ausgänge und Energieversorgung](../grill-the-spec/SKILL.md) |
| 01c | [Lösungsalternativen und begründete Empfehlung](../block-builder/SKILL.md) |
| 01d | [Blockbild der akzeptierten Lösung mit Schnittstellen](../block-builder/SKILL.md) |
| 01e | [Prüfbare Spezifikation mit zugehörigem Prüfplan](../grill-the-spec/SKILL.md) |
| 02 | [Bauteil oder Ersatz belegen](../part-scout/SKILL.md) |
| 03 | [Einen Block dimensionieren](../ohms-lawyer/SKILL.md) oder [Schaltung, Pins und Netze prüfen](../net-detective/SKILL.md) |
| 04 | [Grenzfall vorhersagen](../ohms-lawyer/SKILL.md) oder [ein Modell gegen die Vorhersage testen](../spice-lab/SKILL.md) |
| 05 | [Platzierung, Routing oder mechanische Passung](../route-master/SKILL.md) |
| 06 | [Entwurf unabhängig gegen Anforderungen prüfen](../board-patrol/SKILL.md) |
| 07 | [Fertigungs- oder Bestückungsdaten vorbereiten bzw. prüfen](../fab-ready/SKILL.md) |
| 08 | [Prototyptest planen oder Messung auswerten](../reality-check/SKILL.md) |

In 01 sind **fünf getrennte Reviews** nötig. Teilfragen in kleinen Runden klären, selbst recherchierbare Fakten selbst prüfen. Bevorzuge die einfachste belegte Lösung. Prüfe Blöcke einzeln mit definierten Schnittstellen und Lasten, danach ihre Kopplung und erst dann das Gesamtsystem. Halte noch nicht durchführbare Tests offen.

Für die konkrete Frage nutze [Leistungsbilanz](references/watt-budget.md), [Temperatur](references/keep-it-cool.md), [Rückstrompfade](references/ground-control.md), [Fehlerfälle](references/murphys-law.md) oder [Nachweisprüfung](references/trust-but-verify.md). Das sind Arbeitshilfen, keine zusätzlichen Aufträge.
