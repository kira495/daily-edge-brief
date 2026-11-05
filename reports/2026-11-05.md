# Daily Edge Brief — 2026-11-05

## TL;DR

- arXiv:2611.05835v1 Announce Type: new Abstract: Firms using large language models under fixed budgets must decide which model to call and whether to retry a failed task. [LLM]
- In this work, we evaluate a simple inference-time scaling approach based on turn-level best-of-N sampling () for large language model (LLM) agents on complex, long-horizon tasks. [LLM] [Scaling]
- Under stochastic decoding, a single context can elicit many different answers from a language model. [LLM]
- The web cannot tell whether a request comes from a person or from a program. 
- arXiv:2611.05616v1 Announce Type: new Abstract: Training on large datasets motivates selecting which examples receive expensive training computation. 
- arXiv:2611.05729v1 Announce Type: new Abstract: With scalable Laplacian solvers now available, the next frontier is to exploit them more effectively for high-quality hypergraph partitioning. [Security]

## AI Research

### 1. Pathwise-Budgeted LLM Routing: Online Allocation with K-Bit Tail-Cost Learning

**Summary:** arXiv:2611.05835v1 Announce Type: new Abstract: Firms using large language models under fixed budgets must decide which model to call and whether to retry a failed task.

**Why it matters:** Because a call's charge is revealed only after completion, one long response can exhaust the remaining budget and leave later tasks unserved.

