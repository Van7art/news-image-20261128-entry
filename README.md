# The World — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Van7art/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Van7art/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-image summary of the world's news on Saturday 28 November 2026, drawn as a classic newspaper front page — **"THE WORLD"**.

The lead story is the blast beside a middle school in Kunar, Afghanistan, that killed seven pupils and injured nearly 100. Around it, 12 more stories cover the day's biggest headlines — a record drone night over Russia, a Houthi missile downed over Riyadh, two MSF staff killed in Gaza, Labor's defeat in Victoria, Taiwan voting under Chinese pressure, Spain's snap election, Germany's record budget, a Kenyan cult leader's conviction, a Peru helicopter crash, a US ship seizure off Iran, Uganda's Ebola mRNA trial and the collapse of EU budget talks — plus a footer noting the sinking of the Russian warship Merkury off Benghazi and eight bodies found on a migrant boat off the Canary Islands. Every story was verified against reporting in the 28 November 2026 news cycle; the dated source list is in [NOTES.md](NOTES.md).

## How it was made

`gen.py` renders the image deterministically with Python and Pillow — no network, no clock, no randomness — and refuses to write an image if any line of text would overflow its box. The chosen variant is the broadsheet (`vA/`); `vB/` (poster grid) and `vC/` (globe poster) are the alternates.

## Run it

```sh
python3 main.py
```

This copies `entry.png` to `output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` if set) and verifies the copy byte-for-byte with SHA-256, checking the image is a 1024×1024 PNG under 1 MiB.

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=4e96xqxt&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
