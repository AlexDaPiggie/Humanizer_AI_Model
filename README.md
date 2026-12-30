# Humanizer

description sth sth

## Authors

## Setup

```
pip install -e ".[dev]"          # data work
pip install -e ".[dev,model]"    # model work
pytest
python -m humanizer.data.validate data/sample/pairs.jsonl
```

## Layout

```
configs/          Run settings, one folder per stage
data/
  raw/            Original files, never edited (not in git)
  interim/        Half-processed files (not in git)
  processed/      Released dataset versions (not in git)
  sample/         Tiny example dataset (in git)
docs/             Handoff rules
models/           Checkpoints (not in git)
notebooks/        Exploration only
src/humanizer/    All reusable code
tests/            Tests
experiments.csv   Log of every run
```
