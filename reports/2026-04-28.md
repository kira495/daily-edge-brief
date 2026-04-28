# Daily Edge Brief — 2026-04-28

## TL;DR

- arXiv:2604.23178v1 Announce Type: new Abstract: LLM-as-a-Judge has become the dominant paradigm for evaluating language model outputs, yet LLM judges exhibit systematic biases that compromise evaluation reliability. [LLM]
- arXiv:2604.23210v1 Announce Type: new Abstract: Can large language model agents discover hidden safety objectives through experience alone? [LLM]
- arXiv:2604.22786v1 Announce Type: new Abstract: We present AutoCompress, a transformer compression method motivated by an empirical finding: in small transformers, Layer 0 carries disproportionately high task-critical information, with an NTK-based i 
- arXiv:2604.23351v1 Announce Type: new Abstract: Whether intermediate reasoning is computationally useful or merely explanatory depends on whether chain-of-thought (CoT) tokens contain task-relevant information. [Reasoning]
- Long-context reasoning is a critical capability of large language models (LLMs), enabling applications such as long-document understanding, summarization, and code generation. [LLM] [Reasoning]
- The Rowhammer vulnerability poses an increasing challenge with newer generations of DRAM and aggressive technology scaling. [Security] [DeFi] [Scaling]

## AI Research

### 1. Judging the Judges: A Systematic Evaluation of Bias Mitigation Strategies in LLM-as-a-Judge Pipelines

**Summary:** arXiv:2604.23178v1 Announce Type: new Abstract: LLM-as-a-Judge has become the dominant paradigm for evaluating language model outputs, yet LLM judges exhibit systematic biases that compromise evaluation reliability.

