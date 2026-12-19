# Thermische Reserve

Erfasse Verlustleistung je Betriebsfall, Umgebung am Bauteil, Gehäuse, Kupferfläche und -dicke, Lagen, thermische Vias, Montage, Luftstrom und benachbarte Wärmequellen. Verwende die Verlustleistung des Bauteils, nicht die an die Last abgegebene Leistung.

1. Vergleiche den tatsächlichen Aufbau mit der Testplatine und den Randbedingungen der Herstellerangabe. `RθJA` ist keine vom Aufbau unabhängige Gehäusekonstante. Bei passender stationärer Näherung gilt `T_j ≈ T_a + P_V × RθJA`. Nenne Modellgrenzen und Unsicherheit. Bei abweichender Platine nur als Szenario ausweisen.
2. Leite für `P_V > 0` die erforderliche Obergrenze `RθJA ≤ (T_j,Ziel − T_a,max) / P_V` ab. Das Ziel folgt aus zulässigem Betrieb, Derating und geforderter Reserve, nicht aus der Abschaltschwelle. Liegt es bereits unter der Umgebung, ist passive Kühlung auf Umgebung allein unzureichend.
3. Prüfe Pulse mit passender transienter thermischer Impedanz, Dauer, Wiederholrate und Ausgangstemperatur. Ersetze `RθJA` weder durch `RθJC` noch durch einen Charakterisierungsparameter. Oberflächentemperatur ist nicht automatisch Sperrschichttemperatur.

Liefere `Fall | Verlust | Aufbau/Quelle | Temperaturbereich | Ziel | Reserve | offene Validierung`. Ohne belastbaren Wärmeweg bleibe bei der erforderlichen Grenze und benenne den fehlenden Nachweis. Prüfe bei Sensoren auch den durch Eigenerwärmung verursachten Messfehler.
