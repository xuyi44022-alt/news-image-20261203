# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xuyi44022-alt/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xuyi44022-alt/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)


make.fun bounty: https://make.fun/bounty/news-image-20261203
$100 reward, 50 places paid. Ends Sat Dec 5 2026 00:00 UTC.

## The image

`entry.png` — 1024x1024 PNG, under 1 MiB. One 2x2 editorial grid,
four panels, four stories, each with a short factual caption and no
fake headline or date:

1. **BUFFETT, 96** — Warren Buffett died aged 96 (died Dec 1, reported
   Dec 3). Sources: The Manila Times (AP, Dec 3, 2026), Daily Telegraph
   NZ, JagranJosh.
2. **BEIJING SUMMIT** — Xi Jinping met Kim Jong Un in Beijing; Kim's
   first state visit to China in fifteen years, agreeing to deepen
   cooperation. Sources: The Manila Times (AP, Dec 3, 2026), Times Now,
   JagranJosh.
3. **ORBIT TEST** — Pentagon confirmed China tested a space weapon in
   low Earth orbit in October (Reuters exclusive Dec 1). Sources:
   SimpleLife.news daily roundup Dec 3, Disclosure News, The Manila
   Times.
4. **MAURITANIA, 224 DEAD** — At least 224 migrants reported dead after
   a boat capsized off Mauritania. Sources: The Times of India /
   Education Times school-headlines roundup Dec 3, Daily Telegraph NZ
   ("Over 200 migrants dead off African coast").

No story was invented; the 224 figure is the figure reported in the
Dec 3 roundups cited above.

## How it was built

1. Researched Dec 3, 2026 world news (news search, Dec 3, 2026).
2. Generated the 2x2 grid image with an image model, then resized it
   to 1024x1024 and saved it as `entry.png` (palette PNG, 396 KB).
3. `main.py` deterministically copies `entry.png` to
   `/output/entry.png` — no network, no randomness, no timestamps.

## Run it

```sh
python3 main.py   # writes /output/entry.png
python3 main.py   # second run: byte-identical output
```

## Submit (not done — owner to do)

See BUILD_NOTE.md.
