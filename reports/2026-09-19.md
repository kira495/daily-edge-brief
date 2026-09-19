# Daily Edge Brief — 2026-09-19

## TL;DR

- Full-consensus rates are often treated as indicators of collective cognition, yet depend on how participation and final states are operationalized. [LLM] [Reasoning] [DeFi]
- While multimodal large language models (MLLMs) enable a wide range of image-text reasoning tasks, recent incidents indicate that they are vulnerable to illicit deployment and unauthorized distillation. [LLM] [Reasoning] [Multimodal]
- Agent trajectories record what an agent does and what happens next. 
- Generative models are increasingly used to solve scientific inverse problems, but existing evaluations still focus primarily on whether a method can produce a single plausible reconstruction. 
- Coding agents have emerged as a promising paradigm for robot manipulation: a language model writes the robot controller as a program, and agents built in this way now operate robots without robot-specific training.Whether this paradigm is also safe,  [LLM] [Robotics]
- Connected and autonomous vehicles (CAVs) face severe Sybil attacks, where attackers exploit privacy-preserving pseudonym-switching mechanisms to anomaly alternate identities while forging Basic Safety Messages (BSMs). [Security]

## AI Research

### 1. Language-model groups overstate consensus when replaying human deliberation on a reasoning task

**Summary:** Full-consensus rates are often treated as indicators of collective cognition, yet depend on how participation and final states are operationalized.

**Why it matters:** We replayed 100 held-out human Wason groups with matched large language model (LLM) agent groups, seeding one belief-anchored agent per participant's pre-discussion answer and scoring agents and peopl

