# Handoffs

What each stage gives the next. Changing this file, or `src/humanizer/data/schema.py`, needs both people's OK.

## 1. Data -> training

- File: `data/processed/<version>/pairs.jsonl`, e.g. `v1`. Never change a released version; make a new one.
- One JSON object per line. All fields are required, non-empty text:

| Field | Meaning |
|---|---|
| `id` | Unique pair ID |
| `group_id` | Source document ID; all its pairs stay in one split |
| `ai_text` | Model input |
| `human_text` | Model target |
| `source` | Where the text came from |
| `license` | Usage terms |
| `split` | `train`, `val` or `test` |

- Before handing over: `python -m humanizer.data.validate <file>` must print `OK`.

## 2. Training -> fine-tuning

Folder: `models/<run_name>/`, containing:

- Model weights and tokenizer
- A copy of the config used
- `README.md` with data version, git commit, val score and known problems

## 3. Fine-tuning -> release

Same folder layout, plus the name of the starting checkpoint.

## Rules for scores

- Both model stages use the same code in `src/humanizer/evaluation/`, so scores compare.
- Tune on `val`. Use `test` only for the final result.
- Log every run in `experiments.csv`.

## Sharing large files

Git does not store real data or weights. Shared storage: **not chosen yet**.
