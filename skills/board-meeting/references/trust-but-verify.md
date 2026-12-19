# Nachweise beurteilen

Beginne mit einer konkreten Behauptung und einer Muss-ID. Erfasse `Soll | Betriebsfall | Art | Quelle und Fundstelle | Stand | Ergebnis | Unsicherheit | Urteil`. Prüfe, ob die Quelle genau diese Behauptung trägt.

- **Bauteil:** Hersteller, vollständige Bestellnummer, Gehäuse, Dokumentrevision, Seite/Tabelle und Testbedingungen abgleichen. Trenne garantierte Betriebswerte, typische Kurven und absolute Belastungsgrenzen. Händlerangebot mit Region und Datum belegt keine elektrische Eigenschaft.
- **Rechnung:** Ansatz, Einheiten, Toleranzen und unabhängige Plausibilitätskontrolle festhalten. Die konkrete Annahme benennen, die das Urteil ändern könnte.
- **Simulation oder EDA:** Eingabestand, Modellgrenzen, Version, Einstellungen, Log und Rohdaten bzw. vollständigen Bericht prüfen. Ein Screenshot, installierte Software oder ein geplanter Lauf belegt keine bestandene Prüfung.
- **Messung:** Prüfling, Firmware, Aufbau, Gerät, Messpunkt, Bezug, vollständiges Zeitfenster, Rohdaten und absolute Unsicherheit dokumentieren. Nur unter vergleichbaren Bedingungen mit der Vorhersage vergleichen.

Bei inklusiven Grenzwerten bewerte das ganze Intervall `Ist ± Unsicherheit`: vollständig innen `OK`, vollständig außerhalb `FEHLER`, sonst `OFFEN`. `3,21 ± 0,02 V` überlappt die Untergrenze `3,20 V` und bleibt offen. Fehlende Pflichtbelege oder ungeklärte Quellenkonflikte verhindern ein `OK`; nachgewiesene Fehler sichtbar halten.

Verlinke den lokalen Bericht nach den [Protokollregeln](../../pcb-design-workflow/Praxis.md#protokoll). Prüfe bei Änderungen die Übertragbarkeit bis zur betroffenen Anforderung. Ein fachliches Urteil ist keine Nutzerentscheidung.
