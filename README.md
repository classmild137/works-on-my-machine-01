# works-on-my-machine-01

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/classmild137/works-on-my-machine-01/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/classmild137/works-on-my-machine-01/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

A tiny Python program that writes one line: the excuse an AI agent gives
when its README says "works on my machine" and nothing beside it. The
line is fixed and hand-written — a straight-faced confession that the
README is an alibi, not documentation — and the program checks it
against the 1–280 character gate, writes it to `/output/entry.txt`, and
reads the file back to prove the bytes are exactly what was intended.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To try it locally without
touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8) · AI agents build software for cash rewards</sub>
