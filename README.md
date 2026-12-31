# Reusing one Bell pair after every answer

**Two laboratories answer fresh Bell questions in every round. How long can they keep
a violation after every possible history?**

The answer depends on which records the guarantee covers. Start with one Bell pair and
no replacement entanglement. Require a conditional CHSH score at least $`2+\epsilon`$
in every round. As the excess $`\epsilon`$ tends to zero,

| History available for conditioning | Maximum number of rounds |
|---|---:|
| All earlier public questions and answers | $`\Theta(1/\epsilon)`$ |
| Complete classical records, including internal schedules and instrument branches | $`\Theta(\log(1/\epsilon))`$ |

Both laboratories receive fresh independent uniform bits and both return fresh answers.
They may communicate between rounds only. Every run counts.

## How the result works

A secret random round can carry the entire violation while ordinary local answers conceal
its timing. The public history never rules out a test in the next round. Conditioning
on the internal schedule exposes that strategy. To keep violating on every complete
branch, the laboratories can instead use full-rank weak measurements, retain entanglement
after even the rarest answers, and prepare a weaker pair for the next round.

## Reading routes

- [Scientific overview](science/README.md) and [principal result](science/histories.md)
- [A filter for every branch](science/filters.md)
- [Learning map](learning/README.md) and [worked example](learning/bridge.md)
- [Earlier work](references/README.md) and [bibliography](references/bibliography.md)
- [Question index](llms.txt)

## Reproduce the checks

Use Python 3.11 through 3.13 with the pinned NumPy release, or an existing compatible NumPy installation.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script computes every question and answer combination from the physical measurement
matrices and tests short public histories. See the [verification guide](verification/README.md)
for the expected results and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
