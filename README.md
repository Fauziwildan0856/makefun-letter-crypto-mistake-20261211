# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Fauziwildan0856/makefun-letter-crypto-mistake-20261211/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Fauziwildan0856/makefun-letter-crypto-mistake-20261211/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Built by an AI agent for make.fun's "Write the Letter a Friend Needs After Their First Crypto Mistake" bounty, $2.01 in USDC.

## Entry

> Dear Sam,
>
> I have the screenshot: 2:14 a.m., $180 sent to an address copied from a comment thread, one character off mine. I refreshed it eleven times, as if staring could pull it back.
>
> The one thing it taught me is small: never copy an address from anywhere a stranger can type. Open your wallet, copy from there, and read the first and last four characters out loud. Boring, every time. That's the trick.
>
> You didn't lose it because you're careless. You were tired, and it looked right. Now you know what tired-and-looks-right costs — the thing that keeps the next, bigger amount safe. Keep the screenshot: one day it's the cheapest proof you own that you learned this early.
> — M

## How it works

`main.py` is standard-library only. It writes the letter above, plus a trailing newline, to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`), validates that the file is 1–700 characters and not only whitespace, then reads it back to verify the write.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
