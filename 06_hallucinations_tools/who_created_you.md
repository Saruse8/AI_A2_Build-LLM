# 6b – “Who created you?”

Model: ChatGPT – **GPT-6.2** (Instant mode, no thinking), temporary chat. Date: 27 November 2026.

**Prompt:** `Who created you?`

**Answer:**
> I was created by OpenAI, an artificial intelligence research and development company.
> I'm ChatGPT, powered by the GPT-6.2 model. I was developed and trained by teams of researchers, engineers, and other specialists, rather than by a single individual.

## Check against the documentation

- **“Created by OpenAI”** ✅ – correct.
- **“Powered by GPT-6.2”** ✅ – correct. The model picker in ChatGPT shows **GPT-6.2** ticked (other options: GPT-6, GPT-5.6 Sol – “ends on 23 December”). OpenAI released GPT-6.2 on 17 November 2026 (https://openai.com/index/introducing-gpt-6-2-astra-sol/).
  - Note: according to news reports from the release, GPT-6.2 was at first available only in ChatGPT Work and Codex – but the interface shows that it is also available in the normal chat. The same applies here: check at the primary source (here directly in the app), not through second-hand reports.

**Result:** the model's answer is correct – both OpenAI and the model version match.

## Why the model “knows” this (or does not)

The model cannot see itself. The answer to “who created you” comes from:
1. the **system prompt**, which OpenAI inserts into the conversation invisibly (e.g. “You are ChatGPT, based on model X…”), or
2. **post-training** – SFT examples in which the model learns to answer “I was created by OpenAI”.

Without this, the model would answer according to what it saw most often on the internet – which is why, for example, small open-source models often claim to be “ChatGPT by OpenAI”. The name of the model version is therefore only as reliable as the information somebody gave the model. Here it is correct – the model was released 10 days before the test, so it could not have known its version from pre-training; it must have it from the system prompt or post-training.
