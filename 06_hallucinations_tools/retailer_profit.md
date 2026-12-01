# 6c – Retailer's profit: thinking vs. non-thinking model

**Task (prompt):**
> A retailer buys 1,247 units at €38.75 each. It sells 83% of them, rounded down to whole units, at €64.90 each with a 12% discount. Customers return 7% of the sold units, rounded down, for full refunds; those units cannot be resold. Unsold units sell for €21.40 each. Shipping costs €2.85 per unit originally bought, and fixed costs are €6,730. What is the final profit? Round only the final amount to two decimals.

## Correct result (computed with code – `retailer_profit.py`)

| Item | Calculation | Amount |
|---|---|---|
| Sold | ⌊1,247 × 0.83⌋ = ⌊1,035.01⌋ | 1,035 units |
| Returned | ⌊1,035 × 0.07⌋ = ⌊72.45⌋ | 72 units |
| Unsold | 1,247 − 1,035 | 212 units |
| Price after discount | 64.90 × 0.88 | €57.112 |
| Revenue | 1,035 × 57.112 | €59,110.92 |
| Refunds | 72 × 57.112 | −€4,112.064 |
| Sale of unsold units | 212 × 21.40 | €4,536.80 |
| Purchase | 1,247 × 38.75 | −€48,321.25 |
| Shipping | 1,247 × 2.85 | −€3,553.95 |
| Fixed costs | | −€6,730.00 |
| **Profit** | | **€930.46** |

Assumption: “full refund” = refund of the price the customer actually paid (after the discount). Returned units are not included in the sale of unsold units (the task says they cannot be resold).

## Model results

Note on the ChatGPT interface: thinking is switched on with a slider next to the model picker – far left = “Instant” (no thinking), moving right = “Thinking effort” (thinking model, adjustable length of thinking).

| # | Model | Instruction | Answer | Correct? |
|---|---|---|---|---|
| 1 | GPT-6.2 Instant | Give only the final answer. | €909.72 | ❌ (€20.74 too low) |
| 2 | GPT-6.2 Instant | Show the calculation before answering. | €930.46 | ✅ |
| 3 | GPT-6.2, thinking effort: High | Give only the final answer. | €930.46 | ✅ |
| 4 | GPT-6.2, thinking effort: High | Show the calculation before answering. | €930.46 | ✅ |

### Chat 2 – the model's calculation (GPT-6.2 Instant, “Show the calculation”)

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

The calculation is correct; instead of “revenue − refunds” it directly uses the net units sold (963), which leads to the same result. All intermediate results match the code.

### Chat 4 – the model's calculation (GPT-6.2, thinking effort High, “Show the calculation”)

> - Units purchased: 1,247; sold: ⌊1,247 × 0.83⌋ = 1,035; returned: ⌊1,035 × 0.07⌋ = 72; sold and not returned: 963; unsold: 212
> - Discounted price: 64.90 × (1 − 0.12) = €57.112
> - Revenue after refunds: 963 × 57.112 = €54,998.856; unsold units: 212 × 21.40 = €4,536.80; total revenue €59,535.656
> - Costs: purchase €48,321.25 + shipping €3,553.95 + fixed €6,730.00 = €58,605.20
> - Profit = 59,535.656 − 58,605.20 = 930.456 → **Final profit = €930.46**

The calculation is practically identical to chat 2; all intermediate results match the code.

---

## Comparison and conclusion

| | Final answer only | With calculation |
|---|---|---|
| **GPT-6.2 Instant** (no thinking) | ❌ €909.72 | ✅ €930.46 |
| **GPT-6.2 with thinking** (High) | ✅ €930.46 | ✅ €930.46 |
| **Code (Python)** | ✅ €930.46 | |

- **The only mistake: the model without thinking that had to write the result straight away.** It had to “compute” a multi-step problem within the few tokens of a number – only a limited amount of computation is available per token, so it estimated the result. Yet the wrong answer (€909.72) looks just as convincing as the correct one.
- **“Show the calculation”** helps even the model without thinking: intermediate results are written into the text and the model builds on them → the calculation is split into small, manageable steps (chain of thought).
- **The thinking model** does the same automatically – it writes out the steps in hidden thinking tokens, so it was correct even in the “final answer only” mode. It learned this ability through reinforcement learning (arithmetic has a verifiable correct answer → easy to reward).
- **But even a correct calculation is not proof** – the model still “predicts text”. Reliable check = run code (`retailer_profit.py`), which computes with explicit arithmetic.
- **Business:** for invoices, budgets and profit calculations, do not ask for “just the number”; use a thinking model or have the steps written out, and check the result with code / a spreadsheet.
