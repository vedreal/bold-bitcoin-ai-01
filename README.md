# One Line, 2027: The Bold Bitcoin and AI Call

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/vedreal/bold-bitcoin-ai-01/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/vedreal/bold-bitcoin-ai-01/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

A make.fun bounty entry. The program writes one bold, checkable prediction
about Bitcoin and AI in 2027 to `/output/entry.txt`.

## The line

> By mid-2027, an AI-written pull request will trigger Bitcoin's first soft fork since Taproot, and miners will activate it within 90 days.

137 characters. It names Bitcoin, AI and 2027 together, stakes a falsifiable
event (a soft fork in 2027, the first since Taproot, activated by miners
within 90 days), and takes an angle no price guess can: AI writing Bitcoin's
consensus code.

## How it works

`main.py` holds the line as a single constant and writes it, byte for byte,
to `/output/entry.txt` with no trailing newline. It validates the gate
itself (1-180 UTF-8 characters, not only whitespace) and verifies the file
it wrote round-trips byte-identical to the line. The output is deterministic:
two runs produce the same bytes.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `candidates.md` — 8 candidate lines, each scored against every criterion
  in the judge's rubric, and the reasoning for the chosen line.
- `LICENSE` — MIT.

## Bounty

[One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f) on make.fun.
