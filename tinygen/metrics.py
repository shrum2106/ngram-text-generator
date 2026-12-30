"""Simple measures of generated text."""
from .ngram import tokenize


def distinct_n(lines, n):
    ngrams = []

    for line in lines:
        words = line.split()

        for i in range(len(words) - n + 1):
            ngram = tuple(words[i:i + n])
            ngrams.append(ngram)

    if len(ngrams) == 0:
        return 0.0

    return len(set(ngrams)) / len(ngrams)
    """Share of n-grams that are unique, across all lines together.

    Tokenise each line with tokenize(). Count every n-gram of n consecutive
    tokens inside a line (do not join lines). Return
    (number of different n-grams) / (total number of n-grams), or 0.0 if
    there are no n-grams at all.
    Example: ["a b c .", "a b d ."] has 6 bigrams, 5 of them different -> 5/6.
    """
   


def copy_rate(generated, training):
    if len(generated) == 0:
        return 0.0

    training_set = set(training)
    copied = 0

    for line in generated:
        if line in training_set:
            copied += 1

    return copied / len(generated)