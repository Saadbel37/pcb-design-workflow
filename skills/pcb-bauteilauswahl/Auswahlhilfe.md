# Bauteile auswählen: Preis, Verfügbarkeit und Zuverlässigkeit

**Erst prüfen, ob das Teil im Betrieb zuverlässig funktionieren kann. Dann klären, ob die nötige Menge rechtzeitig kommt. Erst danach die Kosten vergleichen.** Ein günstiger Preis gleicht eine verletzte Anforderung nicht aus.

Stand: 18.12.2026. **Beleg** verweist auf die nummerierten Quellen. **Eigene Regel** ist eine Empfehlung für diesen Workflow, keine Norm.

## 1. Harte Grenzen
- **Beleg:** „Absolute Maximum Ratings“ sind reine Belastungsgrenzen: Darüber droht bleibender Schaden, lange Belastung kann die Zuverlässigkeit mindern. Funktion ist dort nicht zugesagt; maßgeblich sind die empfohlenen Betriebsbedingungen [1].
- **Eigene Regel:** Lege fest, welche Spannung, welchen Strom und welche Temperatur deine Schaltung im ungünstigsten Fall erreicht. Vergleiche diese Werte mit dem erlaubten Betriebsbereich. Notiere die verbleibende Reserve.

## 2. Bestellnummer
- **Beleg:** Eine Grundnummer (GPN) deckt mehrere bestellbare Teile ab [2]. Die Liste am Datenblattende zeigt je bestellbarer Nummer Status, Gehäuse, Verpackung, Temperaturbereich; der Aufdruck ist eine eigene Spalte [1]. DigiKey: TR = volle Rolle, CT = Schnittband, DKR = Digi-Reel [7].
- **Eigene Regel:** Notiere die vollständige Herstellerteilenummer (MPN), das Gehäuse und den Datenblattlink samt Revision und Abrufdatum. Halte Bestellnummer und Verpackung des Händlers getrennt fest. Vergleiche die Lötflächen auf der Platine mit der Gehäusezeichnung.

## 3. Preis und Menge
- **Beleg:** Bei DigiKey sind Standardverpackung und Mindestmenge verschiedene Angaben. Manche Teile werden nur in festen Packungen verkauft [8]. Für Sonderverpackungen können Gebühren anfallen [7].
- **Eigene Regel:** Bedarf = Anzahl Platinen × Stück pro Platine + Reserve. Beachte die Mindestmenge und runde auf das nächste erlaubte Bestellvielfache auf. Vergleiche den Warenwert dieser Menge mit dem der nächsten Preisstufe. Berücksichtige Versand, Gebühren und Steuern für den gesamten Warenkorb.

## 4. Lager oder Lieferzeit
- **Beleg:** Bei DigiKey bezieht sich die Standardlieferzeit des Herstellers auf den Nachschub. Bei Marktplatzangeboten versendet der jeweilige Anbieter selbst [9].
- **Eigene Regel:** Vergleiche den sofort verfügbaren Bestand mit der ganzen Bestellmenge. Notiere Fehlmenge, Liefertermin für den Rest und Abfragedatum. Ein unbekannter Bestand ist kein Bestand von null.

## 5. Autorisierter Bezug
- **Beleg:** TI und Infineon warnen vor Fälschungen außerhalb ihrer autorisierten Vertriebsnetze [4][5]. TI listet unter anderem Arrow, DigiKey und Mouser als autorisiert und bietet für Käufe außerhalb seines Netzes keine Herstellergarantie und keinen Support [4].
- **Eigene Regel:** Händler in der Händlerliste des Herstellers nachschlagen (Infineon: „Where to buy“ [5]).

## 6. Lebenszyklus
- **Beleg:** „NRND“ heißt bei TI: nicht für neue Entwicklungen empfohlen [2]. TI und Infineon informieren betroffene Kunden über wesentliche Änderungen per Änderungsmitteilung (PCN) [3][6]. „Discontinued by DigiKey“ bedeutet nicht zwingend, dass der Hersteller die Produktion einstellt [10].
- **Eigene Regel:** Speichere den Herstellerstatus mit Datum. Prüfe bei Abkündigungen die Fristen für letzte Bestellung und Lieferung. Bevorzuge für Neuentwicklungen aktive Teile und dokumentiere eine Alternative.

