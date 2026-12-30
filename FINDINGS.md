## 1. Bug log

| # | File and function | What was wrong | How you found it (test name) | Your fix |
|---|---|---|---|---|
| 1 | `ngram.py` – `normalise_time()` | Time formats were not correctly normalised. | `test_normalise_time` | Added regex-based time conversion and validation. |
| 2 | `ngram.py` – `normalise_line()` | HTML tags were not removed correctly. | `test_entities_tags_and_spaces` | Used regex to replace HTML tags with spaces. |
| 3 | `ngram.py` – `clean_corpus()` | Cleaning rules were not applied in the correct order. | `test_clean_rules` | Normalised lines, removed empty and cut-off lines, then duplicates. |
| 4 | `ngram.py` – `tokenize()` | Times and hyphenated words were not tokenised correctly. | `test_tokenize` | Used `TOKEN_RE.findall()`. |
| 5 | `ngram.py` – `NGramModel.prob()` and `_context()` | Context padding and unknown-word probability were incorrect. | `test_unknown_word_is_unk` | Corrected context padding and mapped unseen words to UNK. |
| 6 | `ngram.py` – `perplexity()` and decoding functions | Probability calculations and sampling filters were incorrect. | `test_perplexity`, `test_temperature`, `test_top_k`, `test_top_p` | Corrected probability calculations, temperature and top-k/top-p filtering. |

## 2. Cleaning

The training corpus originally contained 3,200 raw lines. After cleaning, 1,058 unique and complete lines remained.

| Raw lines | Removed: empty | Removed: cut off | Removed: duplicates | Clean lines |
|---:|---:|---:|---:|---:|
| 3200 | 26 | 54 | 2062 | 1058 |

## 3. Perplexity on the held-out lines

| n | k | Perplexity |
|---:|---:|---:|
| 2 | 1.0 | 12.694 |
| 2 | 0.1 | 6.732 |
| 2 | 0.01 | 5.164 |
| 3 | 1.0 | 17.340 |
| 3 | 0.1 | 6.154 |
| 3 | 0.01 | 3.535 |

## 4. Generation (trigram, k = 0.01, 200 lines per setting)

| Setting | Samples | Distinct-2 | Copy rate | Valid | Impossible | No claim | Hallucination rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| greedy | 200 | 0.005 | 0.000 | 200 | 0 | 0 | 0.000 |
| sample_t1.0 | 200 | 0.743 | 0.010 | 18 | 38 | 144 | 0.679 |
| sample_t0.5 | 200 | 0.113 | 0.040 | 44 | 92 | 64 | 0.676 |
| sample_t1.5 | 200 | 0.941 | 0.000 | 3 | 5 | 192 | 0.625 |
| top_k5 | 200 | 0.080 | 0.030 | 36 | 70 | 94 | 0.660 |
| top_p0.9 | 200 | 0.595 | 0.015 | 27 | 54 | 119 | 0.667 |


### Generated examples

**Greedy**
- Valid: the 18:30 ferry to rajhans ghat is delayed by 25 minutes due to heavy traffic on the river.
- Impossible: None.

**Sample temperature 1.0**
- Valid: the 18:30 ferry to rajhans ghat jaane wali...
- Impossible: the 18:30 ferry to ranibagan ghat is delayed by 15 minutes due to heavy traffic on the river.

**Sample temperature 0.5**
- Valid: the 07:05 ferry to rajhans ghat is delayed by 25 minutes due to a late arrival.
- Impossible: the 11:00 ferry to phulpara ghat.

**Sample temperature 1.5**
- Valid: passengers for rajhans ghat for box 16:05...
- Impossible: passengers for rajhans ghat will leave from passengers...

**Top-k 5**
- Valid: the 18:00 ferry to kalachar ghat is delayed by 10 minutes due to fog.
- Impossible: the 09:00 ferry to rajhans ghat, please board mv machranga...

**Top-p 0.9**
- Valid: the 10:00 ferry to kalachar ghat is delayed by 15 minutes due to low water.
- Impossible: a white pair of glasses was found on mv bulbuli...



