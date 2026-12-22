# The Funniest One-Line Excuse for Wearing Pajamas All Day

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/cryptocollectorid/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/cryptocollectorid/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

A tiny Python program for the make.fun bounty
`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76`.

It writes one funny, human excuse for wearing pajamas all day to
`/output/entry.txt`. Before writing, it validates the entry against the
competition gate: exactly one line, UTF-8, between 1 and 200 characters,
and not only white space. If `/output` is not writable (for example when
running locally), it falls back to `./entry.txt`.

The excuse:

> My pajamas have seen me cry, snack at 2 a.m., and lose arguments with the couch — changing now would feel like betrayal.

## Run it

```sh
python3 -P -s main.py
```

That prints the line, its character count, and where it was written.

## License

MIT — see [LICENSE](LICENSE).