**Link:** [https://arxiv.org/abs/2611.05835](https://arxiv.org/abs/2611.05835) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 2. On Turn-Level Best-of-N Sampling for Scaling LLM Agents

**Summary:** In this work, we evaluate a simple inference-time scaling approach based on turn-level best-of-N sampling () for large language model (LLM) agents on complex, long-horizon tasks.

**Why it matters:** We instantiate this using a generator-selector framework with two LLMs; at each turn, a generator model generates $N$ candidate actions and a selector model selects one of them, which is then executed

**Link:** [http://arxiv.org/abs/2611.06868v1](http://arxiv.org/abs/2611.06868v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Scaling`


### 3. Context--Answer Metamodels: Forecasting LLM Activations Before the First Answer Token

**Summary:** Under stochastic decoding, a single context can elicit many different answers from a language model.

**Why it matters:** Characterizing this variation typically requires many expensive autoregressive rollouts, each revealing only one realization.

**Link:** [http://arxiv.org/abs/2611.06837v1](http://arxiv.org/abs/2611.06837v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 4. Clear Human Web: Where a Person Vouches for Every Client

**Summary:** The web cannot tell whether a request comes from a person or from a program.

**Why it matters:** Sites have checked the network address and puzzles in its place, and both have given way: automated traffic exceeds human traffic, and puzzles are solved for pay and by agents.

**Link:** [http://arxiv.org/abs/2611.06286v1](http://arxiv.org/abs/2611.06286v1) | Source: arXiv

**Confidence:** MED


### 5. LACS: Distribution-Sensitive Label-Agnostic Confidence Selection for Dynamic Data Pruning

**Summary:** arXiv:2611.05616v1 Announce Type: new Abstract: Training on large datasets motivates selecting which examples receive expensive training computation.

**Why it matters:** Fixed quotas determine the amount of pruning in advance, while absolute confidence cutoffs depend on the score scale.

**Link:** [https://arxiv.org/abs/2611.05616](https://arxiv.org/abs/2611.05616) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


## Crypto / Web3

### 1. RESHPart: Feedback-Reshaped Spectral Embedding for Hypergraph Partitioning

**Summary:** arXiv:2611.05729v1 Announce Type: new Abstract: With scalable Laplacian solvers now available, the next frontier is to exploit them more effectively for high-quality hypergraph partitioning.

**Why it matters:** In this work, we revisit spectral hypergraph partitioning from the perspective of spectral embedding geometry.

**Link:** [https://arxiv.org/abs/2611.05729](https://arxiv.org/abs/2611.05729) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `Security`


### 2. SenTrojan: Revealing Analog Hardware Trojan Attacks on Sensors

**Summary:** Sensors bridge the physical and digital worlds, making their integrity critical to cyber-physical system security.

**Why it matters:** Existing sensor attacks largely exploit unintended and sensor-specific physical vulnerabilities, limiting their generalizability and motivating a different threat model, i.e., whether an adversary can

**Link:** [http://arxiv.org/abs/2611.06103v1](http://arxiv.org/abs/2611.06103v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `Regulation`


### 3. When Are Two SAE Latents the Same Feature?

**Summary:** arXiv:2611.05655v1 Announce Type: new Abstract: Comparing sparse autoencoders (SAEs) requires connecting feature correspondence, differences between whole dictionaries, and uncertainty from finite evaluation data.

**Why it matters:** We develop a framework that connects these tasks through an energy-weighted optimal-transport plan under a specified similarity geometry.

**Link:** [https://arxiv.org/abs/2611.05655](https://arxiv.org/abs/2611.05655) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `DeFi` `Scaling`


### 4. Overview of the NTCIR-19 SciClaimEval Task: Cross-modal Claim Verification in Scientific Papers

**Summary:** arXiv:2611.06090v1 Announce Type: new Abstract: This paper presents an overview of SciClaimEval, a pilot task at NTCIR-19 on verifying scientific claims against the tables and figures of the papers in which they appear.

**Why it matters:** Our dataset pairs authentic claims from 180 papers in machine learning, natural language processing, and medicine with contrastive versions of their tables and figures, one supporting the claim and on

**Link:** [https://arxiv.org/abs/2611.06090](https://arxiv.org/abs/2611.06090) | Source: cs.CL updates on arXiv.org

**Confidence:** MED


### 5. Adapting Qwen3 to Tajik from 0.6B to 8B: Lower Text Loss Did Not Mean Better Understanding

**Summary:** arXiv:2611.06062v1 Announce Type: new Abstract: Small LoRA adapters trained on Tajik news and books lowered Qwen3's Tajik text loss at every size we tried, from 0.6B to 8B, by 0.60 to 1.45 nats per token, but none of them improved Tajik reading compr

**Why it matters:** On Belebele the 1.7B and 8B adapters left accuracy unchanged and the 4B adapter lowered it by 3.7 points; at 0.6B the score rose by 4.2 points but sits near chance and coincides with a change in which

**Link:** [https://arxiv.org/abs/2611.06062](https://arxiv.org/abs/2611.06062) | Source: cs.CL updates on arXiv.org

**Confidence:** MED


## Markets / Tech / Finance

### 1. AI-Driven SaaS Platform Integration: AI Express for Unified Generative AI Services with Pay-As-You-Go Credit Systems and Scalable Microservice Architecture

**Summary:** arXiv:2611.05389v1 Announce Type: new Abstract: Generative AI is currently fragmented, with separate subscriptions required for text generation, image synthesis, and code assistance, leading to high costs and workflow disruptions.

**Why it matters:** AI Express is a SaaS platform that consolidates these capabilities into a unified pay-as-you-go service.

**Link:** [https://arxiv.org/abs/2611.05389](https://arxiv.org/abs/2611.05389) | Source: cs.CL updates on arXiv.org

**Confidence:** MED


### 2. Navigating Disagreement Among Criteria for Evaluating Explanation Faithfulness

**Summary:** Faithfulness requires that algorithmic explanations accurately reflect the model's behavior.

**Why it matters:** Yet existing operationalizations of faithfulness can disagree about whether the same explanation is faithful, leaving developers and auditors to choose among conflicting evaluations.

**Link:** [http://arxiv.org/abs/2611.06846v1](http://arxiv.org/abs/2611.06846v1) | Source: arXiv

**Confidence:** MED


### 3. Thermally Conditioned Time-Series Forecasting of Grain Growth in Polycrystalline Materials

**Summary:** Grain growth during heat treatment strongly affects the microstructure of polycrystalline materials and, consequently, their mechanical properties.

**Why it matters:** Although numerical methods such as front-tracking or front-capturing simulations can accurately describe grain growth, their high computational cost limits their use for long or non-isothermal thermal

**Link:** [http://arxiv.org/abs/2611.06843v1](http://arxiv.org/abs/2611.06843v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Microstructure`


### 4. Beyond accuracy: what AI assurance needs to establish in public services

**Summary:** Public bodies increasingly rely on AI-produced evidence, including classifications, summaries and assessments.

**Why it matters:** These outputs can inform policy decisions and service delivery, making their reliability a matter of public accountability.

**Link:** [http://arxiv.org/abs/2611.06655v1](http://arxiv.org/abs/2611.06655v1) | Source: arXiv

**Confidence:** MED


### 5. FedSharp: Byzantine Robust Decentralized Federated Learning Under Noisy Channel

**Summary:** arXiv:2611.05546v1 Announce Type: new Abstract: Decentralized federated learning (DFL) eliminates the central aggregation server but remains vulnerable to data heterogeneity, Byzantine attacks, and channel noise.

**Why it matters:** We show that noise accumulates as models propagate across nodes, becoming increasingly significant as the learning rate decays.

**Link:** [https://arxiv.org/abs/2611.05546](https://arxiv.org/abs/2611.05546) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `Security` `Rates`


## Deep Cuts

### 1. When to Ask, When to Answer: Strategic Clarification for Ambiguous Reference Resolution in Dialogue

**Summary:** arXiv:2611.05517v1 Announce Type: new Abstract: For humans, referential disambiguation is a collaborative process involving clarification questions asked when they will meaningfully change the outcome.

**Why it matters:** However, large language models (LLMs) have been shown to be biased toward premature answering, preferring definite single-turn responses over more clarification exchanges.

**Link:** [https://arxiv.org/abs/2611.05517](https://arxiv.org/abs/2611.05517) | Source: cs.CL updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `DeFi`


### 2. Cognitive Bias Signatures in Search-Equipped LLM Agents: A Stage-Resolved Analysis

**Summary:** arXiv:2611.05720v1 Announce Type: new Abstract: Search can help LLM agents correct mistakes, but their starting conditions may shape which evidence they find and use.

**Why it matters:** Drawing on cognitive-bias paradigms, we develop a controlled search harness to examine result order, records of prior work, and initial hypotheses while holding each question and document collection f

**Link:** [https://arxiv.org/abs/2611.05720](https://arxiv.org/abs/2611.05720) | Source: cs.CL updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 3. CounterFactual Retrieval for Evidence-Aware Individual Animal Identification

**Summary:** Automated identification of individual animals is moving from small curated studies toward shared benchmarks and reusable foundation models.

**Why it matters:** This progress is useful, but current evaluation leaves the evidence behind a match unresolved, i.e., high retrieval accuracy does not show whether a model used animal features or identity-correlated s

**Link:** [http://arxiv.org/abs/2611.06864v1](http://arxiv.org/abs/2611.06864v1) | Source: arXiv

**Confidence:** MED


### 4. CompressionBench: How can your coding agents compress LLMs?

**Summary:** Recursive self-improvement requires AI systems to improve the models and infrastructure used by subsequent systems.

**Why it matters:** LLM compression offers a concrete efficiency objective: retain a pretrained model's behavior within a smaller model storage budget.

**Link:** [http://arxiv.org/abs/2611.06858v1](http://arxiv.org/abs/2611.06858v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Scaling`


### 5. Route First, See Later: Enabling Vision Agents to Reason Scientifically by Separating Routing Policy from Action Spaces

**Summary:** Scientific image-analysis workflows require agents to select among diverse capabilities like description, detection, counting, and segmentation.

**Why it matters:** Current multi-tool architectures conflate intent interpretation with visual execution, masking whether a failure arises from flawed reasoning (misrouting) or failed perception (invalid tool execution)

**Link:** [http://arxiv.org/abs/2611.06760v1](http://arxiv.org/abs/2611.06760v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-11-05. Items are ranked by automated relevance scoring; verify before acting.*
