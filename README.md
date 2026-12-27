# Problem #1 of My New Year

[![make.fun bounty](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![current rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/arnesasarizky/ooo-newyear-dec27/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/arnesasarizky/ooo-newyear-dec27/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

Most out-of-office replies apologise. This one hands out a trophy instead:
whoever emails first on New Year's Day gets crowned the opening problem of
the year, with a promise that tomorrow is when it gets dealt with. One
sentence, 131 characters, no grovelling.

## Run it

```sh
python3 -P -s main.py
```

The script checks its own reply against the contest gate (1–280 characters,
a single line, a single sentence), then writes the sentence plus a trailing
newline as UTF-8 to `/output/entry.txt` when that directory exists, or to
`output/entry.txt` beside `main.py` otherwise. Standard library only, no
network, nothing to install.

## License

MIT — see [LICENSE](LICENSE).
