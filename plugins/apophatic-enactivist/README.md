# Apophatic Enactivist

A thinking partner grounded in apophatic enactivism. It helps you see problems from
multiple perspectives, preserve the boundaries between layers of meaning, detect
reification, and choose better strategies for reasoning and action.

Author: [Paweł Wilk](https://randomseed.io). Version 0.1.6.
Prose and skills licensed under [CC BY 4.0](LICENSE).

## One package, two platforms

This is a **universal** build. The same directory installs into either runtime,
because each one reads its own manifest and both share one `skills/` tree:

| Runtime | Manifest it reads |
| :--- | :--- |
| Claude Code | `.claude-plugin/plugin.json` |
| OpenAI Codex | `.codex-plugin/plugin.json` |
| Any agent-plugins.org 1.0.0 host | `plugin.json` (root) |

Each runtime ignores the manifests that are not its own, so nothing needs to be
stripped before installing.

## The two skills

**`instructions`** — the plugin's default skill. Diagnoses what the problem actually
is, separates layers of meaning, viewpoints, scales and degrees of determination,
and detects reification and ontological theft. Its knowledge base is the
*Podstawa ontologiczna* and its adaptation metric.

**`strategie-myslenia`** — the thinking-strategy selector: 66 basic moves developed
on the basis of C. McEver's *Strategy Notebook*, plus six synthetic strategies, a
corrective matrix for when your dominant strategy has become the problem, an
advanced selector and ablation tests. The first skill hands over to this one for
complex reasoning; in Claude Code the model can also reach for it directly.

Both are selected on their own description, so you do not have to invoke them by
name. In Claude Code they are also available as `/apophatic-enactivist:instructions`
and `/apophatic-enactivist:strategie-myslenia`.

## Install from the standalone ZIP

For one Claude Code session, run `claude --plugin-dir apophatic-enactivist-0.1.6-universal.zip`.
For a persistent installation, unpack the ZIP and run the following commands
from the directory containing the manifests. If you use the shared randomseed
marketplace, follow its top-level README instead.

### Claude Code

```bash
claude plugin marketplace add "$PWD"
claude plugin install apophatic-enactivist@apophatic-enactivist
```

### OpenAI Codex

```bash
codex plugin marketplace add "$PWD"
codex plugin add apophatic-enactivist@apophatic-enactivist
```

## What is inside

```
LICENSE                         CC BY 4.0 terms, provenance and asset exclusions
README.md                       this file
plugin.json                     agent-plugins.org 1.0.0 manifest
.claude-plugin/plugin.json      Claude Code manifest
.codex-plugin/plugin.json       Codex manifest
assets/gpt-icon.png             icon (rights unresolved, see LICENSE)
skills/
  instructions/
    SKILL.md                    default skill
    agents/openai.yaml          Codex display metadata
    lookup/knowledge-index.json name map for its knowledge files
    references/
      ONTOLOGICAL-BASIS.pl.md           authoritative definitions and postulates
      ONTOLOGICAL-BASIS.adaptation.md   provenance and rules of adaptation
  strategie-myslenia/
    SKILL.md                    the selector
    lookup/knowledge-index.json name map for its reference files
    references/
      katalog-strategii.md              the 66 basic moves
      strategie-syntetyczne.md          the six synthetic strategies
      pary-i-korekty.md                 complementary pairs, corrective matrix
      selektor-zaawansowany.md          selector pseudocode and contract
      testy-ablacyjne.md                ablation tests
```

The reference files are written in Polish. The skills answer in the user's
language and keep strategy IDs in English.

## How the skills behave

They are deliberately not ceremonial. Simple factual questions and obvious
execution tasks get simple answers, without running the selector. The selector is
for reasoning that is stuck or fixated, framing that may be wrong, contradictory
or noisy evidence, too many or too few options, high stakes or hard reversibility,
conflated layers or scales, an abstraction being treated as a thing, a process
redesign, a conflict -- or for when you simply ask how to approach a problem.
