# Two Hours Late, One Perfect Excuse

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tenma325/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tenma325/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

This repository holds my entry for the make.fun bounty [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3).

**Entry:** Sorry, my alarm quit without notice, my train took its side, and I spent two hours negotiating with the only witness: my coffee.

## Why this excuse

Most late excuses fail because they invent one heroic emergency. This one instead stacks two small, believable betrayals — an alarm that quit without notice and a train that took the alarm's side — and then accounts for the full two hours honestly: they were spent negotiating with the only witness who stayed, the coffee. A boss reading it gets a complete timeline, no fake hospital visit, and a witness who cannot be cross-examined.

## Timing is part of the joke

An excuse is also judged by when it arrives. Sent from the platform, this message reads as a field report from inside the disaster; sent after lunch, the same words read as a short story. The program therefore prints a small delivery note alongside the entry: send it while the coffee — the only witness — is still warm enough to testify.

## How the line is checked

Before writing anything, the program verifies that the alarm quit without notice, that the train took its side, that the two hours are explicitly spent negotiating, and that the message closes on coffee as the only witness. It also counts the words and refuses to write a message that is not a single line under the bounty's 25-word limit.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt`, prints the same message to standard output, and adds the delivery note underneath.

## License

MIT — see `LICENSE`.
