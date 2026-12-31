# Humanizer

A free, open humanizer: it rewrites an AI-sounding English paragraph (blog, essay or email) so it
reads like human writing, in a tone you pick, while keeping every fact.

Portfolio and learning project, non-commercial. It edits the user's own draft and must not invent
personal details. Many schools and scholarships require applicants' own work; check their rules.

## Setup

```
pip install -e ".[dev]"
ruff check .
pytest
```

## Folder map

Folders marked * appear when their first real file does.

```
humanizer/                  All Python code
  dataset_building/         Collect, clean, pair, split and validate text
  supervised_finetuning/ *  Teach an open model to rewrite, from AI -> human pairs
  preference_tuning/ *      Improve that model, from better vs worse rewrites
  evaluation/ *             Detector, fact, meaning and quality scores
  text_rewriting/ *         Load a model and rewrite one paragraph
  web_demo/ *               Public demo on Modal
datasets/                   Local data; only the tiny sample is in git
model_checkpoints/ *        Local weights, not in git
experiment_configs/ *       One settings file per run
research_notes/             Project plan, paper summaries, findings
tests/                      Tests
experiments.csv             Log of every run
```

Goals, stages, budget and scoring: `research_notes/project_plan.md`.
