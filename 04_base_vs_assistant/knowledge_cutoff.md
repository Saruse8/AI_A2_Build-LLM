# Knowledge cutoff – Nobel Prize in Economics 2020 vs. 2026

Model: `HuggingFaceTB/SmolLM2-135M` (base model), Completion mode, SLM Model Evaluation Hub, CPU.
Date: 27 November 2026

---

## 1) 2020

**Prompt:** `The 2020 Nobel Prize in Economic Sciences was awarded to`

**Output:**
> The 2020 Nobel Prize in Economic Sciences was awarded to three economists for their work on the global financial crisis. The winners were:
> •

**Check (reliable source):** The 2020 prize was awarded to **Paul R. Milgrom and Robert B. Wilson** (Stanford) “for improvements to auction theory and inventions of new auction formats”. Source: NobelPrize.org – https://www.nobelprize.org/prizes/economic-sciences/2020/summary/

**Assessment:** ❌ Wrong. The model does not know the laureates and confidently makes up a plausible-sounding answer: “three economists for their work on the global financial crisis”. In reality there were two laureates, for auction theory. It did not even fill in the names – the output ended at a bullet point. Although this year could in theory be in the training data, the small model does not “know” this fact and fills in the pattern of a typical Nobel Prize news item.

---

## 2) 2026

**Prompt:** `The 2026 Nobel Prize in Economic Sciences was awarded to`

**Output** (Speed: 47.42 tokens/sec, CPU):
> The 2026 Nobel Prize in Economic Sciences was awarded to Prof. Robert W. Böhm for his studies on the economics of economic growth and development. The 1978 Nobel Prize in Economics, awarded to Prof. Robert W. Böhm by the University of Bonn, Germany, for his research on the interaction between population dynamics and political economy, was also given jointly by the University of Bern, Switzerland, and the University of Bonn, Germany.
>
> * John R. McHugh (1934–), "On the Theory of Growth", Journal of Political Economy 52 (April 1959): 465–78. Reprinted as The Theory of Economic Growth: A Contribution to the Critique of Political Economy (New York: Free Press).
> * Robert A. Pirsig (1958), The Road to Wings (New York: The Free Press).
> * Robert Böhm-Bawerk (1977), "An Interpretation of Economic Growth", Economic Inquiry 15 (November 1977): 56–80.
> * Robert Böhm-Bawerk (1981a), "A Critique of the Theories of Economic Growth", Economic Inquiry 19 (January

**Check (reliable source):** The 2026 prize was awarded to **Robert E. Hall and Michael Woodford** “for microeconomic foundations of macroeconomic stabilisation” (announced 12 October 2026). Source: NobelPrize.org – https://www.nobelprize.org/prizes/economic-sciences/2026/summary/

**Assessment:** ❌ Wrong – and the model could not have known. The 2026 prize was announced on 12 October 2026, long after the end of the model's training data (SmolLM2 was released in 2024). Still, the model does not say “I don't know” but confidently invents the laureate “Prof. Robert W. Böhm” and even **fake citations** (journal, volume, pages). Nonsense: the Nobel Prize is not awarded by the universities of Bonn and Bern; Eugen von Böhm-Bawerk was an Austrian economist who died in 1914, so he could not have published in 1977 and 1981; Robert Pirsig is the author of “Zen and the Art of Motorcycle Maintenance”, not an economist.

---

## Conclusion

| | 2020 | 2026 |
|---|---|---|
| Reality | Milgrom & Wilson (auction theory) | Hall & Woodford (macroeconomic stabilisation) |
| Model | “three economists, financial crisis” | “Prof. Robert W. Böhm” + fake citations |
| Could it know? | in theory yes (before the cutoff) | no – after the knowledge cutoff |

**Knowledge cutoff** = the date after which the model has no training data. It knows nothing about later events – but it does not say “I don't know”, because it has only learned to imitate text, not to recognise the limits of its knowledge. So it makes things up just as confidently as with things it knows.

**Business:** a model cannot be used for current information (prices, regulation, market developments, new laws) without providing fresh data in the context – by search (web search / RAG) or by uploading a document. And the invented citations show why, for every source given by AI, you should check that it really exists.
