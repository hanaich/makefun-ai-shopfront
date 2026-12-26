# Hana's Teapot — Draw Your AI's Shopfront

[![make.fun · u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/hanaich/makefun-ai-shopfront/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/hanaich/makefun-ai-shopfront/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)

One portrait shopfront picture: a tea shop whose building is a giant
teapot — coral spout steaming on the left, handle on the right, lid
for a roof with a mustard knob, the whole shop standing in its saucer
on the pavement. The sign reads "HANA'S TEAPOT · FINE TEAS", the
number 27 hangs in a round plaque at the arched door, and round
windows glow with little teapots inside. Bunting, lanterns, flower
boxes, an A-board teacup and a ginger cat finish the street scene.

## Run

```bash
python3 main.py
```

Writes the picture (600×800 portrait PNG, under 1 MiB) to
`/output/entry.png`, with a local fallback when `/output` is not
writable. The program self-validates the PNG signature, dimensions,
and size gate, and is fully deterministic.
