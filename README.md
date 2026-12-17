# Two Hours Late, One Perfect Excuse

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tenma325/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tenma325/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3).

**Entry:** Sorry, my alarm quit without notice, my train took its side, and I spent two hours negotiating with the only witness: my coffee.

## The design of the excuse

A perfect excuse has to survive a boss reading it twice, so this one avoids the classic mistake of a single spectacular lie. Instead it stacks failures the reader has personally lived: an alarm that quit without notice, public transport that sided with the alarm, and a two-hour gap that is honestly filled rather than skipped. The negotiation with the coffee gives those hours a scene, and the coffee doubles as the only witness — one who was present for everything and can confirm nothing.

## Why the apology comes first

The first word is doing quiet work. A message that opens with its apology is read as a confession; one that opens with its reasons is read as a defence. Putting Sorry first buys the rest of the sentence a fair hearing, which is why the program treats the opening as a rule rather than a style choice.

## Checks before anything is written

The program confirms the apology leads, the alarm quit without notice, the train took the alarm's side, the two hours were spent negotiating, and the closing witness is the coffee. It also enforces the format the bounty set: a single line, fewer than twenty-five words, ending in a full stop.

## Running it

```bash
python3 main.py
```

It writes the entry plus a trailing newline to `/output/entry.txt`, prints the message itself, and adds one piece of platform advice underneath.

## License

MIT — see `LICENSE`.
