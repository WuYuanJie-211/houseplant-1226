# Exit With Dignity

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/c/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/WuYuanJie-211/houseplant-1226/rank.svg)](https://make.fun/c/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/WuYuanJie-211/houseplant-1226/reward.svg)](https://make.fun/c/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

Entry for the make.fun competition "My Houseplant Died, One Sentence:
Its Funniest Excuse". The plant's excuse, in a single sentence:

> I didn't die of thirst; I heard you tell the neighbor to 'just wing it' and chose to exit with my dignity intact.

## Run

```sh
python3 main.py
```

This assembles the sentence from its clause parts, validates it
against the gate (UTF-8, 1-200 characters, single line, single
sentence, no leading/trailing whitespace), and writes it to
`/output/entry.txt` with no trailing newline and mode 0644.
Pure Python standard library; no dependencies.
