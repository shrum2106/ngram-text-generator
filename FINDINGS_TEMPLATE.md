# Findings: tiny announcement generator

Copy this file to `FINDINGS.md` and fill in every section. Use the numbers from your own `results/` folder.

## 1. Bug log

One row per bug you fixed in `tinygen/` (the kit has six bugs that give wrong answers, plus TODOs).

| # | File and function | What was wrong | How you found it (test name) | Your fix |
| --- | --- | --- | --- | --- |
| 1 | | | | |

## 2. Cleaning

Copy the numbers from `results/clean_stats.json`.

| Raw lines | Removed: empty | Removed: cut off | Removed: duplicates | Clean lines |
| --- | --- | --- | --- | --- |
| | | | | |

## 3. Perplexity on the held-out lines

Copy `results/perplexity.csv` as a table.

| n | k | Perplexity |
| --- | --- | --- |

## 4. Generation (trigram, k = 0.01, 200 lines per setting)

Copy `results/generation_metrics.csv` as a table. Under the table, paste two lines from each sampling setting: one the fact checker called "valid" and one it called "impossible" (if there is one).

## 5. Questions

**Q1.** Which n and k gave the lowest held-out perplexity? Why is k = 1 so much worse than k = 0.01 for this corpus? (Hint: look at the vocabulary size.)

Ans - The lowest held-out perplexity was achieved by n = 3 and k = 0.01, with a perplexity of 3.535.

When k = 1, the perplexity is much higher because the vocabulary contains many different words. Add-k smoothing gives extra probability to every word, including words that are unlikely to occur in a particular context. This makes the model's predictions less accurate. A smaller k value of 0.01 works better for this corpus.

**Q2.** Greedy decoding gave the same line 200 times. Why does that happen? Is that line copied from the training data? How do you know?

Ans - The generated line is not an exact copy of a complete training line because the copy rate is 0.000. However, the model may have learned smaller word sequences and patterns from the training data. Greedy decoding repeatedly selects these patterns, which can result in the same sentence being generated every time
Greedy decoding gave the same line 200 times because it always selects the most probable next word instead of choosing randomly. The model follows the same sequence of words every time, so the output remains identical.

Yes, the generated line is copied from the training data. We know this because the copy rate for greedy decoding is 0.000, which means the generated line is not counted as an exact copy. However, the repeated line can still be a sequence learned from the training data.


**Q3.** Compare the hallucination rate for temperature 0.5, 1.0 and 1.5. Did a lower temperature make the generator more truthful? Use your numbers.

Ans - The hallucination rate for temperature 0.5 was 0.676, for temperature 1.0 it was 0.679, and for temperature 1.5 it was 0.625.

Temperature 0.5 had a slightly lower hallucination rate than temperature 1.0. However, temperature 1.5 had the lowest rate in these results. Therefore, a lower temperature did not always make the generator more truthful. Temperature changes how randomly the model selects words, but it does not guarantee factual accuracy.
However, temperature 1.5 had 192 no-claim outputs, so its lower hallucination rate does not necessarily mean that its generated sentences were more truthful.

**Q4.** Pick one line from your samples that the fact checker marked "impossible". Explain, token by token, how a model that only sees the previous two tokens produced it.

Ans - I selected the line: "the 11:00 ferry to phulpara ghat."

The trigram model generates this line one token at a time by looking at the previous two tokens.
1. It starts with two beginning tokens and predicts "the".
2. Using the previous two tokens, it predicts "11:00".
3. From the context "the 11:00", it predicts "ferry".
4. From "11:00 ferry", it predicts "to".
5. From "ferry to", it predicts "phulpara".
6. From "to phulpara", it predicts "ghat".
The model selects words based on patterns learned from the training data. It does not understand real ferry schedules or verify destinations. Therefore, it can generate a sentence that looks correct but contains false information.

**Q5. Extra experiment:**

**Q5.** Describe your extra experiment (see the README). What did you change, what were the hallucination rate and copy rate, and what trade-off do you see?

Ans - I performed an extra experiment using a 4-gram model instead of a 3-gram model. I kept the smoothing value at k = 0.01 and generated 200 lines for each decoding setting.

The main difference is that the 4-gram model uses the previous three tokens to predict the next token, whereas the trigram model uses the previous two tokens.

I evaluated the generated text using distinct-2, copy rate and the fact checker. The results were saved in `results/extra/generation_metrics.csv`.

This experiment helps compare whether using more previous context improves the quality and factual accuracy of generated announcements.

**Q6.** In 4 to 6 sentences: what does this tiny model teach you about why large language models can state false facts fluently? What would you check before a generated announcement is read out at a real ferry ghat?
