# Component selection: price, availability and reliability

**First check whether the part can work reliably in service. Then verify that the required quantity can arrive on time. Only then compare costs.** A low price cannot offset a failed requirement.

As of 18 December 2026. **Evidence** refers to the numbered sources. A **workflow rule** is a recommendation, not a standard.

## 1. Hard limits

- **Evidence:** Absolute maximum ratings are stress limits. Exceeding them can cause permanent damage and prolonged exposure can reduce reliability. Operation there is not guaranteed. Use recommended operating conditions [1].
- **Workflow rule:** Determine worst-case voltage, current and temperature. Compare each with the permitted operating range and record the remaining margin.

## 2. Orderable part number

- **Evidence:** One generic part number (GPN) can cover several orderable parts [2]. The ordering table at the end of the datasheet lists status, package, packing and temperature range per number. Device marking has a separate column [1]. At DigiKey, TR means full reel, CT cut tape and DKR Digi-Reel [7].
- **Workflow rule:** Record full MPN, package, datasheet link, revision and access date. Keep the distributor's number and packing separate. Compare the board lands against the package drawing.

## 3. Price and quantity

- **Evidence:** At DigiKey, standard package quantity and minimum order quantity are different [8]. Some packaging options incur extra fees [7].
- **Workflow rule:** Demand = boards × units per board + spares. Apply the minimum and round up to the next allowed multiple. Compare the merchandise value of that quantity with the next price break. Account for shipping, fees and taxes across the entire order.

## 4. Stock and lead time

- **Evidence:** DigiKey's manufacturer standard lead time refers to replenishment. Marketplace suppliers ship their own orders [9].
- **Workflow rule:** Compare immediate stock with the entire order quantity. Record shortage, delivery date for the balance and lookup date. Unknown stock is not zero.

## 5. Authorized sourcing

- **Evidence:** TI and Infineon warn of counterfeits outside authorized channels [4][5]. TI lists distributors including Arrow, DigiKey and Mouser and does not offer warranty or support for purchases outside its network [4].
- **Workflow rule:** Check each distributor against the manufacturer's list, such as Infineon's “Where to buy” [5].

## 6. Lifecycle

- **Evidence:** At TI, NRND means not recommended for new designs [2]. TI and Infineon notify affected customers of significant changes via product change notifications (PCNs) [3][6]. “Discontinued by DigiKey” does not necessarily mean the manufacturer is stopping production [10].
- **Workflow rule:** Save manufacturer status with the date. For discontinued products, check last-order and last-delivery deadlines. Prefer active parts for new designs and document an alternative.

## 7. Reliability by component

- **Evidence — ICs:** Qualification must match the exact variant and application. For automotive AEC-Q100, the manufacturer qualifies the IC, not the AEC [13]. TI publishes quality data and estimated failure rates (FIT) [11][12]. These estimates depend on assumptions and do not replace testing.
- **Evidence — capacitors:** Effective capacitance of X5R and X7R ceramics can decrease under DC bias [14]. For electrolytics, ambient temperature and internal heating from ripple current affect lifetime [15].
- **Evidence — resistors:** For the Vishay series considered here, film temperature limits allowable power [16]. Resistance drift over time may be critical.
- **Workflow rule:** Check ratings at actual temperature against manufacturer curves. Record test conditions and gaps. Price and stock do not establish service life.

## 8. Illustrative example (fictional prices)

40 boards × 12 parts = 480 units; with 5% spares, 504 units. All-unit pricing: €1.00 from 1, €0.80 from 100, €0.60 from 500. Order multiple: 1.

- 480 × €0.80 = €384.00
- 504 × €0.60 = €302.40

Ordering more reduces merchandise value by **€81.60**. But if only 300 are in stock and the remaining 204 take twelve weeks, that supplier alone cannot meet a two-week production deadline.

## Sources (accessed 18 December 2026)

1. TI datasheet (example only, not a recommendation): <https://www.ti.com/lit/ds/symlink/lm358.pdf>
2. TI product lifecycle: <https://www.ti.com/en-us/quality-reliability/quality/product-life-cycle>
3. TI change notices and discontinuations: <https://www.ti.com/en-us/quality-reliability/quality/product-change-notification>
4. TI authorized distributors: <https://www.ti.com/en-us/support/faqs/purchasing-online/authorized-distributors>
5. Infineon counterfeit prevention: <https://www.infineon.com/quality/certifications-and-standards/anti-counterfeit>
6. Infineon change notices: <https://www.infineon.com/quality/quality-management/product-change-notification>
7. DigiKey ordering suffixes: <https://forum.digikey.com/t/what-do-the-digikey-suffixes-tr-ct-dkr-and-nd-mean/30>
8. DigiKey minimum quantities: <https://forum.digikey.com/t/order-quantity-moqs-standard-packaging/9645>
9. DigiKey lead times: <https://forum.digikey.com/t/faq-the-product-page-says-there-are-number-in-stock-but-the-lead-time-is-number-weeks/73571>
10. DigiKey product status: <https://forum.digikey.com/t/part-status-obsolescence-process-explained/10614>
11. TI quality data: <https://www.ti.com/quality-reliability-packaging-download/en/>
12. TI reliability estimators: <https://www.ti.com/en-us/quality-reliability/reliability/calculators>
13. AEC-Q100 Rev J1: <http://www.aecouncil.com/files/Documents/AEC%20Q100-Rev%20J1.pdf>
14. Murata DC bias: <https://www.murata.com/en-us/support/faqs/capacitor/ceramiccapacitor/char/0005>
15. Nippon Chemi-Con electrolytic capacitor lifetime: <https://www.chemi-con.co.jp/en/faq/detail.php?id=alLifetime>
16. Vishay resistor datasheet (example only, not a recommendation): <https://www.vishay.com/docs/20008/dcrcw.pdf>

## Method and limitations

- The original review used manufacturer pages, the AEC document and DigiKey forum posts. Summaries are original. No customer or project data was sent. No actual cart was used; the example figures are fictional.
- Research and writing were AI-assisted. Spot-check claims against the sources.
- **Gaps:** DigiKey, Mouser and TDK blocked retrieval (HTTP 403); Analog Devices was unreachable. DigiKey information therefore comes from forum posts (2017–2026); confirm current terms in the shop. Mouser minimums and fees were not verified. For Infineon only the PCN and counterfeit pages were reviewed. Do not generalize TI or Infineon practices to other manufacturers without verification.
