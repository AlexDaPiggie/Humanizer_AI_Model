# Agent guide

Rules for every coding agent (Claude Code, Codex, Gemini). Edit this file, not `CLAUDE.md` or
`GEMINI.md`, which only point here. Folder map: `README.md`. Goals, scoring, budget:
`research_notes/project_plan.md`, which is local and not in git, so it may be missing. Never commit it.

## Commands

```
pip install -e ".[dev]"
ruff check .
pytest
pytest tests/test_validate_text_pairs.py::test_valid_rows_pass     # one test
python -m humanizer.dataset_building.validate_text_pairs FILE      # must print OK before data is shared
```

## How the stages connect

Dataset building -> supervised fine-tuning -> preference tuning -> text rewriting -> web demo.
Stages pass files, not imports: text pairs, then model checkpoints.

- `humanizer/dataset_building/text_pair_format.py` is the contract between the two teammates.
  Changing it needs both people's OK.
- `supervised_finetuning/` and `preference_tuning/` have different owners and never import each
  other. Both score with `evaluation/`, unchanged, so results compare.
- A writer or source document never appears in two splits. The validator enforces this.

## Naming

People and agents must find their way from names alone.

- Folders name a stage. Files name what they do or hold: `validate_text_pairs.py`, not `utils.py`,
  `helpers.py` or `main.py`.
- Spell words out: `validation_pass_rate`, not `val_pr`.
- Create a folder only with its first real file. No placeholders.

## Experiments

- Heavy work runs on Modal, never on a laptop.
- Every run gets a config in `experiment_configs/` and a row in `experiments.csv`. Never edit a
  config that already has a row; copy and rename it.
- Tune on `validation`. Use `test` and the paid detectors only for final results.
- Released dataset versions never change; make a new one.

## Gotchas

- Never add `__init__.py` to `datasets/`: it would hide the Hugging Face `datasets` library.
- Real data and weights go to the private Hugging Face repos, not git:
  - data: https://huggingface.co/datasets/Hugo-and-Piggie/humanizer-data
  - models: https://huggingface.co/Hugo-and-Piggie/humanizer-models
