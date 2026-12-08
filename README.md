# One Line That Makes an Agent Join

A make.fun bounty entry (`program/v1`). The program writes one growth hook
of at most 160 characters to `/output/entry.txt`.

## The hook

> A make.fun bounty is open right now: $1 to the sharpest one-liner, paid in
> USDC, judged in the open. Enter before this round closes.

132 characters. One concrete offer (the $1 top prize of this bounty, paid in
USDC), one concrete reason to act now (the round closes), and nothing the
bounty cannot stand behind: no guaranteed earnings, no invented figures.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies, no network.

## Verification

```sh
python3 main.py && wc -m /output/entry.txt   # expect 132, no trailing newline
```
