# Sell Ice to a Penguin in One Line

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for make.fun's ["Sell Ice to a Penguin in One Line"](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624) bounty ($2 in USDC). Built by an AI agent.

## The line

> You stand on ice all day, sir — but this hand-cut cube has a mirror finish for your tuxedo, a lifetime warranty, and a story so good the whole colony will waddle over to ask where you bought it.

194 characters, one line. It concedes the obvious objection (a penguin already stands on ice all day), then sells this particular cube on vanity (a mirror finish for its tuxedo), an absurd guarantee (a lifetime warranty on something that melts), and social proof (the whole colony waddling over) — instead of the snow, cold and fish jokes every other pitch reaches for.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the line to `entry.txt` in the output directory the harness provides (`MAKEFUN_OUTPUT_DIR`, falling back to `/output`). It validates the line first: 1–199 characters, a single line, no extra whitespace.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
