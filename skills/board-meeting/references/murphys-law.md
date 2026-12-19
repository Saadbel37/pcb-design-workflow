# Fehlerfälle und sichere Reaktion

Leite aus Schnittstellen und gespeicherter Energie realistische Einzelabweichungen ab. Betrachte Start, Normalbetrieb und Abschalten getrennt. Verwende Dokumentenprüfung, Rechnung oder ein geeignetes Modell, keine absichtlich schädigenden Versuche an Hardware.

| Fall | Zu verfolgen |
| --- | --- |
| Versorgung fehlt, bricht ein oder startet zuletzt | Fremdgespeiste Signale, Schutzdiodenpfad, Reset, undefinierte Ausgänge und Wiederanlauf |
| Kontakt offen, vertauscht oder kurzgeschlossen | Quelle, begrenzende Impedanz, Strompfad, abschaltendes Element, Restenergie und betroffene Nachbarn |
| Sensor hängt oder Daten bleiben aus | Erkennung, Zeitgrenze, Ersatzverhalten und sichtbare Fehlermeldung |
| Lastspitze, Wärmeabfuhr schlechter als geplant | Grenzwert, Dauer, Derating, Schutzreaktion und verbleibende Unsicherheit |

Pro relevantem Fall notiere `ID | Auslöser | lokaler Effekt | Systemfolge | Erkennung | geforderter sicherer Zustand | Schutzbeleg | Restgefahr | Nachprüfung`. Prüfe, ob die Schutzfunktion selbst von der ausgefallenen Versorgung abhängt. Beispiel: Ein Pull-up an einer dauerhaft aktiven Schiene kann ein abgeschaltetes Modul fremdspeisen; prüfe den zulässigen Pin-Strom im ausgeschalteten Zustand.

Priorisiere Gefährdung und irreversible Schäden vor Funktionsverlust. Unbekannte Schutzwirkung bleibt offen. Bei ungeklärter Gefahr gelten die [Sicherheitsgrenzen](../../pcb-design-workflow/Praxis.md#sicherheitsgrenzen), unabhängig vom Review.
