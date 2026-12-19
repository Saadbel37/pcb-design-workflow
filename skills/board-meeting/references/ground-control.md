# Hin- und Rückstrompfade

Markiere im Schaltplan und auf dem echten Lagenaufbau je kritischem Pfad `Quelle | Last | Hinweg | Rückweg | Referenzlage | Übergang | Engstelle`. Betrachte getrennt Gleichstrom, schnelle Flanken und wechselnde Schaltzustände. Ein gemeinsamer Netzname belegt noch keinen kurzen Rückweg.

1. Schließe den Stromkreis bis zur Quelle. Bei schnellen Lastwechseln identifiziere auch die lokale Schleife über Abblockkondensator und Masseanschluss. Bei Wandlern vergleiche die Strompfade beider Schaltzustände; konzentriere dich auf den wechselnden Anteil.
2. Prüfe bei Gleichstrom gemeinsame Widerstände und Bezugspotentialverschiebung (`I × R`). Bei schnellen Flanken prüfe Schleifenfläche und gemeinsame Induktivität (`L × dI/dt`), nicht nur die Taktfrequenz. Markiere Schlitze, Aussparungen, schmale Kupferstege und Unterbrechungen durch Via-Felder.
3. Folge bei jedem Lagenwechsel dem Rückstrom. Bei gleichem Bezugspotential prüfe nahe Rückstromvias. Bei verschiedenen Referenzen kläre den erlaubten Wechselstrompfad und die notwendige Entkopplung. Isolationsgrenzen erhalten; keine Massebrücke als pauschale Abhilfe.

Dokumentiere Netz, Lage, Koordinaten, betroffene Funktion und eine konkrete Korrekturmöglichkeit. Kontrolliere den Pfad nach Zonenfüllung erneut. Ohne Stack-up oder Kupferdaten nur eine Prüfhypothese melden.
