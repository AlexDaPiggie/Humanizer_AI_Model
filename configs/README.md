# Configs

One file per run setup, in the folder of its stage: `data/`, `training/` or `finetuning/`.

- Put settings here, not in code.
- Do not edit a config that already has a row in `experiments.csv`. Copy it and rename, e.g. `baseline_v2.yaml`.
- No secrets. Those go in `.env`, which git ignores.
