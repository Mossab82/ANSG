# Phase 1, runs 11 and 12 (Colab T4, 2026-11-29): CSAM ablation measured on generated stories

## Settings

| | Run 11 (CSAM + DAL) | Run 12 (DAL only) |
|---|---|---|
| Configuration | Run 10 settings (`--csam-pos token_position`, D7) | `--no-csam`, otherwise identical |
| Held-out losses | Identical to run 10 | Identical to run 7 |

- **Both runs:** `--eval-samples 8`, i.e. 40 stories per run (8 per variety), seeds 101–108. The prompts, values and sampling seeds are identical, so the samples are paired.
- `adapters.pt` of both runs is kept outside the repository (42 MB each).
- This is a post-submission reimplementation, not the dissertation's system.

## Results

**Mean SAS over 40 paired stories:**

| Measure | CSAM+DAL | DAL only | Paired difference |
|---|---|---|---|
| SAS (all five parts) | 0.420 | 0.401 | +0.020 |
| SAS without `opening` | 0.275 | 0.251 | **+0.025** (SE 0.024, t = 1.05; sign test 21 wins / 14 losses, p = 0.31) |
| proverb | 0.201 | 0.223 | −0.022 |
| closing | 0.026 | 0.020 | +0.006 |
| entities | 0.082 | 0.066 | +0.016 |
| dialect | 0.792 | 0.694 | +0.098 (SD of differences 0.55) |

- **`opening` is always 1.0**, because generation starts from the opening formula. The component carries no information here.
- **Per variety, CSAM+DAL is higher in four varieties** (gulf +0.061, egyptian +0.028, maghrebi +0.014, msa +0.014) and lower in levantine (−0.017). With 8 samples per variety these differences are noise.
- **LM loss on the reserved test stories, CSAM+DAL minus DAL only:** +0.020 to +0.049 nats, as in run 10.
- **Simple text indicators (40 stories each), CSAM+DAL vs DAL only:**
  - Quoted speech «…» per story: 1.00 vs 1.38.
  - Forum or web traces: 6 vs 4.
  - Religious formulae: 12 vs 15.
  - Noise characters: 0 in both, so the resampling fix works.

## Interpretation

- **No evidence yet that CSAM helps.** The SAS difference is small and not statistically distinguishable from zero (p ≈ 0.3). Detecting a difference of 0.025 with this spread would need about 250–300 paired stories.
- **The cost in LM loss is small but consistent.**
- **The main limitation is upstream of CSAM.** Neither system produces stories yet. The samples are fluent fragments in forum, religious or classical register. CSAM's intended effect, on the cultural structure of narratives, cannot show while the generator does not produce narratives.

## Next

1. **Shift the data mix towards narrative text.** Wikisource (Alf Layla and Kalila wa Dimna, about 195k words) plus the parallel stories, with less IADD tweet text. Then check whether the samples become story-like.
2. **Repeat the paired ablation with more samples** (`--eval-samples 16`, 80 pairs).
3. **More parallel stories,** which are the only data that carry value labels, i.e. CSAM's supervision.
