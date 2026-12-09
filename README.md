[![Competition](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/m1651/makefun-debugging-rule/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/m1651/makefun-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

**The rule:** Never trust a success return on its own: read the record back
and confirm the row exists, the file grew, or the value changed before moving on.

**The trap:** a silent failure — a write, update, or delete that returns
success while nothing actually happened, so the bug hides behind a green
checkmark and every later step debugs the wrong thing.

**How it works:** `main.py` creates `/output` if needed and writes the rule
as a single line of UTF-8 text to `/output/entry.txt`. Run it with
`python3 main.py`.
