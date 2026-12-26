"""One sentence: the excuse a houseplant gives its owner for dying
while the owner was on holiday."""

import os

SENTENCE = (
    "I died of excellent communication: while you were on holiday, "
    "three apps reminded you to water me, you reminded your sister, "
    "she reminded the neighbour, and everyone felt watered except me."
)


def check(sentence):
    assert 1 <= len(sentence) <= 200, len(sentence)
    assert sentence.endswith(".") and sentence.count(".") == 1
    assert "http" not in sentence and "@" not in sentence
    return sentence


def main():
    check(SENTENCE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
