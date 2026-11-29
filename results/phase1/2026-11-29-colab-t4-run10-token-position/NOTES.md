# Phase 1, run 10 (Colab T4, 2026-11-29): CSAM with pos_j = wte(x_j) + wpe(j) (D7)

## Settings

Run 10 has the same settings as runs 6b and 7: 1500 steps, seed 42, 77 training stories, λ_align = 0.1, λ_schema = 0.05, `--csam-init-std 0.1 --csam-lr-mult 10`. The only difference is `--csam-pos token_position`.

- The backbone-only losses and the training counts are identical to run 7, so the data and batches are the same.
- The DAL-only comparison is run 7 (`../2026-11-28-colab-t4-run6b-7-option-ab/phase1_v7_no_csam`).
- This is a post-submission reimplementation, not the dissertation's system.

## Results

1. **L_cultural now learns.**
   - Run 10: 1.396 at step 100 → 1.24–1.30 from step 800 onwards.
   - Run 6b (literal reading): 1.3995 → 1.3758.
   - Chance is 2·ln 2 ≈ 1.386. The lower bound with one active schema is about 1.0.
   - The 0.0 logged at step 1500 means that batch had no motif pairs. It is not a loss value.
2. **The key-varying bias is larger, but still small.** Averaged over 32 examples (8 with a gold schema):
   - Run 10: 0.002 at start, 0.004–0.006 at end.
   - Run 6b: about 0.001 at end.
3. **CSAM now has a small negative effect on LM loss for stories, and none elsewhere.** CSAM+DAL (run 10) minus DAL only (run 7), held-out loss (positive = worse):
   - Reserved test stories: +0.020 to +0.049 nats (egyptian +0.031, gulf +0.049, levantine +0.036, maghrebi +0.033, msa +0.020).
   - Held-out training-pool stories: +0.020 to +0.037.
   - IADD and Wikisource, where CSAM is inactive (no schema): −0.004 to +0.010.
   - Single seed. The difference is small, but consistent in sign across all story sets.
4. **Noise characters:** 3 remain, from a bug in the resampling check. It is fixed after this run.

## Interpretation

- **Under D7, CSAM can learn its own objective.** L_cultural falls well below chance, which the literal reading never achieved.
- **L_cultural, as trained on rule-based spans, does not help next-token prediction.** It costs about 0.03 nats on stories. The spans are the opening formula and the final quoted moral. Making attention stay inside them is not what the LM needs.
- **LM loss is not the dissertation's criterion for CSAM.** The dissertation evaluates CSAM by its effect on cultural metrics (CMPI, §4.8.1, Table 6.9), not by perplexity. A fair test compares the cultural content of generated stories, with many samples, between run 10 and run 7.

## Changes after this run

- **`--eval-samples N`:** generates N seeded stories per variety (seeds 101..100+N, identical across runs) and reports mean SAS and its components (`sas_eval`, `eval_samples.jsonl`). The showcase samples are now seeded too.
- **Noise-character check fixed:** it compares counts instead of a suffix, because completing a byte sequence can rewrite the last character of the previous text (U+FFFD → U+0609). A test with a replacement-character tokenizer covers this.
