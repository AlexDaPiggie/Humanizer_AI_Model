# Project plan

Agreed 2026-12-30.

## Goal

Best quality for price: a free humanizer that competes with paid ones and keeps the facts.
Ends with a public demo, a model card and an honest eval report.

**v1:** English, one paragraph (about 50-300 words), blog / essay / email, four tones: warm, formal,
casual, persuasive.
**v2:** public-domain author styles (e.g. Twain, Austen), scenarios such as scholarship essays or
wedding speeches. No living authors' names or books.

## Who does what

| Stage | Owner |
|---|---|
| Dataset building | Alex |
| Supervised fine-tuning (SFT) | Friend |
| Preference tuning (DPO, then RL if money remains) | Alex |
| Evaluation | Alex |

## Data

- Start from real human paragraphs, mostly pre-2022. Several LLMs write the AI version. The model
  learns AI -> human.
- 1,000 pairs first to test the whole pipeline, then about 20,000.
- Remove personal details.

| Source | Type | Terms to confirm before use |
|---|---|---|
| Blog Authorship Corpus | blog | non-commercial research |
| PERSUADE, high-scoring only | essay | CC BY-NC-SA 4.0 stated for 1.0; check 2.0 |
| Enron | email | public release; treat names as private |

## Preference pairs

Generate about 8 rewrites per AI paragraph, drop any that change facts or meaning, pair the best
score with the worst. An LLM judge from a different model family than the one being tuned checks
quality. Each comparison is judged in both orders; disagreements are dropped. The eval report must
say that no large human check was done.

## Pass rule

Main number: share of rewrites that pass all four.

1. The detector calls it human, with the cutoff set to flag only 1% of real human text.
2. All names, numbers and quotes are kept.
3. Its meaning matches the original.
4. It reads at least as well as the original.

| Detector | Used for |
|---|---|
| Binoculars, Fast-DetectGPT | training signal |
| Open Pangram (EditLens), non-commercial license | unseen test |
| Pangram API, GPTZero API (paid) | final test only |

Compare with 2-3 paid humanizers on the same paragraphs. Never tune on an unseen-test detector.

## Model search and budget ($200 on Modal)

| Step | Budget |
|---|---|
| 1. Prompt 5-6 untrained models; this is the baseline to beat | $5 |
| 2. Small equal runs: 3 sizes in one family, then 3 families at one size | $40 |
| 3. Full SFT on the winner | $50 |
| 4. Preference tuning | $65 |
| 5. Reserve: paid detectors, failed runs | $40 |

Candidates: Qwen3.5, Gemma 4, Ministral 3. Check each model card's license first.

## Demo

Modal, off when idle, limited use per visitor, stops at the $30 monthly free credit.

## Papers to reproduce or compare

- Language Models Optimized to Fool Detectors: https://arxiv.org/abs/2505.14608
- StealthRL: https://arxiv.org/abs/2602.08934
- AuthorMist: https://arxiv.org/abs/2503.08716
- DEPO: https://arxiv.org/abs/2606.00392
- Humanized but Still True?: https://arxiv.org/abs/2611.00359
