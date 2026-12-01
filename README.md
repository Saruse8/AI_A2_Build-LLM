# Build-A-LLM – From internet text to an AI assistant

Assignment 2, AI in Accounting. Each folder matches one section of the assignment (`requirements.html`).

| Folder | Section | Files |
|---|---|---|
| `01_training_data/` | 1. Training data | `fineweb_sample.json` (10 FineWeb documents), `fineweb_corpus.txt` |
| `02_text_representation/` | 2. Text representation | `fineweb_bits.txt`, `fineweb_bytes.txt`, `fineweb_tokens.txt` (GPT-4o / o200k_base) |
| `03_small_model/` | 3. Train a small model | scripts (`prepare_data.py`, `train.py`, `generate.py`, `sky_completions.py`, `corpus_completions.py`), `requirements.txt`, training run in `runs/` (log, loss plot, samples, checkpoint), `sky_completions.txt`, `corpus_completions.txt` |
| `04_base_vs_assistant/` | 4. Base model and assistant | `base_vs_instruct.md` (SmolLM2-135M vs. -Instruct), `sky_blue_prompting.md`, `knowledge_cutoff.md` |
| `05_sft/` | 5. Supervised fine-tuning | `conversations.json` (3 Q&A from OpenAssistant/oasst1), `oasst1_rows.json` (source rows) |
| `06_hallucinations_tools/` | 6. Hallucinations, thinking and tools | `article_test.md` + `montpelier_bean_feast_article.txt`, `who_created_you.md`, `retailer_profit.md` + `.py`, `tricky_questions.md` + `.py` |
| `07_local_model/` | 7. Run a model locally | `local_model.png` (LM Studio, google/gemma-4-e2b) |

## Models used
- Step 3: tiny causal transformer trained locally on CPU (637k parameters, ~60 s)
- Step 4: HuggingFaceTB/SmolLM2-135M (base) and SmolLM2-135M-Instruct (SLM Testing space, CPU)
- Step 6: ChatGPT – GPT-6.2 Instant (no thinking) and GPT-6.2 with thinking (effort: high)
- Step 7: google/gemma-4-e2b in LM Studio, running locally

## Running step 3
```bash
cd 03_small_model
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python train.py
```
