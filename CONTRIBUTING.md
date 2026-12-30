# Working together

1. Branch from `main`: `data/<topic>`, `train/<topic>`, `finetune/<topic>` or `fix/<topic>`.
2. Keep each pull request to one change.
3. Before pushing: `ruff check .` and `pytest`.
4. The other person reviews, then merge.

- Work in your own stage's folder. Agree first on changes to shared parts: `docs/handoffs.md`, `data/schema.py`, `evaluation/`.
- `training/` and `finetuning/` do not import from each other. Code both need goes in a shared module.
- Never commit real data, model weights or secrets.
- Once on GitHub, fill in `.github/CODEOWNERS` so reviews are requested automatically.
