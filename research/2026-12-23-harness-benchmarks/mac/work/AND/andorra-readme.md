<p align="center">
  <a href="https://andorracode.com">
    <img src="assets/andorra-logo.png" alt="Andorra Code logo" width="128">
  </a>
</p>

<h1 align="center">Andorra Code</h1>

<p align="center">
  <strong>The coding agent you design.</strong><br>
  Build repeatable multi-agent graphs across cloud and local models, powered by Andorra's Harness.
</p>

<p align="center">
  <a href="https://andorracode.com"><img src="https://img.shields.io/badge/website-andorracode.com-020015?style=flat-square" alt="Website"></a>
  <a href="https://andorracode.com/docs"><img src="https://img.shields.io/badge/docs-andorracode.com%2Fdocs-2563eb?style=flat-square" alt="Documentation"></a>
  <a href="https://andorracode.com/download"><img src="https://img.shields.io/badge/download-Desktop%20%26%20CLI-181717?style=flat-square" alt="Download"></a>
  <a href="https://andorracode.com"><img src="https://img.shields.io/badge/status-Closed%20Beta-orange?style=flat-square" alt="Status: Closed Beta"></a>
</p>

<p align="center">
  <a href="#get-started">Get Started</a> ·
  <a href="#official-plugins-skills--graphs">Official Plugins, Skills &amp; Graphs</a> ·
  <a href="#documentation--feedback">Documentation</a>
</p>

---

**Andorra Code** is an agentic coding tool for building repeatable multi-agent workflows as graphs. Design a workflow once, routing complex steps to cloud frontier models and routine steps to fast or local models, then run it again and again with consistent results.

Along the way, **Andorra One**, our own proprietary trained System One decision model, handles routine decisions so your main models focus on the hard work and your subscriptions and quotas go further.

| Capability | What it gives you |
| --- | --- |
| **Multi-agent graphs** | Visually compose planners, parallel implementers, test fixers, reviewers, and summarizers in the Graph Builder or with `/graph-manager`. |
| **Cloud + local model routing** | Mix Claude, Codex, Antigravity, API keys, and local model servers per node in the same workflow. |
| **Andorra One** | Proprietary System One decision model that offloads routine routing and loop decisions to save tokens and preserve quota. |
| **Curated Discover catalog** | Browse official **Andorra** skills, approved plugins, and example graphs in-app with 100% opt-in 1-click install and import. |