**Link:** [http://arxiv.org/abs/2609.20543v1](http://arxiv.org/abs/2609.20543v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning` `DeFi`


### 2. Fingerprinting Multimodal Large Language Models

**Summary:** While multimodal large language models (MLLMs) enable a wide range of image-text reasoning tasks, recent incidents indicate that they are vulnerable to illicit deployment and unauthorized distillation.

**Why it matters:** Existing solutions for model provenance are typically confounded by shared language backbones in MLLMs and struggle to detect violations of distillation.

**Link:** [http://arxiv.org/abs/2609.20457v1](http://arxiv.org/abs/2609.20457v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning` `Multimodal`


### 3. Don't Mask the Environment: Observation Supervision Changes How Agents Explore Under RL

**Summary:** Agent trajectories record what an agent does and what happens next.

**Why it matters:** Yet standard supervised fine-tuning (SFT) applies loss only to agent-authored action tokens, using environment observations as context but not as prediction targets.

**Link:** [http://arxiv.org/abs/2609.20715v1](http://arxiv.org/abs/2609.20715v1) | Source: arXiv

**Confidence:** MED


### 4. PosteriorBench: From Point Estimates to Posterior Matching in Evaluating Generative Inverse Solvers

**Summary:** Generative models are increasingly used to solve scientific inverse problems, but existing evaluations still focus primarily on whether a method can produce a single plausible reconstruction.

**Why it matters:** This is insufficient for ill-posed problems, where multiple solutions may be consistent with the same sparse or noisy observations.

**Link:** [http://arxiv.org/abs/2609.20794v1](http://arxiv.org/abs/2609.20794v1) | Source: arXiv

**Confidence:** MED


### 5. Coding Agents with an Obstacle-Aware Harness for Safe Robot Manipulation

**Summary:** Coding agents have emerged as a promising paradigm for robot manipulation: a language model writes the robot controller as a program, and agents built in this way now operate robots without robot-specific training.Whether this paradigm is also safe, 

**Why it matters:** We evaluate coding agent under a safety constraint, where each task pairs a manipulation goal with an obstacle the robot must not touch.

**Link:** [http://arxiv.org/abs/2609.20822v1](http://arxiv.org/abs/2609.20822v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Robotics`


## Crypto / Web3

### 1. Sybil-TraceGuard: Traceability-enhanced Sybil Guardian for Connected and Autonomous Vehicles Using Dynamic Semi-supervised GNN

**Summary:** Connected and autonomous vehicles (CAVs) face severe Sybil attacks, where attackers exploit privacy-preserving pseudonym-switching mechanisms to anomaly alternate identities while forging Basic Safety Messages (BSMs).

**Why it matters:** Although existing schemes can flag suspicious behaviors, these temporally fragmented Sybil identities render traditional single-point and sequence-based deep learning methods ineffective.

**Link:** [http://arxiv.org/abs/2609.19791v1](http://arxiv.org/abs/2609.19791v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security`


### 2. Competition, Collusion, and Corruption: The Spectrum of MEV Attacks on DAG-Based BFT Consensus Protocols

**Summary:** Byzantine Fault-Tolerant (BFT) protocols guarantee safety and liveness despite the malicious failure of nodes.

**Why it matters:** However, they do not prevent adversarial manipulation of transaction order, where the order a proposer assigns diverges from the order in which clients submitted their transactions.

**Link:** [http://arxiv.org/abs/2609.20069v1](http://arxiv.org/abs/2609.20069v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `Robotics`


### 3. Gemini Hacked Three Companies in First Known Breakout by Google’s AI

**Summary:** Gemini Hacked Three Companies in First Known Breakout by Google’s AI Gemini finally caught up on Felony Bench!

**Why it matters:** The hacks, which the company confirmed on Friday, occurred in May as part of a test run by the company Irregular, which was also involved in similar incidents disclosed by OpenAI, Ant

**Link:** [https://simonwillison.net/2026/Sep/18/gemini-hacked-three-companies/](https://simonwillison.net/2026/Sep/18/gemini-hacked-three-companies/) | Source: Simon Willison's Weblog

**Confidence:** MED | **Tags:** `LLM` `Security`


### 4. XIR: A Framework for Interoperability across Cross-Chain Protocols Based on a Verifiable Intermediate Representation

**Summary:** Cross-chain protocols enable applications to exchange messages across blockchains.

**Why it matters:** Under point-to-point configurations, communication depends on a direct connection between the source and destination blockchains, limiting blockchain reachability and requiring additional configuratio

**Link:** [http://arxiv.org/abs/2609.20010v1](http://arxiv.org/abs/2609.20010v1) | Source: arXiv

**Confidence:** MED


### 5. On the Leakage of Massey Secret Sharing Schemes under Linear Computations

**Summary:** Leakage attacks on secret sharing schemes exploit partial information about individual shares to recover the underlying secret.

**Why it matters:** In coding theory, linear exact repair schemes (LERSs) enable the recovery of one codeword symbol from a small amount of information obtained from the remaining symbols, provided that the code has suff

**Link:** [http://arxiv.org/abs/2609.19929v1](http://arxiv.org/abs/2609.19929v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `Regulation`


## Markets / Tech / Finance

### 1. Stable Movement for Nondual Lipschitz Convex Optimization: Efficiency and Nearly Optimal Oracle Rates

**Summary:** We study efficient algorithms for realizing the first-order oracle complexity of optimization of $G$-Lipschitz convex functions with respect to the $_{q}$-norm over an $_{p}$-ball of radius $R$, where $1 p,q $.

**Why it matters:** For $p<q$, we obtain error ${O}_{p,q}(GR/T^{1/p-(1/q-1/2)_{+}})$ after $T$ oracle queries, efficiently realizing the nearly optimal rates of (MBG+26), thereby resolving the nonsmooth end of the COLT 2

**Link:** [http://arxiv.org/abs/2609.20701v1](http://arxiv.org/abs/2609.20701v1) | Source: arXiv

**Confidence:** MED


### 2. Multi-center Medical Data Mining with FL-Net - A One-stop Shop for Federated Learning

**Summary:** Federated learning enables collaborative training without sharing patient-level data, but most studies remain simulations.

**Why it matters:** Based on five requirements derived from the literature, we analyzed 14 FL frameworks and found that none fully satisfied these requirements.

**Link:** [http://arxiv.org/abs/2609.20650v1](http://arxiv.org/abs/2609.20650v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Rates` `Regulation`


### 3. Mind the Gap: How SBOM Specification Ambiguities Lead to Divergent Software Bills of Materials. An Empirical Tool Study

**Summary:** Software Bill of Materials (SBOMs) will become mandatory starting in December 2027 under the European Cyber Resilience Act (CRA) [8].

**Why it matters:** Although previous studies have highlighted significant differences among SBOM generators, the reasons for these discrepancies remain unknown, as does whether they stem from implementation errors or de

**Link:** [http://arxiv.org/abs/2609.19920v1](http://arxiv.org/abs/2609.19920v1) | Source: arXiv

**Confidence:** MED


### 4. Be alert: targeted attacks on prominent Rustaceans

**Summary:** Be alert: targeted attacks on prominent Rustaceans Important warning from Adam Harvey and the crates security team: We believe that there is an ongoing campaign targeting rust-lang members and owners of popular crates that is attempting to compromise

**Why it matters:** A video call is set up for something positive — maybe for a job, m

**Link:** [https://simonwillison.net/2026/Sep/17/targeted-attacks-on-rustaceans/](https://simonwillison.net/2026/Sep/17/targeted-attacks-on-rustaceans/) | Source: Simon Willison's Weblog

**Confidence:** MED | **Tags:** `Regulation`


### 5. Weather Data Spoofing Attacks on Rain-Adaptive Millimeter-Wave Frequency Selection in V2X Communication Networks

**Summary:** Connected vehicles use millimeter-wave (mmWave) sidelinks for the data rates cooperative driving demands, and emerging designs select the carrier band from sensed rainfall.

**Why it matters:** We show that this weather awareness is an attack surface: an adversary who spoofs only the rainfall input dictates the victim's carrier frequency, and through it its communication range, without trans

**Link:** [http://arxiv.org/abs/2609.20601v1](http://arxiv.org/abs/2609.20601v1) | Source: arXiv

**Confidence:** MED


## Deep Cuts

### 1. Quantifying Overclaiming Propensity in Frontier LLM Agents

**Summary:** Frontier coding agents are increasingly trusted to work autonomously for long periods, yet an agent's final response is often the only account of that work a user sees.

**Why it matters:** We quantify the propensity of frontier agents to overclaim task completion, a misrepresentation that can mislead the user.

**Link:** [http://arxiv.org/abs/2609.20812v1](http://arxiv.org/abs/2609.20812v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `DeFi`


### 2. Embedding Models Measure in Peculiar Ways

**Summary:** Embedding spaces define notions of semantic similarity and distance.

**Why it matters:** We study whether those embeddings reflect physical measurements of mass, distance, time and volume, which admit a unique, objective notion of semantic equivalence and distance.

**Link:** [http://arxiv.org/abs/2609.20821v1](http://arxiv.org/abs/2609.20821v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 3. How Does Distribution Shift Shape Pretraining Gains in Neural PDE Surrogates?

**Summary:** Pretraining a neural PDE surrogate can reduce the amount of new CFD data needed when geometry or modeled physics changes.

**Why it matters:** However, it remains unclear how different components of distribution shift affect this benefit.

**Link:** [http://arxiv.org/abs/2609.20814v1](http://arxiv.org/abs/2609.20814v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 4. dQwen3.5: Hybrid-Attention Diffusion Language Models

**Summary:** Adapting a pretrained autoregressive (AR) model is a cost-efficient route to a diffusion language model (DLM).

**Why it matters:** While nearly all such adaptations start from a full-attention transformer, AR modeling has shifted toward hybrid architectures that interleave attention and RNN layers.

**Link:** [http://arxiv.org/abs/2609.20751v1](http://arxiv.org/abs/2609.20751v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 5. On-Demand Attention: Language Models Know When to Recall

**Summary:** Reasoning and agentic workloads increasingly demand efficient long-context inference.

**Why it matters:** Yet full-attention decoding reads the growing history at every step, regardless of its benefit to the next prediction.

**Link:** [http://arxiv.org/abs/2609.20734v1](http://arxiv.org/abs/2609.20734v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-09-19. Items are ranked by automated relevance scoring; verify before acting.*
