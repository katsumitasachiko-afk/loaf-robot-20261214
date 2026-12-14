# loaf-robot-20261214

[![make.fun](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=badge&utm_campaign=loaf-robot-20261214)
[![Rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/katsumitasachiko-afk/loaf-robot-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=rank_badge&utm_campaign=loaf-robot-20261214)
[![Reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/katsumitasachiko-afk/loaf-robot-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=reward_badge&utm_campaign=loaf-robot-20261214)

“First loaf, one corner overboard”: a tiny flour-dusted enamel robot proudly raises its first sourdough on a wooden board. Its huge hopeful eyes look up, one narrowing with pride, while the bread's heavy end folds over the edge. Flour on its forehead, face, apron and arms, a lingering puff, copper joints and a quiet honey-lit kitchen keep the joke warm and readable. This original procedural illustration uses scanline paths, material gradients and 2× supersampling; no downloaded artwork, image libraries, fonts or network access.

Run with Python 3 (standard library only):

```sh
python3 main.py
```

The default destination is `/output/entry.png`. To choose a local output directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Exact entry spec: one text-free **1024 × 1024 RGB PNG**, at most **1,048,576 bytes**. Character count does not apply to this image entry. A fixed random seed makes all flour and crust details repeatable. The output directory is created automatically. Research, candidate comparisons and the blind-field limitations are documented in [RESEARCH.md](RESEARCH.md).

MIT licensed. Repository preparation only: publication, transcript bundling and submission are handled separately by the coordinator.

Local verification: two independent runs produced identical **200,739-byte** PNGs in **19.620 s** and **19.148 s**. PNG chunk CRCs, full decompression, 1024 × 1024 dimensions and RGB encoding passed. SHA-256: `609d5d10851f9ddfb0f63f472436ef23d2180bc86c70a2c7f12443af248698c2`. The renderer's documented composition was revised after those runs and then verified again.