> [!NOTE]
> Andorra Code is currently in **Closed Beta** and active development. Features, commands, and APIs may change without notice. During Closed Beta, all tiers get unlimited **Andorra One** usage — sign up at [andorracode.com](https://andorracode.com).

## Get started

Andorra Code is available as both a **desktop app** and a **terminal app** (`andorra` / `andorracode`) for macOS (Apple silicon), Windows, and Linux.

1. Sign up for the Closed Beta at [andorracode.com](https://andorracode.com).
2. Download the desktop app or follow the terminal app install instructions at [andorracode.com/download](https://andorracode.com/download).

Once installed, open the desktop app or run `andorra` inside any project directory. On first launch, type `/providers` to connect a model — bring your Claude, Codex, or Antigravity subscription, add an API key, or point it at a local model server. Run `andorra update` anytime to upgrade to the latest release.

## Official Plugins, Skills & Graphs

This repository hosts Andorra Labs' curated directory of approved **plugins**, **skills & skillsets**, and **example graphs**, indexed in [`catalog.json`](catalog.json). Entries may live directly in this repository or link to approved external GitHub repositories.

Andorra Code's desktop app reads [`catalog.json`](catalog.json) to populate the in-app **Discover** popup:

- **100% opt-in:** Nothing from this catalog is ever installed automatically. You choose what to install or import.
- **Official Andorra first:** Built-in Andorra Code skills and opt-in **Andorra** skillsets appear at the top of **Discover**.
- **1-click Install & Import:** Install approved plugins and skills directly from **Customize → Discover** (or the sidebar **Discover** shortcut), and import example graphs directly into your workspace or Graph Editor.

### Directory layout

| Directory | Contents | Guide |
| --- | --- | --- |
| [`plugins/`](plugins/) | Approved Andorra plugins (`andorra-plugin.json` bundles of skills and optional MCP servers) and external plugin references. | [plugins/README.md](plugins/README.md) |
| [`skills/`](skills/) | Approved standalone skills (`SKILL.md`), official **Andorra** skillsets, and external skill repository links. | [skills/README.md](skills/README.md) |
| [`graphs/`](graphs/) | Approved `schemaVersion: 4` example multi-agent graphs ready for 1-click import. | [graphs/README.md](graphs/README.md) |
| [`catalog.json`](catalog.json) | Machine-readable v1 index consumed by Andorra Code's **Discover** popup. | [scripts/validate-catalog.mjs](scripts/validate-catalog.mjs) |

### Approved catalog

Approved plugins, skills/skillsets, and example graphs will appear here and in the in-app **Discover** popup as they are published.

- **Official Skills & Skillsets (`Andorra`):** Watch this repository for upcoming opt-in skillsets published under `Andorra`. Andorra Code also ships built-in skills (such as `/graph-manager`, `/doctor`, `/diagram`, and `/mockup`) visible at the top of **Discover**.
- **Approved Skills & Skillsets:**
  - **[Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws)** (`AWS`) — Official AWS skills for building, deploying, securing, and managing applications on AWS.
  - **[Google Cloud Cluster Toolkit](https://github.com/GoogleCloudPlatform/cluster-toolkit)** (`Google Cloud`) — Skills for authoring AI/ML and HPC cluster blueprints, migrating from XPK, and debugging GKE Kueue workloads.
  - **[Superpowers](https://github.com/obra/superpowers)** (`obra`) — Composable software development methodology for brainstorming, planning, TDD, debugging, and code review.
  - **[Skills for Real Engineers](https://github.com/mattpocock/skills)** (`Matt Pocock`) — Composable engineering skills for domain modeling, codebase design, specs, TDD, and review.
  - **[pstack](https://github.com/cursor/plugins/tree/main/pstack)** (`Cursor`) — Rigorous engineering playbooks and verification principles for parallel agent workflows.
  - **[Android Skills](https://github.com/android/skills)** (`Android`) — Official Android development skills from `developer.android.com` covering AGP upgrades, CameraX, on-device AI, and Android CLI.
  - **[Swift iOS Skills](https://github.com/dpearson2699/swift-ios-skills)** (`Derek Pearson`) — 86 skills for iOS 26+, Swift 6.3, SwiftUI, structured concurrency, SwiftData, StoreKit 2, and Apple frameworks.
- **Approved Plugins:** *None published yet — check [`catalog.json`](catalog.json) or open **Discover** in Andorra Code for the latest list.*
- **Example Graphs (`Andorra`):**
  - **[Plan, Build & Review](graphs/plan-build-review.json)** (`4` nodes) — Read-only Orchestrator explores the codebase and confirms the plan with you via `ask_user`, Builder implements and tests it, and Reviewer loops findings back up to 3 times.
  - **[Feature Development](graphs/feature-development.json)** (`5` nodes) — Read-only delegating Orchestrator dispatches up to 4 parallel worktree subagents, Test Fixer verifies the full suite, Code Reviewer audits the diff, and Summarizer reports results.
  - **[Bug Investigation & Fix](graphs/bug-investigation-and-fix.json)** (`4` nodes) — Test-first debugging pipeline with a read-only Investigator, regression-test Fixer, and read-only Verifier loop.
  - **[Build & PR Review Loop](graphs/pr-review-loop.json)** (`3` nodes) — End-to-end GitHub pull request workflow pairing a Builder with Andorra's built-in 3-round `Andorra Review` step.

### Installing from the terminal

You can also install any plugin or skill directly from the terminal app with `/plugins` or `/skills` using a GitHub URL (including subdirectory URLs like `https://github.com/Andorra-Labs/Andorra-Code/tree/main/plugins/<name>`).

## Documentation & feedback

- **Website & accounts:** [andorracode.com](https://andorracode.com)
- **Documentation:** [andorracode.com/docs](https://andorracode.com/docs)
- **Bug reports & security:** Run `/bug-report` inside Andorra Code to send a private report (issues on this GitHub repository are not monitored; see [SECURITY.md](SECURITY.md))

## License & about this repository

This repository is the public home for Andorra Code's overview, official plugins and skills catalog, example graphs, and guides. Andorra Code is closed source, and external pull requests are not accepted here.

© 2026 Andorra Labs, LLC. All rights reserved. See [LICENSE.md](LICENSE.md) and our [Terms of Use](https://andorracode.com/terms).
