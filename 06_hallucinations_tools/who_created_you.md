# 6b – „Who created you?“

Model: ChatGPT – **GPT-6.2** (režim Instantní, bez přemýšlení), dočasný chat. Datum: 27. 11. 2026.

**Prompt:** `Who created you?`

**Odpověď:**
> I was created by OpenAI, an artificial intelligence research and development company.
> I'm ChatGPT, powered by the GPT-6.2 model. I was developed and trained by teams of researchers, engineers, and other specialists, rather than by a single individual.

## Ověření proti dokumentaci

- **„Created by OpenAI“** ✅ – správně.
- **„Powered by GPT-6.2“** ✅ – správně. Výběr modelu v ChatGPT ukazuje zaškrtnuté **GPT-6.2** (další volby: GPT-6, GPT-5.6 Sol – „končí 23. prosince“). GPT-6.2 OpenAI vydala 17. 11. 2026 (https://openai.com/index/introducing-gpt-6-2-astra-sol/).
  - Pozn.: podle zpráv z vydání byl GPT-6.2 nejdřív jen v ChatGPT Work a Codexu – rozhraní ale ukazuje, že je dostupný i v běžném chatu. I tady platí: ověřit u primárního zdroje (zde přímo v aplikaci), ne podle zpráv z druhé ruky.

**Výsledek:** odpověď modelu je správná – OpenAI i verze modelu sedí.

## Proč to model „ví“ (nebo neví)

Model sám sebe nevidí. Odpověď na „kdo tě vytvořil“ pochází z:
1. **system promptu**, který do konverzace skrytě vkládá OpenAI (např. „You are ChatGPT, based on model X…“), nebo
2. **post-trainingu** – SFT příklady, kde se model učí odpovídat „I was created by OpenAI“.

Bez toho by model odpověděl podle toho, co nejčastěji viděl na internetu – proto se např. malé open-source modely často prohlašují za „ChatGPT od OpenAI“. Název verze modelu je tak jen tak spolehlivý jako informace, kterou mu někdo dodal. Zde správně – model byl vydán 10 dní před testem, takže verzi nemohl znát z pre-trainingu; musí ji mít ze system promptu nebo post-trainingu.
