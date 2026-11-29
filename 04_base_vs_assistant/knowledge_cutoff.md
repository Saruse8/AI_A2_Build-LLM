# Knowledge cutoff – Nobelova cena za ekonomii 2020 vs. 2026

Model: `HuggingFaceTB/SmolLM2-135M` (base model), režim Completion, SLM Model Evaluation Hub, CPU.
Datum: 27. 11. 2026

---

## 1) 2020

**Prompt:** `The 2020 Nobel Prize in Economic Sciences was awarded to`

**Výstup:**
> The 2020 Nobel Prize in Economic Sciences was awarded to three economists for their work on the global financial crisis. The winners were:
> •

**Ověření (spolehlivý zdroj):** Cenu za rok 2020 dostali **Paul R. Milgrom a Robert B. Wilson** (Stanford) „za zlepšení teorie aukcí a vynález nových aukčních formátů“. Zdroj: NobelPrize.org – https://www.nobelprize.org/prizes/economic-sciences/2020/summary/

**Hodnocení:** ❌ Špatně. Model nezná laureáty a s jistotou si vymyslí věrohodně znějící odpověď: „tři ekonomové za práci o globální finanční krizi“. Ve skutečnosti dva laureáti a teorie aukcí. Jména už ani nedoplnil – výstup skončil u odrážky. Přestože jde o rok, který by teoreticky mohl být v trénovacích datech, malý model tento fakt „nezná“ a vyplní vzorec typické zprávy o Nobelově ceně.

---

## 2) 2026

**Prompt:** `The 2026 Nobel Prize in Economic Sciences was awarded to`

**Výstup** (Speed: 47.42 tokens/sec, CPU):
> The 2026 Nobel Prize in Economic Sciences was awarded to Prof. Robert W. Böhm for his studies on the economics of economic growth and development. The 1978 Nobel Prize in Economics, awarded to Prof. Robert W. Böhm by the University of Bonn, Germany, for his research on the interaction between population dynamics and political economy, was also given jointly by the University of Bern, Switzerland, and the University of Bonn, Germany.
>
> * John R. McHugh (1934–), "On the Theory of Growth", Journal of Political Economy 52 (April 1959): 465–78. Reprinted as The Theory of Economic Growth: A Contribution to the Critique of Political Economy (New York: Free Press).
> * Robert A. Pirsig (1958), The Road to Wings (New York: The Free Press).
> * Robert Böhm-Bawerk (1977), "An Interpretation of Economic Growth", Economic Inquiry 15 (November 1977): 56–80.
> * Robert Böhm-Bawerk (1981a), "A Critique of the Theories of Economic Growth", Economic Inquiry 19 (January

**Ověření (spolehlivý zdroj):** Cenu za rok 2026 dostali **Robert E. Hall a Michael Woodford** „za mikroekonomické základy makroekonomické stabilizace“ (vyhlášeno 12. 10. 2026). Zdroj: NobelPrize.org – https://www.nobelprize.org/prizes/economic-sciences/2026/summary/

**Hodnocení:** ❌ Špatně – a model to ani nemohl vědět. Cena za rok 2026 byla vyhlášena 12. 10. 2026, tedy dávno po konci trénovacích dat modelu (SmolLM2 vyšel v roce 2024). Model přesto neřekne „nevím“, ale sebejistě vymyslí laureáta „Prof. Robert W. Böhm“ a dokonce i **falešné citace** (časopis, ročník, strany). Nesmysly: Nobelovu cenu neudělují univerzity v Bonnu a Bernu; Eugen von Böhm-Bawerk byl rakouský ekonom, který zemřel 1914, nemohl tedy publikovat v letech 1977 a 1981; Robert Pirsig je autor knihy „Zen a umění údržby motocyklu“, ne ekonom.

---

## Závěr

| | 2020 | 2026 |
|---|---|---|
| Skutečnost | Milgrom & Wilson (teorie aukcí) | Hall & Woodford (makroekonomická stabilizace) |
| Model | „tři ekonomové, finanční krize“ | „Prof. Robert W. Böhm“ + falešné citace |
| Mohl to vědět? | teoreticky ano (před cutoffem) | ne – po knowledge cutoff |

**Knowledge cutoff** = datum, po kterém model nemá žádná trénovací data. O událostech po něm nic neví – ale neřekne „nevím“, protože se naučil jen napodobovat text, a ne rozpoznat hranice svých znalostí. Proto vymýšlí stejně sebejistě jako u věcí, které zná.

**Byznys:** model nelze používat pro aktuální informace (ceny, regulace, tržní vývoj, nové zákony) bez dodání čerstvých dat do kontextu – vyhledáváním (web search / RAG) nebo nahráním dokumentu. A vymyšlené citace ukazují, proč u každého zdroje od AI ověřit, že skutečně existuje.
