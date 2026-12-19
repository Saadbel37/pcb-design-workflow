# Leistungsbilanz

Erstelle pro Betriebsfall eine Tabelle `Quelle → Wandler → Schiene → Last | U-Bereich | I | Dauer/Tastgrad | P | Reserve | Beleg`. Trenne Schlaf, Normalbetrieb, Start und gleichzeitige Spitzen. Unbekannte Lasten offen statt mit null ansetzen.

1. Addiere nur Ströme derselben Schiene. Dokumentiere, welche Lasten zeitgleich aktiv sein können. Prüfe den maximalen Momentanstrom gegen Quelle, Schutz, Stecker, Leiterbahn und Wandler; nutze den zeitlichen Mittelwert für Energiebedarf, nicht für Spitzengrenzen.
2. Rechne von den Lasten zur Quelle. Bei Gleichstrom gilt `P = U × I`. Beim Schaltwandler `P_in = P_out / η` mit belegtem Wirkungsgrad am Betriebspunkt. Berücksichtige Eigenbedarf nur, soweit nicht bereits enthalten. Beim Linearregler `P_V = (U_in − U_out) × I_out + U_in × I_GND` für den einfachen Dreipol. Wandlerverluste nicht doppelt zählen.
3. Prüfe Spannung am Verbraucher nach Leitungsverlusten in Hin- und Rückweg (`ΔU = I × R`). Vergleiche minimale Eingangsspannung unter Last mit Ausgang plus erforderlicher Reglerreserve. Prüfe Verlustleistung separat bei hohem Eingang. Für einen Kondensator gilt `I = C × dU/dt`; ohne Hochlaufzeit ist der Einschaltstrom daraus nicht bestimmbar.
4. Plausibilisiere stationär: Eingangsleistung entspricht Lasten plus Verlusten. Bei Transienten die Änderung gespeicherter Energie mitbilanzieren. Gib den begrenzenden Pfad und kleinste Reserve je Fall an.

Beispiel ohne Eigenstrom: `5 V × 0,1 A = 0,50 W` Eingang, `3,3 V × 0,1 A = 0,33 W` Last, `0,17 W` Verlust. Das belegt keine [Temperaturreserve](keep-it-cool.md).
