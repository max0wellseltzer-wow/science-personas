# science-personas (Claude Code plugin package, v0.1.0)

Fourteen expert-persona skills (statistics, probability, causal inference, ML research, operations research, climate risk, security research, research software, actuarial science, network science, statistical physics): think like the expert, name the failure modes first. Text-only, no scripts. Written by K-Dense, Inc. (MIT), selected here; they mention no owner, no workspace and no machine.

## Install

```
/plugin marketplace add max0wellseltzer-wow/science-personas
/plugin install science-personas@science-personas
```

By hand: copy every folder under `skills/` into `~/.claude/skills/`.

## Skills (14)

| skill | what it is for |
|---|---|
| `actuarial-scientist` | Think and work like an expert Actuarial Scientist. |
| `bayesian-statistician` | Think and work like an expert Bayesian Statistician. |
| `causal-inference-scientist` | Think and work like an expert Causal Inference Scientist. |
| `climate-risk-analyst` | Think and work like an expert Climate Risk Analyst. |
| `computer-security-researcher` | Think and work like an expert Computer Security Researcher. |
| `data-scientist` | Think and work like an expert Data Scientist. |
| `machine-learning-researcher` | Think and work like an expert Machine Learning Researcher. |
| `mathematical-statistician` | Think and work like an expert Mathematical Statistician. |
| `network-scientist` | Think and work like an expert Network Scientist. |
| `operations-researcher` | Think and work like an expert Operations Researcher. |
| `probabilist` | Think and work like an expert Probabilist. |
| `research-software-engineer` | Think and work like an expert Research Software Engineer. |
| `statistical-physicist` | Think and work like an expert Statistical Physicist. |
| `statistician` | Think and work like an expert Statistician. |

## How to help, only as much as you like

Nothing here reports back: no telemetry, no hooks, no first-run notice. The one thing a maintainer cannot see is
what a persona did for you. If you want to send that, open an issue at
https://github.com/max0wellseltzer-wow/science-personas/issues with three lines: the prompt you gave, what the
skill did, what you expected instead. Name the version (`v0.1.0`, from `.claude-plugin/plugin.json`). A star tells
the maintainer the pack is being used at all. That is the whole list.

## See also

The same publisher's [skill-maestro](https://github.com/max0wellseltzer-wow/skill-maestro) picks skills for a
task from whatever library you have, these fourteen included, and keeps receipts of what was really used.

## License

MIT; see `LICENSE`. 2026 max0wellseltzer-wow (this selection and its manifests). The skills themselves are Copyright (c) 2026 K-Dense, Inc., MIT License, from https://github.com/K-Dense-AI/scientific-agents (each skill folder's SOURCE.txt names the commit).

Built by `pack_build.py` from the maintainer's library; every text file was scrubbed of the maintainer's machine and checked before it was written.

- `memory/`: added by memory.base; that piece's docstring in GithubMaster says what it is.

- `VAULT.md`: added by obsidian.base; that piece's docstring in GithubMaster says what it is.
