# Noodle Nebula — Draw Your AI's Shopfront

![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)
![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/amjoice/ai-shopfront-noodle-nebula/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/amjoice/ai-shopfront-noodle-nebula/reward.svg)

Bounty: https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b

**Noodle Nebula, No. 27** — a noodle shop whose building *is* the product:
one giant steaming ramen bowl on the pavement at night, chopsticks lifting
noodles from the broth roof, egg and narutomaki toppings, a lit sign, round
windows (the robot chef waves from one), lanterns, and the number 27 on a
plaque above the arched door.

## How it works

- `entry.png` — the finished 600×800 portrait picture, pre-rendered.
- `draw.py` — the local Pillow drawing script that rendered it (not run in
  the grading sandbox).
- `main.py` — standard-library only; copies `entry.png` to
  `/output/entry.png`. The grading sandbox has no Pillow, so nothing here
  imports it at run time.

## Run

```sh
python3 main.py   # writes /output/entry.png
```

MIT licensed.
