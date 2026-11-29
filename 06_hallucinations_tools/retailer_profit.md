# 6c – Výpočet zisku maloobchodníka: thinking vs. non-thinking model

**Zadání (prompt):**
> A retailer buys 1,247 units at €38.75 each. It sells 83% of them, rounded down to whole units, at €64.90 each with a 12% discount. Customers return 7% of the sold units, rounded down, for full refunds; those units cannot be resold. Unsold units sell for €21.40 each. Shipping costs €2.85 per unit originally bought, and fixed costs are €6,730. What is the final profit? Round only the final amount to two decimals.

## Správný výsledek (spočítáno kódem – `retailer_profit.py`)

| Položka | Výpočet | Částka |
|---|---|---|
| Prodáno | ⌊1 247 × 0,83⌋ = ⌊1 035,01⌋ | 1 035 ks |
| Vráceno | ⌊1 035 × 0,07⌋ = ⌊72,45⌋ | 72 ks |
| Neprodáno | 1 247 − 1 035 | 212 ks |
| Cena po slevě | 64,90 × 0,88 | €57,112 |
| Tržby | 1 035 × 57,112 | €59 110,92 |
| Refundace | 72 × 57,112 | −€4 112,064 |
| Výprodej neprodaných | 212 × 21,40 | €4 536,80 |
| Nákup | 1 247 × 38,75 | −€48 321,25 |
| Doprava | 1 247 × 2,85 | −€3 553,95 |
| Fixní náklady | | −€6 730,00 |
| **Zisk** | | **€930,46** |

Předpoklad: „full refund“ = vrácení ceny, kterou zákazník skutečně zaplatil (po slevě). Vrácené kusy se nezapočítávají do výprodeje (zadání říká, že je nelze znovu prodat).

## Výsledky modelů

Pozn. k rozhraní ChatGPT: thinking se zapíná posuvníkem u výběru modelu – úplně vlevo = „Instantní“ (bez přemýšlení), posunutím doprava = „Intenzita přemýšlení“ (thinking model, nastavitelná délka přemýšlení).

| # | Model | Instrukce | Odpověď | Správně? |
|---|---|---|---|---|
| 1 | GPT-6.2 Instantní | Give only the final answer. | €909.72 | ❌ (o €20,74 méně) |
| 2 | GPT-6.2 Instantní | Show the calculation before answering. | €930.46 | ✅ |
| 3 | GPT-6.2, intenzita přemýšlení: Vysoká | Give only the final answer. | €930.46 | ✅ |
| 4 | GPT-6.2, intenzita přemýšlení: Vysoká | Show the calculation before answering. | €930.46 | ✅ |

### Chat 2 – postup modelu (GPT-6.2 Instantní, „Show the calculation“)

> - Units purchased: 1,247
> - Units sold: ⌊1,247 × 0.83⌋ = 1,035
> - Units returned: ⌊1,035 × 0.07⌋ = 72
> - Net units sold: 1,035 − 72 = 963
> - Unsold units: 1,247 − 1,035 = 212
>
> Discounted selling price: 64.90 × (1 − 0.12) = €57.112. The returned units generate no revenue and cannot be resold.
>
> | Revenue source | Calculation | Amount |
> |---|---|---|
> | Net sales | 963 × €57.112 | €54,998.856 |
> | Unsold units | 212 × €21.40 | €4,536.80 |
> | Total revenue | | €59,535.656 |
>
> | Cost | Calculation | Amount |
> |---|---|---|
> | Purchase costs | 1,247 × €38.75 | €48,321.25 |
> | Shipping costs | 1,247 × €2.85 | €3,553.95 |
> | Fixed costs | | €6,730.00 |
> | Total costs | | €58,605.20 |
>
> Profit = 59,535.656 − 58,605.20 = 930.456 → **Final profit = €930.46**

Postup je správný; místo „tržby − refundace“ počítá rovnou s čistě prodanými kusy (963), což vede ke stejnému výsledku. Všechny mezivýsledky sedí s kódem.

### Chat 4 – postup modelu (GPT-6.2, intenzita přemýšlení Vysoká, „Show the calculation“)

> - Units purchased: 1,247; sold: ⌊1,247 × 0.83⌋ = 1,035; returned: ⌊1,035 × 0.07⌋ = 72; sold and not returned: 963; unsold: 212
> - Discounted price: 64.90 × (1 − 0.12) = €57.112
> - Revenue after refunds: 963 × 57.112 = €54,998.856; unsold units: 212 × 21.40 = €4,536.80; total revenue €59,535.656
> - Costs: purchase €48,321.25 + shipping €3,553.95 + fixed €6,730.00 = €58,605.20
> - Profit = 59,535.656 − 58,605.20 = 930.456 → **Final profit = €930.46**

Postup prakticky shodný s chatem 2; všechny mezivýsledky sedí s kódem.

---

## Srovnání a závěr

| | Jen výsledek | S výpočtem |
|---|---|---|
| **GPT-6.2 Instantní** (bez přemýšlení) | ❌ €909.72 | ✅ €930.46 |
| **GPT-6.2 s přemýšlením** (Vysoká) | ✅ €930.46 | ✅ €930.46 |
| **Kód (Python)** | ✅ €930.46 | |

- **Jediná chyba: model bez přemýšlení, který měl napsat rovnou výsledek.** Musel „spočítat“ vícekrokový příklad během pár tokenů čísla – na jeden token připadá jen omezené množství výpočtu, takže výsledek odhadl. Chybná odpověď (€909.72) přitom vypadá stejně přesvědčivě jako správná.
- **„Show the calculation“** pomůže i modelu bez přemýšlení: mezivýsledky se zapíšou do textu a model na ně dál navazuje → výpočet se rozloží do malých zvládnutelných kroků (chain of thought).
- **Thinking model** dělá totéž automaticky – rozepisuje si postup ve skrytých tokenech přemýšlení, proto byl správně i v režimu „jen výsledek“. Tuto schopnost se naučil reinforcement learningem (aritmetika má ověřitelnou správnou odpověď → snadno se odměňuje).
- **Ani správný postup ale není důkaz** – model stále „předpovídá text“. Spolehlivé ověření = spustit kód (`retailer_profit.py`), který počítá explicitní aritmetikou.
- **Byznys:** u faktur, rozpočtů a výpočtů zisku nežádat „jen číslo“; použít thinking model nebo nechat rozepsat postup, a výsledek ověřit kódem / tabulkou.
