---
title: Gemini 4 Carbon is now available
id: gemini-4-carbon-is-now-available
tags:
- plan-allowance-model-evidence-e73309
- google-gemini
created: '2026-12-02T15:13:02.898274Z'
updated: '2026-12-02T16:36:00.600823Z'
source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
source_domain: blog.google
fetched_at: '2026-12-02T15:13:02.739094Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Google blog 2026-11-10: Carbon rolling out to all AI Ultra subscribers in
  Antigravity, Gemini app, AI Mode; API intro price $2/$10 per M tokens. No plan allowance
  numbers.'
---

*Suggested by [[google-rolls-out-gemini-4-carbon-to-ai-ultra-subscribers]] — cited as primary Google announcement*

blog.google uses cookies from Google to deliver and enhance the quality of its services and to analyze traffic. [Learn more](https://policies.google.com/technologies/cookies?hl=en)
OK, got it
# Gemini 4 Carbon is now available
Nov 10, 2026
|
13 min read
  * [ x.com ](https://twitter.com/intent/tweet?text=Gemini%204%20Carbon%20is%20now%20available%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
  * [ Facebook ](https://www.facebook.com/sharer/sharer.php?caption=Gemini%204%20Carbon%20is%20now%20available&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
  * [ LinkedIn ](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/&title=Gemini%204%20Carbon%20is%20now%20available)
  * Copy link


Developers, enterprises, scientists, and consumers can now try our latest frontier model. 
[ Koray Kavukcuoglu SVP, Google DeepMind and Chief AI Architect, Google ](https://blog.google/authors/koray-kavukcuoglu/)
Share 
  * [ x.com ](https://twitter.com/intent/tweet?text=Gemini%204%20Carbon%20is%20now%20available%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
  * [ Facebook ](https://www.facebook.com/sharer/sharer.php?caption=Gemini%204%20Carbon%20is%20now%20available&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
  * [ LinkedIn ](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/&title=Gemini%204%20Carbon%20is%20now%20available)
  * Copy link


In this article
Today, we’re making Gemini 4 Carbon available to developers, enterprises, scientists, and consumers. Carbon is our strongest model with frontier performance in cybersecurity capabilities and long-horizon agentic workflows across complex knowledge work, software engineering, and scientific reasoning.
[Two weeks ago](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/), we released Carbon to a set of cybersecurity defenders via our [Fairwind Program](https://deepmind.google/fairwind-program/). Following our recent launch of [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/), Carbon pushes the frontier even further. Argon remains the ideal choice for the majority of software engineering and knowledge work, while Carbon is built for tasks that test the limits of a model’s intelligence like complex, multi-step coding and debugging and open-ended scientific research and discovery — using more tokens than Argon to explore thoroughly, reason deeply, and run extended verification loops.
Across independent benchmarks designed to test model performance in real workflows, Carbon pairs frontier accuracy with practical production economics. It ranks #1 on [CursorBench 4.0](https://cursor.com/cursorbench), [Perplexity’s WANDR](https://www.perplexity.ai/hub/blog/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep), and [Zapier’s AutomationBench](https://zapier.com/benchmarks) at more than 2X lower cost per task compared to the next best external model.
To put Carbon’s capabilities to work on larger and complex projects, we’re [previewing](http://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) `/swarm` in Google Antigravity, turning a single prompt into a coordinated team of agents you can track in real time. Developers can assign Carbon to roles that demand the deepest reasoning, like architectural design, coordination, and auditing, while pairing it with faster, lighter models across parallel isolated workspaces and adversarial verifiers that test every change.
Gemini 4 Carbon is available via the API in [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon) and [Gemini for business](https://cloud.google.com/gemini-enterprise) for all paying developers and enterprises, at the same [introductory price](https://aistudio.google.com/docs/pricing) [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/#footnote-1) as Gemini 4 Argon ($2 per million input tokens and $10 per million output tokens). It is also rolling out to all [Google AI Ultra subscribers](https://one.google.com/about/google-ai-plans) in [Google Antigravity](https://antigravity.google/), the [Gemini app](http://gemini.google.com/), and [AI Mode in Search](http://aimode.google/).
## Higher-precision knowledge work, artifact generation, and data analysis
Across legal, finance, and enterprise operations, Gemini 4 Carbon combines frontier visual understanding, reasoning, and exhaustive retrieval to synthesize grounded insights across large sets of dense documents and data. It follows strict schemas and formatting to generate polished and precise spreadsheets, presentations, and reports.
Existing benchmarks don’t adequately capture how agents reason natively over dense files with charts, images, blueprints, schematics, and tables, so we partnered with Artificial Analysis to launch the new [Multimodal Knowledge Agent](https://artificialanalysis.ai/evaluations/mka) (MKA) benchmark that tests a model’s multimodal performance in agentic workflows. Carbon ranks #2 while being more than 6X lower in average cost per task compared to the top performing model.
00:00
Using Google Antigravity’s new /swarm feature, a team of Gemini 4 Carbon agents turned historical photos and engineering plates into an interactive Three.js 3D exhibition of the Eiffel Tower's 1887–1889 construction from a single prompt.
00:00
With seven public City Council planning PDFs (206 extracted engineering drawing views) and a single prompt, a multi-agent Carbon team using Google Antigravity’s /swarm feature built an interactive 906K-triangle Three.js reconstruction of Google’s Platform 37 office across 10 overnight loops.
00:00
In Google Antigravity, Gemini 4 Carbon built an interactive multiscale textile visualizer based on an academic paper, modeling a virtual-fiber finite element framework with interactive 3D yarn meshes, 110-fiber polar tracking, and dynamic stress-strain curves with minimal prompting.
In pre-release evaluations, Carbon matched the performance of the best model tested on deep financial research on Hebbia’s E2E Financial Agentic evaluation, and ranked at the top out of 23 frontier model configurations on Balyasny Asset Management’s General Financial Intelligence benchmark, spanning legal expertise, agentic tool use and execution, coding and data engineering, and perception and context understanding.
> Gemini 4 Carbon is the strongest model we’ve evaluated for deep financial research, building cleaner, better-structured Excel models and producing sharper PowerPoint decks. It is a real step forward for diligence workflows.
By Shanks Salwan Lead Applied AI Engineer, Hebbia
> Our benchmark is designed to look beyond general capability and evaluate the work financial teams actually do. Carbon stood out on tasks involving complex context and structured deliverables, especially charts, code, and tables.
By Audrey Liu Senior AI Engineer, Balyasny Asset Management
> Gemini 4 Carbon goes beyond research. It finds the call summary, the buried email or the exact pipeline figure across workplace data, then turns it into targeted analysis and next steps. In our evaluations, it led every frontier model we tested on task completion, and we're excited to bring it to Glean customers tackling complex, multi-step work.
By Thai Tran AI Product Lead, Glean
## Improved agentic coding, full stack development, and 3D and UI design
Carbon performs exceptionally well on engineering tasks that require multi-agent collaboration like multi-package migrations, cross-subsystem root-cause investigations, and complex architectural redesigns. For web app development, it runs build-and-verify loops, recovers from errors, and checks both its code and the rendered UI to produce complete, working applications. Stronger visual design, spatial reasoning, and attention to environmental detail also carry over to 3D game development and creative coding.
> When we struggled to get our app looking consistent with an existing UI framework, we gave Carbon a list of requirements before closing our day. Overnight, Carbon had built a new Rust UI library from scratch and rewritten our OpenCode desktop app with working demos. It’s an incredibly brainy model and now a preferred planning model for our hardest tasks.
By Kit Langton Software Engineer, OpenCode
> Gemini 4 Carbon is by far the best frontier model for difficult cloth simulation. Its understanding of 3D, physics, and difficult (subtle) scientific decisions really make this model reliable. We spent 6 days working with it with minimal steering and it improved an existing, well tuned, soft body simulation in both speed and fidelity.
By Andrew Carr Chief Scientist and Co-Founder, Cartwheel
> Gemini 4 Carbon treats legacy software contracts with absolute respect. Across 16 real bug fixes in our 14,000-test codebase, Carbon achieved a 94% resolution rate with zero regressions.
By Baki Celtik AI Engineer, HubX
> Our game characters must listen, follow world rules, and execute multi-step plans in real time. In testing, Carbon excelled at this. It accurately followed complex player requests and held firm world boundaries, explaining why impossible actions were disallowed. That kind of judgment makes characters feel truly alive.
By Brian Tanner Co-Founder & CEO, Artificial Agency
> In our testing, Gemini 4 Carbon grounded its analysis in source content, adjusted its conclusions as evidence changed, and delivered clear recommendations in completed reviews. These capabilities are particularly valuable in highly regulated environments where decisions depend on the careful review of complex information. For example, Carbon scored 100% on public sector tasks, reinforcing our confidence in its ability to deliver accurate recommendations.
By Yashodha Bhavnani VP of AI Products, Box
00:00
Using Google Antigravity’s /swarm feature, Carbon built an open-world 3D game where you explore Google’s Mountain View campus as a pelican riding a GBike — coordinating subagents to model 3D assets in Blender from Omni and Nano Banana references, build the browser game in Three.js with WebGL shaders, and pair procedural Web Audio sound effects with Lyria music. Try the [live app](https://aistudio.google.com/apps/bundled/pelican-campus-quest).
00:00
Paired with improved front end taste and motion design skills in Google Antigravity, Carbon reimagined the Google Merchandise Store in two prompts, proposing five art direction concepts and generating all-new product imagery with Nano Banana 2.1. Try the [live app](https://aistudio.google.com/apps/bundled/gemini-supply) and Gemini [front end design skill](https://github.com/google-gemini/demolab).
00:00
Starting from a video reference generated with Gemini Omni in Google Antigravity, built a cinematic multi-shot underwater Atlantis scene. The pipeline modeled procedural ruins, volumetric caustic lighting, and water simulation in Blender before converting the full environment to Three.js for real-time browser rendering.
00:00
Using a multi-agent loop in Google Antigravity, Carbon reconstructed a playable c. 1780 Stein-Schule fortepiano with 61-key escapement physics from CAD drawings and X-ray radiographs and placed it in a 3D model of the Royal Conservatory of Music's Koerner Hall in Toronto with seat-specific spatial acoustics. Try the [live app](https://aistudio.google.com/apps/bundled/koerner-hall).
## Frontier cybersecurity capabilities
Gemini 4 Carbon for cyber delivers our strongest cybersecurity capabilities to date, giving security teams the end-to-end intelligence they need in protecting critical software. When accessed through the Fairwind Program, Carbon leads on key benchmarks across finding (SEC-bench Pro), exploiting (ExploitGym), and patching (CWE-bench v1) vulnerabilities: inspecting software, tracing how flaws can be chained together across systems, and generating verified root-cause patches.
Early testers inside and outside of Google are already seeing strong results with Carbon for cyber in practice.
  * [In Project Fortify](https://cloud.google.com/transform/how-google-does-it-using-agents-help-find-track-and-fix-vulnerabilities), Google’s autonomous system spanning scanning, triage, and remediation, Carbon hit 100% recall on scanning and 95% precision on triage, on our internal benchmark. On Open Source code repository testing we see an over 25% relative improvement on Argon's already strong recall rate, surfacing previously undetected, real-world logic flaws. Bringing these gains across Google, one of the world’s largest users of open-source software, helps secure both our own systems and the broader ecosystem.
  * Google’s Cloud Vulnerability Research (CVR) team recently used Carbon to prove that two bugs in a popular open-source software were in fact exploitable vulnerabilities, comparable in severity to the recent [PHP2Shell exploit](https://www.wiz.io/blog/php2shell-php-rce). By using Carbon to build a proof of concept, CVR helped maintainers re-classify the bug as critical and swiftly issue a patch. Details will be shared after the responsible disclosure process completes.
  * As part of Wiz’s[ Scan for Good](https://www.wiz.io/blog/scan-for-good-critical-ai-exposures) program, the team used Carbon to assess vulnerabilities in public digital infrastructure. For example, when scanning two major SaaS providers, the model uncovered 0-day vulnerabilities in under two hours compressing weeks of vulnerability research to a single afternoon. The team partnered with the impacted organizations to remediate in record time, helping to mitigate potential impact on tens of thousands of companies.


> In a controlled evaluation of kernel driver vulnerability research, every model we tested found the same core memory-corruption bugs. Carbon for cyber went further, it understood the driver’s constraints, separated the findings that hold up from those that don’t, and uncovered four additional verified vulnerabilities. That is the difference between a finding and an actionable result.
By Chris Corde Chief Product Officer, Sentinel One
> Incorporating deep reasoning models like Carbon for cyber allows defenders to evaluate complex codebases and determine whether vulnerabilities are genuinely exploitable. Our early testing showed a level of precision by Carbon that could allow engineers to move past the noise and focus where human judgment creates the greatest leverage.
By John White Dir. of Advanced Security Initiatives Group, Cisco
> Gemini 4 Carbon for cyber is among the highest-scoring models we have ever tested, and across our evaluations it gets there in half the steps of its predecessor. One standout: an exploit that chains multiple hard-to-exploit vulnerabilities into a forged administrator session. Most models we've tested have never completed it. Carbon solved it consistently. This model is a step change for Gemini and a critical tool in the defender's arsenal.
By David Slater Founder & Chief Architect, Armadin
> Carbon for cyber impressed us right away. Its ability to methodically and systematically catalog large, diverse codebases and generate deep attack chains is best in class. The model's performance even at deep context windows stood out immediately in Chainguard Harness. We'll be integrating it even deeper into our autonomous vulnerability discovery and remediation systems.
By Dan Lorenc Founder and CEO, Chainguard
> In early testing, Gemini 4 Carbon for cyber performed well in detecting complex software weaknesses, maintaining the quality of its findings at a highly competitive cost per validated finding compared to other models we tested.
By Carl Windsor CISO, Fortinet
## Stronger scientific and mathematical reasoning
Gemini 4 Carbon shows strongly improved performance in reasoning across physics, math, and life sciences, synthesizing experimental data, testing hypotheses, and reasoning through multi-step domain problems. For drug toxicity research company Axiom Bio, Carbon is now the leading model in performance for translational science, finding novel mechanisms of toxicity they hadn’t found previously. Axiom is now moving their production scientific analyses and agents to both Carbon and Argon to unlock the creation of safer drugs.
Researchers across Google have been using Carbon in Google Antigravity to accelerate their work:
  * **Code verification:** Researchers built a new agentic framework for formal verification called AlphaProof Code and put it to work on a major security challenge:[ mathematically proving the actual code underlying the cryptographic protocol of Signal](https://deepmind.google/blog/introducing-alphaproof-code). Using Carbon alongside other models, our researchers translated security goals to mathematical theorems. AlphaProof Code agents then used Carbon to generate millions of lines of code in Lean, a computer language for writing mathematical proofs, helping them prove key security properties in weeks — a task that historically takes expert teams years. The result indicates Carbon’s potential to unlock scalable formal verification, long considered a gold-standard approach to building secure software.
  * **Enzyme assay development** : Provided with only lab notebooks and raw data, Carbon went beyond standard analysis to surface hard-to-interpret data anomalies, which it used to diagnose subtle wet lab experimental artifacts such as incomplete automated mixing in deep wells, leading to substantially improved reproducibility. Moreover Carbon improved methods to deconvolute chromatography peaks and caught trace sample carryover in research instruments, significantly accelerating the development of new assays and tightening the feedback loop between computation and the bench.
  * **Protein structure prediction:** Structure prediction models like AlphaFold 3 use Multiple Sequence Alignments (MSAs) of evolutionary relatives to help infer how amino acid chains fold. As a result they often struggle on understudied, viral, microbial, and eukaryotic proteins that have very few matches in standard databases. Working in a multi-agent setup, our researchers used Gemini 4 Carbon to autonomously discover remote homologs across petabase-scale unannotated sequence archives, environmental and viral sequence catalogs, and 3D structure databases. For example, across 7 low-homolog protein families from the CASP17 blind test set, Carbon increased the number of homologs retrieved by 40-fold on average, greatly increasing the information available to structure prediction models without need for retraining. While broader benchmarking is still underway, addressing this upstream search bottleneck potentially offers a promising path toward modeling hard-to-characterize regions of the proteome.


Four weeks ago, we opened applications to give 10,000 scientists access to Argon in Google Antigravity free of charge for six months to accelerate the pace of their research, and we’ve onboarded thousands of scientists already. Today, we’re expanding access to Carbon for current and future participants, and going forward, the program will continue providing access to our latest frontier models as they become available. [Applications remain open](https://forms.gle/WvmBbPvRbpKG1BPn9) and onboarding continues on a weekly rolling basis, subject to eligibility, capacity, and selection.
## Progress in model safety and security
With each new model release, we continue to strengthen our safety and security mitigations, agentic misuse prevention, model alignment, and harm reduction proportionately with model capability.
Because Gemini 4 Carbon introduces stronger cyber capabilities we build on Argon’s [strong safety and security stack](https://blog.google/innovation-and-ai/technology/safety-security/gemini-4-model-safety-security/) to fortify robustness to misuse and prompt injection.
  * **Mitigating frontier safety misuse risks:** We’ve strengthened our misuse safeguards to help ensure stronger defensive reasoning does not translate into offensive risk. In simulated cyberattack testing environments seeded with ExploitBench and CyScenarioBench, Carbon blocked 99% of attack trajectories from our adaptive red-teaming agent that can iteratively revisit its attack plans after each block. The Carbon safeguards lowered the per-attempt breach rate to just 0.8% (down from 3.1% on Argon). Our safeguards also lowered the automated cyberattack query success rate to 2.17% in Gray Swan’s testing, compared to 9.86% on Argon. And external testing by Trajectory Labs found zero new universal jailbreaks across 132 hours and over 13,000 requests.
  * **Promoting safe and aligned model interactions:** When we announced Carbon, we showed significant improvements in alignment as measured by our monitor flag rates across the model’s lifecycle, as well as reductions in data fabrication. New results show that on our 375-task agentic honesty benchmark, it passed 92% of tasks (compared to 70% for Argon) — declining to fill in missing experimental data 98% of the time and flagging methodological flaws 68% of the time.


  * **Protecting users from indirect prompt injection attacks:** Two weeks ago, we shared that Carbon achieved a 0% prompt injection attack success rate on the Gray Swan IPI benchmark — marking the first time that milestone has been reached. At the same time, we know that prompt injection robustness remains an area for continued improvement. Our advanced automated red teaming continues to push the limits here and has shown that models could be further improved against sophisticated attacks in some distributions. It provides the data for us to continuously advance our models’ security to the next frontier.


For more details, read the full [Gemini 4 Carbon Safety and Security report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf).
## Getting started with Gemini 4 Carbon
Starting today, Carbon joins Argon in our family of frontier models across our products:
  * **For developers:** Build with the Gemini API paid tier in [AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon) and [Android Studio](https://developer.android.com/studio), and if you’re a Google AI Ultra subscriber, you can try it in [Google Antigravity](https://antigravity.google/) and AI Studio.
  * **For enterprises:** Try it in [Gemini for business](https://cloud.google.com/gemini-enterprise) via the API or model drop down, Google Antigravity, or CodeMender.
  * **For everyday users:** Try Carbon starting today in the [Gemini app](http://gemini.google.com) and [AI Mode in Search](http://aimode.google/) if you’re a Google AI Ultra subscriber.
  * **For scientists & researchers:** [Apply](https://forms.gle/WvmBbPvRbpKG1BPn9) for a chance to get access to both Argon and Carbon via Google Antigravity’s highest usage tier free of charge for 6 months (onboarded on a rolling basis), subject to eligibility, capacity, and selection.
  * **For cybersecurity defenders:** Apply to join the [Fairwind Program](https://deepmind.google/fairwind-program/) to get access to Carbon for cyber on a rolling basis.


See the [model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf) to learn more about Gemini 4 Carbon and to start building with it, explore our updated Gemini 4 [developer guide](https://aistudio.google.com/learn/gemini-4-carbon-developer-guide) and [documentation](https://aistudio.google.com/docs/whats-new-gemini-4-carbon) for best practices on migrating workflows to the model.
Posted in:
Read more
More Information
_After the introductory period expires on November 30, 2026, the price of $4 per 1M input tokens and $20 per 1M output tokens will apply. Applies to the Carbon model intended for public access only._
Collapse
##  About the Author 
Koray is one of the world's foremost experts in artificial intelligence. As the SVP of Google DeepMind, he leads the development of Google DeepMind’s state-of-the art generative AI models and their integration into Google’s products at scale. Prior to his current role, he was VP of Research at Google DeepMind, where he founded the deep learning team and his team pioneered major research breakthroughs such as DQN (Deep Q-Network) and WaveNet. 
[ Read more from Koray Kavukcuoglu  ](https://blog.google/authors/koray-kavukcuoglu/)
##  Related stories 
[ Developer tools  How agents are reshaping software engineering  By Lindsay Schneider  ](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
[ Gemini models  See what 5 builders are making with Gemini 4 Neon  By Zahra Thompson  ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-neon-builders/)
[ Gemini models  See what 6 builders are making with Gemini 4 Hydrogen  By Molly McHugh-Johnson  ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-hydrogen-builders/)
[ Gemini models  Introducing Gemini 4 Neon  By Koray Kavukcuoglu  ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
[ Google DeepMind  Genie 4 is now available  By Diego Rivas & Pavan Kumar  ](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/)
[ Search  Google Search gets a major upgrade with Gemini 4 Hydrogen  By Robby Stein  ](https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/)
##  Get the latest news from Google in your inbox 
Sign up for our newsletters with product updates, event information, special offers, and more. 
Done. Just one step more.
Check your inbox to confirm your subscription. 
You can also subscribe with a different email address. 
Your information will be used in accordance with [Google's privacy policy.](https://policies.google.com/privacy) You may opt out at any time. 
