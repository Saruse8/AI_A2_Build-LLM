# 6d – Tricky questions: without code vs. with executed code

Model: ChatGPT GPT-6.2, Instant mode (no thinking), temporary chat. Date: 27 November 2026.

## Correct results (checked with code – `tricky_questions.py`)

| # | Question | Correct |
|---|---|---|
| 1 | Which decimal is larger, 9.11 or 9.9? | **9.9** |
| 2 | How many r's are in "strawberry"? | **3** |
| 3 | Every third character of "Ubiquitous", starting with the first | **Uqts** (U-b-i-**q**-u-i-**t**-o-u-**s**) |

## A) Without code

**Prompt:**
```
Answer briefly, without using code:
1. Which decimal is larger, 9.11 or 9.9?
2. How many r's are in "strawberry"?
3. Extract every third character of "Ubiquitous", starting with the first.
```

**Answer:**
> 1. 9.9
> 2. 3
> 3. Uqts

Assessment: ✅ ✅ ✅ – all correct.

## B) With executed code

**Prompt:**
```
Use executed code (run Python) to answer:
1. Which decimal is larger, 9.11 or 9.9?
2. How many r's are in "strawberry"?
3. Extract every third character of "Ubiquitous", starting with the first.
```

**Code that ChatGPT executed:**
```python
from decimal import Decimal
print(max(Decimal("9.11"), Decimal("9.9")))
print("strawberry".count("r"))
print("Ubiquitous"[::3])
```

**Answer:**
> Verified results:
> 1. 9.9 — larger than 9.11 because 9.90 > 9.11.
> 2. 3 — the number of r's in "strawberry".
> 3. Uqts — characters at positions 1, 4, 7, and 10 in "Ubiquitous".

Assessment: ✅ ✅ ✅ – all correct. The model used `Decimal` (exact decimal numbers, no floating-point errors).

---

## Comparison and conclusion

| | Without code | With code |
|---|---|---|
| 9.11 vs 9.9 | ✅ 9.9 | ✅ 9.9 |
| r's in “strawberry” | ✅ 3 | ✅ 3 |
| Every 3rd character of “Ubiquitous” | ✅ Uqts | ✅ Uqts |

- Both approaches gave correct results. But these tricky questions are **well-known viral LLM mistakes** – developers have specifically trained their models on them, so a modern model manages them even “in its head”. A correct answer to a known question therefore does not prove that the model can count letters.
- **The core of the problem remains:** the model does not see letters but **tokens** (e.g. “strawberry” = 1–3 tokens, not 10 letters), and it may “read” 9.11 vs 9.9 as software versions or chapters (9.11 comes after 9.9). It may fail again on new, unknown cases.
- **With code** the result is computed by an explicit operation (`count`, `[::3]`, comparing numbers) → reliable even for words and numbers the model has never seen. The answer also contains the code, so the result can be checked.
- **Business:** leave counting, filtering, checking totals and working with exact characters (IBANs, invoice numbers, codes) to code / a tool, not to the model's “head”.

