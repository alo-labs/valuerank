---
title: Build for everyday coding and agent workflows with Muse Ember 1.1
id: build-for-everyday-coding-and-agent-workflows-with-muse-ember-11
tags:
- muse-ember-allowance-8ed42b
created: '2026-12-17T05:15:28.449638Z'
source: https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1
source_domain: dev.meta.ai
fetched_at: '2026-12-17T05:14:58.292907Z'
fetch_provider: crawl4ai
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

[Skip to content](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1#kadabra-shell-main)
Today we’re introducing Muse Ember 1.1 in [Muse Code](https://dev.meta.ai/code) and on [Meta Model API](https://dev.meta.ai/products/meta-model-api). It builds on Muse Ember 1.0 with stronger performance on multi-step tool workflows, richer visual and 3D code outputs, and faster long-input processing in tested configurations. Built for high-volume execution, Muse Ember 1.1 helps developers put those improvements to work across everyday coding and agent tasks.
Regular pricing per million tokens for Muse Ember 1.1 is $0.07 for input, $0.35 for output and $0.002 for cached input, with no long-context premium. This marks a 30% decrease in costs over Muse Ember 1.0, and from December 8th to 15th, 2026, introductory input, output and cached input token prices are $0 / $0 / $0 on Meta Model API, OpenRouter, Vercel, OpenCode, Oracle and Google Cloud.
Install Muse Code today to start building:
macOS and LinuxWindows
to navigate
`curl -fsSL https://dev.meta.ai/install.sh| bash`
For more details on the models and their research foundations, check out the Muse Ember 1.1 post on the [Meta AI Research blog](http://research.meta.ai/blog/muse-ember-1.1).
## TL;DR
  * **Turn plans into action at scale:** Muse Ember 1.1 is built to scale out the work agents repeat all day: making targeted code changes, calling tools and extracting information from documents. It works natively with text, images, audio, and video, so agents can use the information they need in the same workflow.
  * **More efficient with stronger task performance:** Muse Ember 1.1 excels at completing multi-step automation tasks, building richer visual and 3D code outputs, and processing long inputs faster in tested configurations.
  * **Pair lightweight execution with deeper reasoning:** Pair Muse Ember 1.1 with a larger Muse model for complex work: the larger model handles planning and deeper reasoning, while Muse Ember carries out the steps that move the work forward.
  * **Muse Ember recipes:**
    * [Convert python codebase to rust with parallel agents](https://github.com/meta-models/meta-model-cookbook/tree/main/08_muse_ember/01_python_to_rust)
    * [Scale multimodal work with one planner and many small agents](https://github.com/meta-models/meta-model-cookbook/tree/main/08_muse_ember/02_organizing_images_with_subagents)


## Muse Ember 1.1
Stronger multi-step task performance makes Muse Ember 1.1 worth testing on tool workflows where each result guides the next action. For applications that process long documents, Muse Ember 1.1 uses sparse attention to process long inputs faster in tested configurations, and its token pricing has no long-context premium.
Muse Ember 1.1 produces richer code for visual and 3D experiences than Muse Ember 1.0, including interactive prototypes. For document workflows, Muse Ember 1.1 can extract an invoice number and total from provided text, or return a short summary your application uses to route the next step.
At max reasoning effort on Artificial Analysis evals, Muse Ember 1.1 performs competitively in its class across multimodal, agentic and coding tasks:
muse-ember-benchmarks
To get the most out of Muse Ember 1.1, developers should leverage these two recipes introduced with [Muse Ember 1.0](https://dev.meta.ai/resources/blog/build-with-muse-ember), which offer practical starting points for evaluation.
### Convert Python codebase to Rust with parallel agents
Across 16 Pygments lexers, Muse Wonder plans the Python-to-Rust migration, resolves shared dependencies, and defines interfaces and acceptance checks. Muse Ember workers handle individual lexer ports in separate worktrees: they read Python, write Rust, check behavior, fix issues, and report results for Muse Wonder to review. [Get Started](https://github.com/meta-models/meta-model-cookbook/tree/main/08_muse_ember/01_python_to_rust)
### Scale multimodal work with one planner and many small agents
Muse Wonder uses sample captions to choose albums, writes and tests the pipeline, and starts 16 workers across a 10,000-photo collection. Muse Ember 1.1 processes photo batches and returns text captions and album choices. The script renames and moves the files, and Wonder checks the filing. [Get Started](https://github.com/meta-models/meta-model-cookbook/tree/main/08_muse_ember/02_organizing_images_with_subagents)
## Start building today
Already have an existing project built around the OpenAI SDK? You’re just one base_url change away from generating your first API call with Muse Ember 1.1. If you already use an OpenAI-compatible client, configure it for Meta Model API with your [API key](https://dev.meta.ai/api-keys) and set the model to muse-ember-1.1.
If this is your first time building with Muse models, the [Meta Model Cookbook](https://github.com/meta-models) walks you through the basics and best practices, so you can get started quickly.
Whether you’re starting a new build with Muse Ember 1.1 or just getting started, we can’t wait to see what you build.
[Meta Models Cookbook](https://github.com/meta-models) | [Read the API quickstart](https://dev.meta.ai/docs/quickstart) | [Get started with Muse Code](https://dev.meta.ai/docs/muse-code)
