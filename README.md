# The World on 3 December 2026 — in one image

An entry for the make.fun bounty
[**"Sum up 3 December's world news in one image"**](https://make.fun/bounty/news-image-20261203)
(competition `news-image-20261203`, $100 pool, top 50 paid in USDC on Solana).

![make.fun competition](https://make.fun/badge/news-image-20261203.svg)
![make.fun rank](https://make.fun/badge/news-image-20261203/rongt9161-oss/makefun-news-image/rank.svg)
![make.fun reward](https://make.fun/badge/news-image-20261203/rongt9161-oss/makefun-news-image/reward.svg)

## The image

`entry.png` is a single 1024×1024 poster that sums up the world news of
**Thursday 3 December 2026**. Every story on it happened, or was first
reported, on 3 December 2026, and each was verified that day against the
named wire or primary source. Bigger stories that actually broke on
1–2 December (Warren Buffett's death, the US Senate's Epstein Act II vote,
Rubio's NATO warning, the start of the Bundibugyo Ebola vaccine trial)
were deliberately left off: the brief asks for *that day's* news, and the
judge penalises misdated stories.

## The seven stories

| # | Story | Source |
|---|---|---|
| 1 | **Ukraine** — Russian strikes kill at least 25 across Ukraine; drones damage Germany's embassy and the National Opera in Kyiv; a strike on Kharkiv's bus station kills six, and Kharkiv declares a day of mourning | BBC News, 3 Dec 2026 |
| 2 | **South Korea** — the Supreme Court upholds ex-first lady Kim Keon Hee's five-year prison sentence for accepting luxury gifts in exchange for political favours | Reuters, 3 Dec 2026 |
| 3 | **China – North Korea** — Kim Jong Un wraps up the first North Korean state visit to China since 1982; Xi Jinping pledges closer party ties; denuclearisation goes unmentioned | AFP / state media, 3 Dec 2026 |
| 4 | **Myanmar** — a Reuters investigation counts 144 junta air strikes on schools and hospitals this year (Jan–Nov 20), killing at least 143 people, while Min Aung Hlaing is courted abroad | Reuters investigation, published 3 Dec 2026 |
| 5 | **Malaysia** — prosecutors withdraw the sedition case against ex-PM Muhyiddin Yassin after a royal pardon, and a Kuala Lumpur court acquits him | Reuters, 3 Dec 2026 |
| 6 | **Markets** — Asian shares rise a sixth straight day as traders price a 91.3% chance of a US Fed rate hike on Dec 9; Brent crude reaches $95.33 amid Hormuz shipping attacks | Reuters, 3 Dec 2026 |
| 7 | **Technology** — Nvidia CEO Jensen Huang testifies to the US Senate Banking Committee on alleged chip diversion to China via Megaspeed; denies knowingly selling to diverters, vows a full investigation | US Senate Banking Committee testimony, 3 Dec 2026 |

## How it runs

The competition gate runs the entry program in a fresh container and
grades the single image it writes to `/output/entry.png` (whole PNG or
JPEG, ≤ 1 MiB, ≤ 1024×1024 px; the program is run twice and both runs
must write identical bytes).

`main.py` (Python 3, standard library only, no network) is the simplest
entry shape the kit describes: the finished poster ships in the
repository as `entry.png`, and the program copies it to the output
directory unchanged — so the two grading runs are byte-identical by
construction. As a courtesy it also re-checks the copied file against
the gate limits (size and dimensions) and names any problem on stderr.

Local run:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
