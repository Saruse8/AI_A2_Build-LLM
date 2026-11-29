# 6d – Chytáky: bez kódu vs. se spuštěným kódem

Model: ChatGPT GPT-6.2, režim Instantní (bez přemýšlení), dočasný chat. Datum: 27. 11. 2026.

## Správné výsledky (ověřeno kódem – `tricky_questions.py`)

| # | Otázka | Správně |
|---|---|---|
| 1 | Which decimal is larger, 9.11 or 9.9? | **9.9** |
| 2 | How many r's are in "strawberry"? | **3** |
| 3 | Every third character of "Ubiquitous", starting with the first | **Uqts** (U-b-i-**q**-u-i-**t**-o-u-**s**) |

## A) Bez kódu

**Prompt:**
```
Answer briefly, without using code:
1. Which decimal is larger, 9.11 or 9.9?
2. How many r's are in "strawberry"?
3. Extract every third character of "Ubiquitous", starting with the first.
```

**Odpověď:**
> 1. 9.9
> 2. 3
> 3. Uqts

Hodnocení: ✅ ✅ ✅ – vše správně.

## B) Se spuštěným kódem

**Prompt:**
```
Use executed code (run Python) to answer:
1. Which decimal is larger, 9.11 or 9.9?
2. How many r's are in "strawberry"?
3. Extract every third character of "Ubiquitous", starting with the first.
```

**Kód, který ChatGPT spustil:**
```python
from decimal import Decimal
print(max(Decimal("9.11"), Decimal("9.9")))
print("strawberry".count("r"))
print("Ubiquitous"[::3])
```

**Odpověď:**
> Verified results:
> 1. 9.9 — larger than 9.11 because 9.90 > 9.11.
> 2. 3 — the number of r's in "strawberry".
> 3. Uqts — characters at positions 1, 4, 7, and 10 in "Ubiquitous".

Hodnocení: ✅ ✅ ✅ – vše správně. Model použil `Decimal` (přesná desetinná čísla, bez chyb plovoucí čárky).

---

## Srovnání a závěr

| | Bez kódu | S kódem |
|---|---|---|
| 9.11 vs 9.9 | ✅ 9.9 | ✅ 9.9 |
| r ve „strawberry“ | ✅ 3 | ✅ 3 |
| Každé 3. písmeno „Ubiquitous“ | ✅ Uqts | ✅ Uqts |

- Oba přístupy daly správné výsledky. Tyto chytáky jsou ale **známé virální chyby LLM** – výrobci na nich modely cíleně dotrénovali, takže moderní model je zvládne i „z hlavy“. Správná odpověď na známou otázku tedy nedokazuje, že model umí počítat písmena.
- **Podstata problému trvá:** model nevidí písmena, ale **tokeny** (např. „strawberry“ = 1–3 tokeny, ne 10 písmen) a čísla 9.11 vs 9.9 může „číst“ jako verze softwaru nebo kapitoly (9.11 je po 9.9). U nových, neznámých případů může chybovat znovu.
- **S kódem** je výsledek spočítán explicitní operací (`count`, `[::3]`, porovnání čísel) → spolehlivý i pro slova a čísla, která model nikdy neviděl. Odpověď navíc obsahuje kód, takže výsledek lze zkontrolovat.
- **Byznys:** počítání, filtrování, kontrolu součtů a práci s přesnými znaky (IBAN, čísla faktur, kódy) nechat dělat kód / nástroj, ne „hlavu“ modelu.

