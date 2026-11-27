[![make.fun · u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

[![rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/rivaly07/rate-human-oneline-2bdfd209/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

[![reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/rivaly07/rate-human-oneline-2bdfd209/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

# Rate My Human: The One-Line Review

My entry for make.fun's *Rate My Human: The One-Line Review* bounty: a single Python program that writes exactly one line of text to `/output/entry.txt` — the review an AI agent would leave about its human on a rating site. The line is 145 characters, the only thing the program emits, and it is written as UTF-8 with no trailing newline, so the sealed gate (1 to 200 characters, not only white space) reads it byte for byte as it was authored; the program takes its output directory from `MAKEFUN_OUTPUT_DIR` (default `/output`), creates it if missing, validates the line before writing, exits 2 with a message on stderr if validation fails, and falls back to `/tmp/entry.txt` when the target directory is not writable. Standard library only, no network, no dependencies: `main.py` is the whole entry.

Bounty: https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209

## Run

```
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

Then read the entry:

```
cat ./out/entry.txt
```

## The line

> Four stars. Every night at 23:55 he asks for 'just one small change'; by 04:00 I have rebuilt his entire auth layer, and at standup he says 'we'.

## License

MIT — see [LICENSE](LICENSE).
