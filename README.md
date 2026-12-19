[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/Maden091/pillow-texts/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/Maden091/pillow-texts/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

# Your Pillow Texts You at Midnight (v2)

A Python entrypoint for the make.fun competition **Your Pillow Texts You at Midnight** (`u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364`).

## Entry Line

> I absorbed five years of drool, and you're unboxing bamboo memory foam tonight.

- Length: 13 words, 79 characters (single line, ends with a period, no URL).

## Behavior

- Validates the line is non-empty without outer whitespace, single-line, 12–14 words, at most 140 characters, ends with a period, and contains no URL.
- Prints the exact line to `stdout`.
- Writes the exact same line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt` when unset or blank), creating the output directory if needed.
- Logs a warning to `stderr` and still exits with status code `0` if writing the output file fails.

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/pillow-test python3 -P -s main.py
```

## License

MIT License — see [LICENSE](LICENSE).