**Why it matters:** We present a comprehensive empirical study comparing nine debiasing strategies across five judge models from four provider families (Google, Anthropic, OpenAI, Meta), three benchmarks (MT-Bench n=400,

**Link:** [https://arxiv.org/abs/2604.23178](https://arxiv.org/abs/2604.23178) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 2. Discovering Agentic Safety Specifications from 1-Bit Danger Signals

**Summary:** arXiv:2604.23210v1 Announce Type: new Abstract: Can large language model agents discover hidden safety objectives through experience alone?

**Why it matters:** We introduce EPO-Safe (Experiential Prompt Optimization for Safe Agents), a framework where an LLM iteratively generates action plans, receives sparse binary danger warnings, and evolves a natural lan

**Link:** [https://arxiv.org/abs/2604.23210](https://arxiv.org/abs/2604.23210) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 3. AutoCompress: Critical Layer Isolation for Efficient Transformer Compression

**Summary:** arXiv:2604.22786v1 Announce Type: new Abstract: We present AutoCompress, a transformer compression method motivated by an empirical finding: in small transformers, Layer 0 carries disproportionately high task-critical information, with an NTK-based i

**Why it matters:** Based on this finding, we propose Critical Layer Isolation (CLI), an architecture that protects Layer 0 at full dimensionality, compresses all intermedi

**Link:** [https://arxiv.org/abs/2604.22786](https://arxiv.org/abs/2604.22786) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 4. When Chain-of-Thought Fails, the Solution Hides in the Hidden States

**Summary:** arXiv:2604.23351v1 Announce Type: new Abstract: Whether intermediate reasoning is computationally useful or merely explanatory depends on whether chain-of-thought (CoT) tokens contain task-relevant information.

**Why it matters:** We present a mechanistic causal analysis of CoT on GSM8K using activation patching: transferring token-level hidden states from a CoT generation to a direct-answer run for the same question, then meas

**Link:** [https://arxiv.org/abs/2604.23351](https://arxiv.org/abs/2604.23351) | Source: cs.CL updates on arXiv.org

**Confidence:** MED | **Tags:** `Reasoning`


### 5. DepthKV: Layer-Dependent KV Cache Pruning for Long-Context LLM Inference

**Summary:** Long-context reasoning is a critical capability of large language models (LLMs), enabling applications such as long-document understanding, summarization, and code generation.

**Why it matters:** However, efficient autoregressive inference relies on the key-value (KV) cache, whose memory footprint grows linearly with sequence length, leading to a major memory bottleneck.

**Link:** [http://arxiv.org/abs/2604.24647v1](http://arxiv.org/abs/2604.24647v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


## Crypto / Web3

### 1. RowHammer Vulnerability Counter (RVC): Redefining RowHammer Detection with Victim-Centric Tracking

**Summary:** The Rowhammer vulnerability poses an increasing challenge with newer generations of DRAM and aggressive technology scaling.

**Why it matters:** Existing mitigation techniques, such as Graphene, Twice, and Hydra, primarily rely on tracking activation counts for each row and issuing refreshes when a row reaches a predefined tracking threshold.

**Link:** [http://arxiv.org/abs/2604.24287v1](http://arxiv.org/abs/2604.24287v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `DeFi` `Scaling`


### 2. AI Hardware, Meta Display, Redefining VR and AR

**Summary:** I finally tried the Meta Ray-Ban Display, and it completely changed how I think about AR and VR.

**Why it matters:** New development in ai hardware, meta display, redefining vr and ar.

**Link:** [https://stratechery.com/2026/ai-hardware-meta-display-redefining-vr-and-ar/](https://stratechery.com/2026/ai-hardware-meta-display-redefining-vr-and-ar/) | Source: Stratechery by Ben Thompson

**Confidence:** MED | **Tags:** `DeFi`


### 3. X-NegoBox: An Explainable Privacy-Budget Negotiation Framework for Secure Peer-to-Peer Energy Data Exchange

**Summary:** The decentralization of modern energy systems is transforming consumers into prosumers who continuously exchange data with aggregators, peers, and market operators.

**Why it matters:** While such data is essential for peer-to-peer trading, demand response, and distributed forecasting, it can reveal sensitive household patterns and introduce privacy risks.

**Link:** [http://arxiv.org/abs/2604.24326v1](http://arxiv.org/abs/2604.24326v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi` `Scaling` `Regulation`


### 4. DeFi United push hits $300M as Consensys and Joseph Lubin contribute 30,000 ETH

**Summary:** The industry-wide effort dubbed DeFi United had raised roughly $235 million worth of Ethereum as of Monday.

**Why it matters:** New development in defi united push hits $300m as consensys and joseph lubin contribute 30,000 eth.

**Link:** [https://www.theblock.co/post/399010/defi-united-push-hits-300m-as-consensys-and-joseph-lubin-contribute-30000-eth?utm_source=rss&utm_medium=rss](https://www.theblock.co/post/399010/defi-united-push-hits-300m-as-consensys-and-joseph-lubin-contribute-30000-eth?utm_source=rss&utm_medium=rss) | Source: The Block

**Confidence:** MED | **Tags:** `DeFi`


### 5. Latest $290M exploit hit DeFi so hard it forced Aave onto Solana as part of rescue efforts

**Summary:** AAVE, the native token of the Aave DeFi platform, is now available on the Solana blockchain network.

**Why it matters:** The move will give Solana users access to one of the largest lending protocols in decentralized finance without leaving the network.

**Link:** [https://cryptoslate.com/latest-290m-exploit-hit-defi-so-hard-it-forced-aave-onto-solana-as-part-of-rescue-efforts/](https://cryptoslate.com/latest-290m-exploit-hit-defi-so-hard-it-forced-aave-onto-solana-as-part-of-rescue-efforts/) | Source: CryptoSlate

**Confidence:** MED | **Tags:** `Security` `DeFi`


## Markets / Tech / Finance

### 1. StackFeat RL: Reinforcement Learning over Iterative Dual Criterion Feature Selection for Stable Biomarker Discovery

**Summary:** arXiv:2604.22892v1 Announce Type: new Abstract: Feature selection in high-dimensional genomic data ($d n$) demands methods that are simultaneously accurate, sparse, and stable.

**Why it matters:** Existing approaches either require manual threshold specification (mRMR, stability selection), produce unstable selections under data perturbation (Lasso, Boruta), or ignore biological structure entir

**Link:** [https://arxiv.org/abs/2604.22892](https://arxiv.org/abs/2604.22892) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 2. Conflict-Aware Harmonized Rotational Gradient for Multiscale Kinetic Regimes

**Summary:** In this paper, we propose a harmonized rotational gradient method, termed HRGrad, for simultaneously tackling multiscale time-dependent kinetic problems with varying small parameters.

**Why it matters:** These parameters exhibit asymptotic transitions from microscopic to macroscopic physics, making it a challenging multi-task problem to solve over all ranges simultaneously.

**Link:** [http://arxiv.org/abs/2604.24745v1](http://arxiv.org/abs/2604.24745v1) | Source: arXiv

**Confidence:** MED


### 3. ML-Guided Primal Heuristics for Mixed Binary Quadratic Programs

**Summary:** arXiv:2604.23053v1 Announce Type: new Abstract: Mixed Binary Quadratic Programs (MBQPs) are an important and complex set of problems in combinatorial optimization.

**Why it matters:** As solving large-scale combinatorial optimization problems is challenging, primal heuristics have been developed to quickly identify high-quality solutions within a short amount of time.

**Link:** [https://arxiv.org/abs/2604.23053](https://arxiv.org/abs/2604.23053) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 4. Case-Specific Rubrics for Clinical AI Evaluation: Methodology, Validation, and LLM-Clinician Agreement Across 823 Encounters

**Summary:** Objective.

**Why it matters:** Clinical AI documentation systems require evaluation methodologies that are clinically valid, economically viable, and sensitive to iterative changes.

**Link:** [http://arxiv.org/abs/2604.24710v1](http://arxiv.org/abs/2604.24710v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 5. Towards Lawful Autonomous Driving: Deriving Scenario-Aware Driving Requirements from Traffic Laws and Regulations

**Summary:** Driving in compliance with traffic laws and regulations is a basic requirement for human drivers, yet autonomous vehicles (AVs) can violate these requirements in diverse real-world scenarios.

**Why it matters:** To encode law compliance into AV systems, conventional approaches use formal logic languages to explicitly specify behavioral constraints, but this process is labor-intensive, hard to scale, and costl

**Link:** [http://arxiv.org/abs/2604.24562v1](http://arxiv.org/abs/2604.24562v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


## Deep Cuts

### 1. Learning to Route Queries to Heads for Attention-based Re-ranking with Large Language Models

**Summary:** Large Language Models (LLMs) have recently been explored as fine-grained zero-shot re-rankers by leveraging attention signals to estimate document relevance.

**Why it matters:** However, existing methods either aggregate attention signals across all heads or rely on a statically selected subset identified by heuristic rules.

**Link:** [http://arxiv.org/abs/2604.24608v1](http://arxiv.org/abs/2604.24608v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 2. GAMMAF: A Common Framework for Graph-Based Anomaly Monitoring Benchmarking in LLM Multi-Agent Systems

**Summary:** The rapid integration of Large Language Models (LLMs) into Multi-Agent Systems (MAS) has significantly enhanced their collaborative problem-solving capabilities, but it has also expanded their attack surfaces, exposing them to vulnerabilities such as

**Why it matters:** While emerging graph-based anomaly detection methods show promise in protecting these networks, the field currently lacks a standardized, reproducible environment to train these models and

**Link:** [http://arxiv.org/abs/2604.24477v1](http://arxiv.org/abs/2604.24477v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `DeFi`


### 3. PExA: Parallel Exploration Agent for Complex Text-to-SQL

**Summary:** arXiv:2604.22934v1 Announce Type: new Abstract: LLM-based agents for text-to-SQL often struggle with latency-performance trade-off, where performance improvements come at the cost of latency or vice versa.

**Why it matters:** We reformulate text-to-SQL generation within the lens of software test coverage where the original query is prepared with a suite of test cases with simpler, atomic SQLs that are executed in parallel 

**Link:** [https://arxiv.org/abs/2604.22934](https://arxiv.org/abs/2604.22934) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 4. Don't Make the LLM Read the Graph: Make the Graph Think

**Summary:** arXiv:2604.23057v1 Announce Type: new Abstract: We investigate whether explicit belief graphs improve LLM performance in cooperative multi-agent reasoning.

**Why it matters:** Through 3,000+ controlled trials across four LLM families in the cooperative card game Hanabi, we establish four findings.

**Link:** [https://arxiv.org/abs/2604.23057](https://arxiv.org/abs/2604.23057) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 5. From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents

**Summary:** arXiv:2604.23194v1 Announce Type: new Abstract: Large language model-based agents have recently emerged as powerful approaches for solving dynamic and multi-step tasks.

**Why it matters:** Most existing agents employ planning mechanisms to guide long-term actions in dynamic environments.

**Link:** [https://arxiv.org/abs/2604.23194](https://arxiv.org/abs/2604.23194) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-04-28. Items are ranked by automated relevance scoring; verify before acting.*
