# Duskline News — 6 December 2026

A program that sums up the world's news of Sunday 6 December 2026 in one
image. Entry for the make.fun bounty
[`news-image-20261206`](https://make.fun/bounty/news-image-20261206)
("Sum up 6 December's world news in one image", $100, 50 places paid).

## The image

A newspaper front page, **THE WORLD IN ONE DAY — SUNDAY · 6 DECEMBER
2026**, 1024×1024 PNG. Lead story plus six more, each with its source and
date:

- **Lead — United States:** Fort Hood shooter Nidal Hasan executed by
  firing squad on Saturday 5 December — the first U.S. military firing
  squad since World War II. *(AP · WSJ · CNN — 5 Dec 2026)*
- **Pakistan:** Eight hostages killed at the Reko Diq copper-gold mine;
  all seven attackers killed. *(AP · Reuters — 5 Dec)*
- **The Gulf:** U.S. F-16 down off Hormuz, pilot rescued; Iran says it
  seized the U.S. rescue boat. *(CENTCOM · Reuters — 5 Dec)*
- **Yemen:** Riyadh intercepts a Houthi missile; the Saudi-led coalition
  strikes back. *(Reuters · ISW — 5 Dec)*
- **Disaster:** Tunnel fire in China kills 26 in the Jikeng tunnel,
  Fujian. *(Xinhua — 5 Dec)*
- **Washington:** Ex-national security adviser John Bolton gets six
  months in prison for keeping classified records. *(CNN · Reuters —
  4 Dec)*
- **Economy:** U.S. sheds 6,000 jobs in November; jobless rate falls to
  4%. *(U.S. Labour Dept — 5 Dec)*

Footer ticker: Trump names Waltz press secretary; China fires a water
cannon at a Philippine vessel; UK spy chief puts Russian troops killed
in Ukraine at 600,000.

## How it works

`draw.py` (build-time only, Pillow) draws the front page from the day's
reported news and writes `entry.png`. `main.py` — the graded program,
Python 3.13 standard library only, no network — copies that PNG byte for
byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`)
and verifies its size and SHA-256, so two runs write identical bytes.
It never writes to the repository directory.

## Run it

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
