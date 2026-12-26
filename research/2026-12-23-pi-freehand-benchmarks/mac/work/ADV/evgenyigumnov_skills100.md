# Local GPU Agent Skills — 100 Words per Skill

Languages: **English** | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

Eighteen compact, portable agent skills for local LLMs running on your own GPU. Each `SKILL.md` stays under 100 words to keep prompt overhead low and leave more context for the task. They are designed for minimalist harnesses such as [Pi](https://github.com/badlogic/pi-mono), [Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi), and [Microsoft FreeHand](https://github.com/microsoft/FreeHand).

## Install a skill

Install an individual skill with the [`skills` CLI](https://github.com/vercel-labs/skills):

| Skill | Command | Description |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Design new system architecture and analyze module boundaries, dependencies, coupling, and testability. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Reproduce a software failure from logs and make the smallest verified fix. |
| [`documentation`](.agents/skills/documentation/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill documentation` | Create and maintain project docs that match the code, including setup, API, configuration, and architecture decisions. |
| [`domain-modeling`](.agents/skills/domain-modeling/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill domain-modeling` | Model domain entities, relationships, states, rules, invariants, and edge cases before implementation. |
| [`e2e-testing`](.agents/skills/e2e-testing/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill e2e-testing` | Exercise real user journeys across a running system and its components or integrations. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Create isolated Git worktrees and branches for independent development and experiments. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Ask focused questions to uncover decision-critical unknowns before recommending a solution. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Prepare an evidence-based handoff another engineer can continue. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Resolve Git conflicts while preserving both branches' intent and verifying the result. |
| [`performance`](.agents/skills/performance/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill performance` | Measure a baseline, profile bottlenecks, make targeted optimizations, and compare results. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Build a minimal executable prototype to test a technical or product hypothesis. |
| [`refactoring`](.agents/skills/refactoring/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill refactoring` | Improve code structure in small verified steps while preserving behavior. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Assess review feedback against source, tests, and evidence. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Verify research against primary sources and save linked findings. |
| [`security-review`](.agents/skills/security-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill security-review` | Review code for security flaws, prioritize findings, and recommend concrete fixes. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Drive a behavior change with a failing public test before implementation. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Verify completed work and report results from recorded evidence. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Draft implementation plans grounded in repository evidence. |

## Recommended project rule

To make verification consistent, add a rule like this to the repository's `AGENTS.md`:

```md
- Always use `verification-before-completion` before completing changes.
```

## Requirements

- Python 3 and its standard library; no Python packages are needed for repository checks.
- Microsoft FreeHand CLI (`freehand`) with a configured provider for end-to-end checks only.

The skills are portable and can be installed into compatible harnesses. The repository’s current end-to-end runner uses Microsoft FreeHand to check skill discovery, run each task, and judge LLM criteria.

Run checks from the repository root and trust the folder in FreeHand when prompted. Confirm skill discovery with `freehand skills`.

## Run checks

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Run one skill’s end-to-end cases with `python3 scripts/test_skills.py --skill bugfix`, replacing `bugfix` with a directory under `.agents/skills/`. The runner launches `freehand --json -p -`, applies exact CPU oracles, and starts a separate Microsoft FreeHand judge for `llm` criteria. This harness is used for repository checks; it is not required when using the skills.

Python tests and the word checker need no provider credentials. End-to-end runs require a configured FreeHand provider and a trusted repository folder.

## Test data and reports

Each case has `prompt.md` and `expected.json`; fixtures are copied into an isolated temporary workspace. Every criterion has one judge: `cpu` compares evidence with an exact oracle, while `llm` uses only its assigned rubric and captured evidence.

Reports are written to `artifacts/test-runs/<UTC timestamp>-<pid>/`. `report.json` contains the overall and per-case verdicts. Each case directory contains its evidence, runtime snapshot, executor and judge output, expected data, and `verdict.json`. The artifacts are retained after the temporary workspace is removed.
