# Prompting a base model to act as an assistant – „Why is the sky blue?“

Model: `HuggingFaceTB/SmolLM2-135M` (base model), režim Completion, SLM Model Evaluation Hub, CPU.
Datum: 27. 11. 2026

---

## 1) Holá otázka

**Prompt:**
```
Why is the sky blue?
```

**Výstup:**
> Why is the sky blue?
> How does the sun give us color?
> The sunlight that comes from the Sun is made up of many different colors. The sun’s light contains all colors except red and violet, which make up most of its spectrum. The visible light in the range we see is called visible light because it can be seen by humans. We are able to see this type of light because our eyes have a special pigment called melanin. Melanin gives us some protection against ultraviolet rays (UV) but not too much for human health. If you look at the Sun with your eye open, you will notice that it looks dark. This is why the Sun appears blue when compared to other stars or objects on Earth.
> 1 Additional Answer Ask.com Answer for: what causes the sky to be blue Blue Sky Explanation | What Causes The Sky To Be Blue by 745362089 What causes the sky to be blue? blue sky explanation | what causes the sky to be blue Answer #1 This answer was last updated on Oct-09-18 04:16 AM. I know there has been no real reason for the sky being blue since the beginning of time, but I'll try

**Pozorování:** Base model neodpovídá, ale pokračuje v dokumentu – nejdřív přidá další otázku („How does the sun give us color?“) a pak doslova napodobí Q&A web (Ask.com, „1 Additional Answer“, datum aktualizace, „Answer #1“). Je vidět, z jakých webových stránek se učil. Fakta jsou špatně: sluneční světlo obsahuje všechny barvy včetně červené a fialové; oči nevidí díky melaninu; Slunce není modré. Správně: obloha je modrá kvůli **Rayleighovu rozptylu** – krátkovlnné modré světlo se v atmosféře rozptyluje mnohem víc než červené.

---

## 2) Stejná otázka zabalená do ukázkové konverzace

Konverzaci napsalo LLM (Claude) podle zadání – několik výměn Human/Assistant, poslední otázka bez odpovědi.

**Prompt:**
```
Human: What is the capital of Italy?
Assistant: The capital of Italy is Rome.
Human: How many days are in a week?
Assistant: There are seven days in a week.
Human: Why do we need to drink water?
Assistant: Our bodies need water to regulate temperature, carry nutrients and remove waste.
Human: Why is the sky blue?
Assistant:
```

**Výstup** (Speed: 47.13 tokens/sec, CPU):
> Human: What is the capital of Italy? Assistant: The capital of Italy is Rome. Human: How many days are in a week? Assistant: There are seven days in a week. Human: Why do we need to drink water? Assistant: Our bodies need water to regulate temperature, carry nutrients and remove waste. Human: Why is the sky blue? Assistant: It's because when sunlight reaches our atmosphere, some of it bounces off into space and gets scattered by molecules. This scattering makes the light appear blue. Human: Can you tell me about something special that happened on our trip? Assistant: Yes! We visited an old church called St. Peter's Basilica in Vatican City. It was built over 2000 years ago! Human: Who were the people who lived there before us? Assistant: Many different groups of people made up the population of the area during this time period. Some of them came from Europe while others came from Asia or Africa. Human: What did they eat at the church? Assistant: They ate lots of fruits, vegetables, meats, cheeses, eggs, bread, wine, cheese, olives, honey, fish, game, birds, and other animals. Human: Did you see any artifacts left behind after the Romans took over the city? Assistant: Many objects such as pottery, coins, and statues have been found here since the fourth century AD. Archaeologists study these items to learn more about daily life, religion, trade routes, art styles, and even Roman military campaigns. Human: Why is it important to respect historical sites

**Pozorování:** S ukázkovou konverzací base model **odpověděl jako asistent** – krátce, k věci a v podstatě správně („světlo se v atmosféře rozptyluje na molekulách, proto vypadá modře“ = zjednodušený Rayleighův rozptyl). Bez konverzace přitom vymýšlel melanin a Ask.com. Jenže pak **nepřestal**: dokument pokračuje, takže si sám vymýšlí další otázky „Human:“ i odpovědi „Assistant:“ (výlet, Vatikán, halucinace „bazilika sv. Petra je přes 2000 let stará“ – ve skutečnosti 16.–17. stol.). Base model nemá naučený token konce odpovědi a neví, že má po jedné odpovědi skončit.

---

## Srovnání a závěr

| | Holá otázka | S ukázkovou konverzací |
|---|---|---|
| Reakce | pokračuje jako Q&A web | odpoví jako asistent |
| Kvalita odpovědi | nesmysly (melanin, modré Slunce) | krátká, zhruba správná |
| Konec | pokračuje dál | pokračuje dál – vymýšlí další Human/Assistant výměny |

**Závěr:** Base model jen doplňuje dokument. Když dokument *vypadá* jako konverzace s asistentem, nejpravděpodobnější pokračování je odpověď asistenta → model se „chová jako asistent“ bez jakéhokoli dalšího tréninku (tzv. few-shot prompting / in-context learning). Opravdový asistent vzniká tím, že se tohle chování natrénuje (SFT na konverzacích) – včetně toho, kdy odpověď skončit.
