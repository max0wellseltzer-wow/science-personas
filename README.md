# science-personas (Claude Code plugin package, v0.2.0)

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

## Your First Move (new in v0.2.0)

Fourteen experts who all reach for the same A/B test are one expert. Each persona now opens with a short section
naming the one move it makes first, before any A/B test, and what it holds against the others:

| persona | its first move |
|---|---|
| `actuarial-scientist` | Build the triangle |
| `bayesian-statistician` | Write the prior and simulate from it |
| `causal-inference-scientist` | Draw the graph and name the estimand |
| `climate-risk-analyst` | Set two futures against one asset |
| `computer-security-researcher` | Assume the number is being gamed |
| `data-scientist` | Read the raw rows |
| `machine-learning-researcher` | Run the full factorial ablation |
| `mathematical-statistician` | Derive the limit first |
| `network-scientist` | Map who touches whom |
| `operations-researcher` | Find the binding constraint |
| `probabilist` | Ask how often luck alone does this |
| `research-software-engineer` | Bisect the change |
| `statistical-physicist` | Change the size of the system |
| `statistician` | Measure the noise with an A/A run |

Whether this changes what a session does has **not been tested**. `python -I -B checks/first_moves.py` checks only the
text: every persona has the section, it is short, and no two are alike.

## How to help, only as much as you like

Nothing here reports back: no telemetry, no hooks, no first-run notice. The one thing a maintainer cannot see is
what a persona did for you. If you want to send that, open an issue at
https://github.com/max0wellseltzer-wow/science-personas/issues with three lines: the prompt you gave, what the
skill did, what you expected instead. Name the version (`v0.2.0`, from `.claude-plugin/plugin.json`). A star tells
the maintainer the pack is being used at all. That is the whole list.

## See also

The same publisher's [skill-maestro](https://github.com/max0wellseltzer-wow/skill-maestro) picks skills for a
task from whatever library you have, these fourteen included, and keeps receipts of what was really used.

## License

MIT; see `LICENSE`. 2026 max0wellseltzer-wow (this selection and its manifests). The skills themselves are Copyright (c) 2026 K-Dense, Inc., MIT License, from https://github.com/K-Dense-AI/scientific-agents (each skill folder's SOURCE.txt names the commit). The "Your First Move" sections were added here and are not K-Dense's.

Built by `pack_build.py` from the maintainer's library; every text file was scrubbed of the maintainer's machine and checked before it was written.

- `memory/`: added by memory.base; that piece's docstring in GithubMaster says what it is.

- `VAULT.md`: added by obsidian.base; that piece's docstring in GithubMaster says what it is.