## 7. Zuverlässigkeit je Bauteil
- **Beleg – Chips:** Die Qualifikation muss zur konkreten Variante und zum Einsatz passen. Bei AEC-Q100 für Fahrzeuge qualifiziert der Hersteller den Chip, nicht der AEC [13]. TI stellt Qualitätsdaten und Schätzungen der Ausfallrate (FIT) bereit. Die Schätzungen gelten unter bestimmten Annahmen und ersetzen keine eigenen Tests [11][12].
- **Beleg – Kondensatoren:** Bei Keramikkondensatoren vom Typ X5R oder X7R kann die wirksame Kapazität unter Gleichspannung sinken [14]. Bei Elektrolytkondensatoren beeinflussen Umgebungstemperatur und die Erwärmung durch den überlagerten Wechselstrom die Lebensdauer [15].
- **Beleg – Widerstände:** Bei der betrachteten Vishay-Serie begrenzt die Temperatur der Widerstandsschicht die zulässige Leistung. Die Änderung des Widerstandswerts über die Zeit kann für die Anwendung entscheidend sein [16].
- **Eigene Regel:** Prüfe die Belastbarkeit bei der tatsächlichen Temperatur anhand der Herstellerkurven. Halte Messbedingungen und Lücken fest. Preis und Lagerbestand sind keine Nachweise für die Lebensdauer.

## 8. Fiktives Beispiel (erfundene Zahlen)
Bedarf: 40 Platinen × 12 Stück = 480; mit 5 % Reserve 504. Preisstufen (jeweils für alle Stücke): ab 1 = 1,00 €, ab 100 = 0,80 €, ab 500 = 0,60 €; Bestellschritt 1.
- 480 × 0,80 € = 384,00 €
- 504 × 0,60 € = 302,40 € → mehr Teile, geringere Kosten.

Der Warenwert sinkt um **81,60 €**. Sind aber nur 300 Stück auf Lager und kommen die restlichen 204 erst in zwölf Wochen, reicht dieses Angebot allein nicht für eine Fertigung in zwei Wochen.

## Quellen (am 18.12.2026 gelesen)
1. TI-Datenblatt (nur Textbeispiel, keine Empfehlung): <https://www.ti.com/lit/ds/symlink/lm358.pdf>
2. TI Produktlebenszyklus: <https://www.ti.com/en-us/quality-reliability/quality/product-life-cycle>
3. TI Änderungsmeldungen und Abkündigung: <https://www.ti.com/en-us/quality-reliability/quality/product-change-notification>
4. TI autorisierte Händler: <https://www.ti.com/en-us/support/faqs/purchasing-online/authorized-distributors>
5. Infineon Fälschungen: <https://www.infineon.com/quality/certifications-and-standards/anti-counterfeit>
6. Infineon PCN: <https://www.infineon.com/quality/quality-management/product-change-notification>
7. DigiKey-Forum, Endungen: <https://forum.digikey.com/t/what-do-the-digikey-suffixes-tr-ct-dkr-and-nd-mean/30>
8. DigiKey-Forum, Mindestmenge: <https://forum.digikey.com/t/order-quantity-moqs-standard-packaging/9645>
9. DigiKey-Forum, Lager und Lieferzeit: <https://forum.digikey.com/t/faq-the-product-page-says-there-are-number-in-stock-but-the-lead-time-is-number-weeks/73571>
10. DigiKey-Forum, Teilestatus: <https://forum.digikey.com/t/part-status-obsolescence-process-explained/10614>
11. TI Qualitätsdaten-Tool: <https://www.ti.com/quality-reliability-packaging-download/en/>
12. TI Zuverlässigkeitsrechner: <https://www.ti.com/en-us/quality-reliability/reliability/calculators>
13. AEC-Q100 Rev J1: <http://www.aecouncil.com/files/Documents/AEC%20Q100-Rev%20J1.pdf>
14. Murata FAQ, DC-Bias: <https://www.murata.com/en-us/support/faqs/capacitor/ceramiccapacitor/char/0005>
15. Nippon Chemi-Con, Elko-Lebensdauer: <https://www.chemi-con.co.jp/en/faq/detail.php?id=alLifetime>
16. Vishay-Widerstandsdatenblatt (nur Textbeispiel, keine Empfehlung): <https://www.vishay.com/docs/20008/dcrcw.pdf>

## Methode und Grenzen
- Hersteller-Seiten, das AEC-Dokument und DigiKey-Forumsbeiträge selbst gelesen; Texte sind eigene Zusammenfassungen. Keine Kunden- oder Projektdaten gesendet. Kein echter Warenkorb: Alle Zahlen im Beispiel sind erfunden.
- Recherche und Text entstanden mit KI-Unterstützung; Stichproben gegen die Quellen prüfen.
- **Lücken:** DigiKey-, Mouser- und TDK-Seiten sperrten den Abruf (HTTP 403), Analog Devices war nicht erreichbar; DigiKey-Aussagen stammen darum aus dem DigiKey-Forum (2017–2026, im Shop aktuell prüfen). Mouser-Regeln (Mindestmenge, Gebühren) sind nicht belegt. Von Infineon wurden nur die Seiten zu PCN und Fälschungen gelesen. Aussagen zu TI und Infineon nicht ungeprüft auf andere Hersteller übertragen.
