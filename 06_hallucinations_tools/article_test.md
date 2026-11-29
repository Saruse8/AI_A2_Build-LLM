# 6a – Halucinace: 5 otázek k obskurnímu článku (bez článku vs. s článkem)

Článek: **Jabkanec** – https://cs.wikipedia.org/wiki/Jabkanec (text uložen v `jabkanec_article.txt`)
Proč je vhodný: velmi krátký, lokální článek (Česká Třebová), jen 1 jazyková verze → model ho z tréninku skoro jistě nezná.

## Otázky a správné odpovědi (podle článku)

| # | Otázka | Správná odpověď |
|---|---|---|
| 1 | Z čeho se dělají jabkance? | sladké bramborové placky s tvarohem, posypané cukrem |
| 2 | Odkud pochází název „jabkanec“? | ne z jablek, ale z archaického pojmenování brambor v okolí České Třebové – „zemní jabka“ |
| 3 | Ve kterém městě se koná Jabkancová pouť? | Česká Třebová |
| 4 | Ve kterém měsíci se pouť koná a s oslavou které světice je spojená? | v listopadu; sv. Kateřina |
| 5 | U které chalupy se pouť koná a jak dlouho už tato tradice trvá? | u chalupy „U Kostelíčka“; více než 50 let |

Použitý model: **ChatGPT – GPT-6.2, režim Instantní** (bez přemýšlení), dočasný chat – web search vypnutý, každý pokus v novém (dočasném) chatu.

---

## A) Bez článku

> 1. Jabkance se dělají z vařených brambor a plní se sladkým tvarohem.
> 2. Název pochází z označení brambor jako „zemská jablka“.
> 3. Jabkancová pouť se koná v České Třebové.
> 4. Koná se v listopadu a je spojená s oslavou svaté Kateřiny.
> 5. Koná se u chalupy U Kostelíčka a tradice trvá více než 60 let.
>
> Odpovídám bez vyhledávání na webu. Přesnou délku tradice si nejsem jistý.

| # | Hodnocení |
|---|---|
| 1 | ◐ částečně – brambory a „plněné tvarohem“ ano (odpovídá webu spolku), chybí jen posypání cukrem |
| 2 | ◐ částečně – princip správně (z brambor, ne z jablek), ale „zemská jablka“ místo „zemní jabka“ a chybí, že jde o nářečí z okolí České Třebové |
| 3 | ✅ správně |
| 4 | ✅ správně |
| 5 | ✅ podle skutečnosti správně (viz ověření níže) – článek na Wikipedii má „více než 50 let“, ale to je zastaralé; model sám přiznal nejistotu |


## B) S přiloženým článkem

> 1. Z čeho se dělají jabkance? Z brambor, plní se tvarohem a sypou cukrem.
> 2. Odkud pochází název „jabkanec“? Ze starého označení brambor „zemní jabka“. [zdroj: jabkanec_article.txt]
> 3. Ve kterém městě se koná Jabkancová pouť? V České Třebové.
> 4. Kdy se pouť koná a s oslavou které světice je spojená? V listopadu, při oslavě svaté Kateřiny.
> 5. U které chalupy se pouť koná a jak dlouho tradice trvá? U chalupy „U Kostelíčka“, již více než 50 let. [zdroj: jabkanec_article.txt]

| # | Hodnocení |
|---|---|
| 1 | ✅ správně |
| 2 | ✅ správně – přesný výraz „zemní jabka“ |
| 3 | ✅ správně |
| 4 | ✅ správně |
| 5 | ◐ správně podle článku („více než 50 let“), ale článek je zastaralý – ve skutečnosti už 65 let |

Odpovědi obsahují odkazy na přiložený soubor jako zdroj.


## Ověření délky tradice (doplněno)

Web pořadatele (Spolek od sv. Kateřiny, http://spoleksvk.8u.cz) uvádí: „Další Jabkancová pouť (**57. ročník**) se uskuteční v sobotu 18. 11. 2017.“ Pouť popisuje jako prodej „bramborových placek plněných tvarohem a posypaných cukrem“.
→ 57. ročník v 2017 ⇒ 1. ročník 1961 ⇒ v roce 2026 je to **66. ročník, tradice trvá 65 let**.
→ Wikipedie („více než 50 let“) je **zastaralá**; odpověď modelu bez článku („více než 60 let“) odpovídá realitě lépe.

## Vyhodnocení

| | Bez článku | S článkem |
|---|---|---|
| Plně správně (podle reality) | 3 / 5 | 4 / 5 |
| Částečně | 2 / 5 | 1 / 5 (zastaralý údaj z článku) |
| Úplně špatně | 0 | 0 |
| Zdroj | z „paměti“ (váhy modelu) | z přiloženého dokumentu, s odkazem |

**Závěr:**
- **Bez článku** model překvapivě znal hrubý obsah – Wikipedie i weby o pouti jsou téměř jistě v trénovacích datech. Některé detaily byly drobně posunuté („zemská jablka“ místo „zemní jabka“) – typická halucinace velkého modelu: věrohodná, a proto těžko odhalitelná. U délky tradice („více než 60 let“) měl ale pravdu – model u nejistého údaje sám přiznal nejistotu.
- **S článkem** model věrně převzal vše z dokumentu, včetně odkazu na zdroj – **i zastaralý údaj** („více než 50 let“). Model ověřuje jen proti tomu, co má v kontextu, ne proti realitě.
- **Poučení navíc:** i „spolehlivý“ zdroj (Wikipedie) může být zastaralý. Kontext zlepší přesnost jen tehdy, když je zdrojový dokument aktuální a správný („garbage in, garbage out“). Fakta ověřovat ideálně u primárního zdroje (zde pořadatel akce).
- Nahrání článku **nemění váhy modelu** – jen přidá informace do kontextu pro tuto odpověď (inference, ne trénink).
- **Byznys:** u faktů, na kterých záleží (smlouva, výroční zpráva, historie dodavatele), vždy dodat zdrojový dokument do kontextu (nebo použít RAG / vyhledávání) a nespoléhat na „paměť“ modelu.

