# Daily Edge Brief — 2026-06-23

## TL;DR

- Scaling reinforcement learning for visual mathematical reasoning requires more than generating harder questions: as data volume grows, the reward labels themselves must remain reliable. [Reasoning] [Scaling] [Multimodal]
- Following the paradigm shift initiated by OpenAI o3, interleaved reasoning with code to enhance multimodal large language models (MLLMs) has become a pivotal research frontier. [LLM] [Reasoning] [DeFi] [Robotics]
- This paper presents our algorithmic innovations for the NVIDIA Nemotron Model Reasoning Challenge, focusing on Bit Manipulation Puzzles. [LLM] [Reasoning] [Robotics]
- Recent attempts to combine large language models (LLMs) with causal discovery ask models to infer pairwise directions, propose graph structures, or inject language-model outputs as priors and constraints. [LLM]
- The tracking-by-detection paradigm in multi-object tracking (MOT) typically relies on static appearance descriptors to complement motion estimation. 
- As a prevalent analytical technique for stateful protocol implementations, state machine learning suffers from a core bottleneck stemming from handcrafted input alphabets. [DeFi]

## AI Research

### 1. VeriEvol: Scaling Multimodal Mathematical Reasoning via Verifiable Evol-Instruct

**Summary:** Scaling reinforcement learning for visual mathematical reasoning requires more than generating harder questions: as data volume grows, the reward labels themselves must remain reliable.

**Why it matters:** Yet existing data pipelines scale supervision while trusting the labeller, and policy-side methods assume the underlying answers are already correct.

**Link:** [http://arxiv.org/abs/2606.23543v1](http://arxiv.org/abs/2606.23543v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning` `Scaling` `Multimodal`


### 2. AIR: Adaptive Interleaved Reasoning with Code in MLLMs

**Summary:** Following the paradigm shift initiated by OpenAI o3, interleaved reasoning with code to enhance multimodal large language models (MLLMs) has become a pivotal research frontier.

**Why it matters:** The existing literature focuses primarily on tool-use within vision-perception tasks.

**Link:** [http://arxiv.org/abs/2606.23678v1](http://arxiv.org/abs/2606.23678v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning` `DeFi` `Robotics`


### 3. Teaching LLMs String Matching, Backtracking, and Error Recovery to Deduce Bases and Truth Tables for the Combinatorially Exploding Bit Manipulation Puzzles

**Summary:** This paper presents our algorithmic innovations for the NVIDIA Nemotron Model Reasoning Challenge, focusing on Bit Manipulation Puzzles.

**Why it matters:** In this task, the objective is to discover a hidden logical rule transforming input binary strings to outputs, then apply it to unseen inputs.

**Link:** [http://arxiv.org/abs/2606.23672v1](http://arxiv.org/abs/2606.23672v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning` `Robotics`


### 4. Causal Discovery in the Era of Agents

**Summary:** Recent attempts to combine large language models (LLMs) with causal discovery ask models to infer pairwise directions, propose graph structures, or inject language-model outputs as priors and constraints.

**Why it matters:** These approaches promise faster analysis, but they also obscure whether a causal evidence is supported by data and assumptions or by textual associations, prompt artifacts and hallucinated mechanisms.

**Link:** [http://arxiv.org/abs/2606.23608v1](http://arxiv.org/abs/2606.23608v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 5. Polycepta: Object-Centric Appearance Estimation for Multi-Object Tracking

**Summary:** The tracking-by-detection paradigm in multi-object tracking (MOT) typically relies on static appearance descriptors to complement motion estimation.

**Why it matters:** However, these descriptors are frame-independent, limiting their robustness as visual cues.

**Link:** [http://arxiv.org/abs/2606.23604v1](http://arxiv.org/abs/2606.23604v1) | Source: arXiv

**Confidence:** MED


## Crypto / Web3

### 1. An Automated Framework for Input Alphabet Construction in Stateful Protocol Implementation Learning

**Summary:** As a prevalent analytical technique for stateful protocol implementations, state machine learning suffers from a core bottleneck stemming from handcrafted input alphabets.

**Why it matters:** Manual alphabet definition inherently limits the completeness of input exploration, making it difficult to capture anomalous non-conformant messages and consequently missing latent semantic defects.

**Link:** [http://arxiv.org/abs/2606.23464v1](http://arxiv.org/abs/2606.23464v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 2. A quantum algorithm for one-shot signatures

**Summary:** We provide a pre-obfuscation circuit-level implementation of an efficient one shot signature scheme, which has known applications to delegated signatures, secured token transfer, and publicly verifiable randomness.

**Why it matters:** The algorithm consists of two stages: a key generation stage where a classical public key/quantum secret key pair is produced, and a signing stage where the quantum secret key is processed with a mess

**Link:** [http://arxiv.org/abs/2606.23612v1](http://arxiv.org/abs/2606.23612v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


### 3. OptChain: Achieving Optimal Throughput of Permissionless Blockchains

**Summary:** We introduce OptChain, a permissionless blockchain state machine replication (SMR) protocol that achieves optimal throughput.

**Why it matters:** We first establish a theoretical upper bound on the throughput of any SMR protocol under a fixed error probability, and OptChain is the first protocol to approach this limit.

**Link:** [http://arxiv.org/abs/2606.23405v1](http://arxiv.org/abs/2606.23405v1) | Source: arXiv

**Confidence:** MED


### 4. Understanding the Stealthy BGP Hijacking Risk in the ROV Era

**Summary:** The partial deployment of Route Origin Validation (ROV) poses an unexpected security threat known as stealthy BGP hijacking, i.e., a particularly elusive form of BGP hijacking where malicious routes divert traffic without reaching (and thus alerting)

**Why it matters:** This risk remains largely unexplored, with neither documented real-world incidents nor systematic characterization available.

**Link:** [http://arxiv.org/abs/2606.23071v1](http://arxiv.org/abs/2606.23071v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


### 5. ETH stakers could see rewards cut as Ethereum fights to fund its future

**Summary:** Ethereum core contributors are debating a structural overhaul that could redirect Ethereum staking rewards toward ecosystem development.

**Why it matters:** The protocol-level proposal seeks to solve a persistent coordination failure of funding public goods within the broader Ethereum ecosystem.

**Link:** [https://cryptoslate.com/ethereum-staking-rewards-funding-proposal/](https://cryptoslate.com/ethereum-staking-rewards-funding-proposal/) | Source: CryptoSlate

**Confidence:** MED | **Tags:** `Open Source` `Regulation`


## Markets / Tech / Finance

### 1. AutoDex: An Automated Real-World System for Dexterous Grasping Data Collection

**Summary:** Learning robust dexterous grasping requires real-world data that records the physical outcomes of grasp attempts.

**Why it matters:** Such data is hard to obtain at scale: teleoperation yields valid physical outcomes but is slow and operator-biased, while simulation-based generation is cheap and scalable but cannot certify contact v

**Link:** [http://arxiv.org/abs/2606.23689v1](http://arxiv.org/abs/2606.23689v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 2. A Hybrid Intrusion Detection System for Electric Vehicle Charging Infrastructure

**Summary:** The integration of Electric Vehicle Charging Stations (EVCSs) into the smart grid necessitates sophisticated digital infrastructure for their management and coordination, which expands the attack surface and makes both the power grid and EVCSs vulner

**Why it matters:** This research addresses critical gaps in existing EVCS Intrusion Detection Systems (IDS) by proposing a hybrid IDS that integrates attack detection on both the cyber and physical layer of the EVCS eco

**Link:** [http://arxiv.org/abs/2606.23236v1](http://arxiv.org/abs/2606.23236v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Scaling`


### 3. Action-BED: Task-Driven Bayesian Experimental Design with Singly Intractable Objectives

**Summary:** Bayesian experimental design (BED) has traditionally been based on maximising expected uncertainty reductions from prior to posterior.

**Why it matters:** A major shortfall of this approach is that it leads to doubly intractable objectives that are difficult to optimise, while customising them to particular downstream tasks of interest can also be diffi

**Link:** [http://arxiv.org/abs/2606.23662v1](http://arxiv.org/abs/2606.23662v1) | Source: arXiv

**Confidence:** MED


### 4. Optimal Small Set Expanders and Their Codes

**Summary:** A left-regular bipartite graph $G$ of degree $d$ is called a $(t,α)$-small-set-expander if every subset $X$ of left vertices of size at most $t$ has at least $α|X|$ neighbors.

**Why it matters:** Such a graph is an optimal small-set expander if small subsets have as many neighbors as possible.

**Link:** [http://arxiv.org/abs/2606.23579v1](http://arxiv.org/abs/2606.23579v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 5. Apple Price Increases, Apple Intelligence and the E.U.

**Summary:** Apple is (finally) raising prices, but they're not shipping Siri AI to the E.U.

**Why it matters:** New development in apple price increases, apple intelligence and the e.u..

**Link:** [https://stratechery.com/2026/apple-price-increases-apple-intelligence-and-the-e-u/](https://stratechery.com/2026/apple-price-increases-apple-intelligence-and-the-e-u/) | Source: Stratechery by Ben Thompson

**Confidence:** MED


## Deep Cuts

### 1. Randomized YaRN Improves Length Generalization for Long-Context Reasoning

**Summary:** Large language models (LLMs) are typically pretrained on short sequences and then extended to work on longer sequences with additional training.

**Why it matters:** However, such LLMs still struggle to further generalize to very long sequences.

**Link:** [http://arxiv.org/abs/2606.23687v1](http://arxiv.org/abs/2606.23687v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 2. TooBad: Backdoor Diffusion Models with Ultra-Low Poison Rate and Imperceptible Trigger

**Summary:** Diffusion models (DMs), despite their impressive capabilities across a wide range of generative tasks, have been shown to be vulnerable to backdoor attacks.

**Why it matters:** However, existing backdoor methods face critical trade-offs among key factors: attack performance, stealthiness, time complexity, and required poison rates.

**Link:** [http://arxiv.org/abs/2606.23362v1](http://arxiv.org/abs/2606.23362v1) | Source: arXiv

**Confidence:** MED


### 3. Tapered Language Models

**Summary:** Modern language models, including transformer, recurrent, and memory-based variants, share a common chassis: a stack of identical layers in which parameters are allocated uniformly across depth.

**Why it matters:** This is a default inherited from the original transformer and largely unchanged since, yet a growing body of evidence suggests that layers contribute non-uniformly to the final output, with later laye

**Link:** [http://arxiv.org/abs/2606.23670v1](http://arxiv.org/abs/2606.23670v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 4. Learning Process Rewards via Success Visitation Matching for Efficient RL

**Summary:** In many modern applications of reinforcement learning (RL), the natural reward for a task of interest is inherently sparse: a reward of 0 is given everywhere except when the task is completed, when a reward of +1 is given.

**Why it matters:** Training a policy to maximize such a sparse reward requires solving a challenging credit assignment problem, leading to slow or ineffective RL improvement.

**Link:** [http://arxiv.org/abs/2606.23640v1](http://arxiv.org/abs/2606.23640v1) | Source: arXiv

**Confidence:** MED


### 5. AI Exposure Scores: what they measure, what they miss, and what comes next

**Summary:** A set of exposure scores calculated in 2023 has become a central empirical input to the future of work debate.

**Why it matters:** Produced by Eloundou et al.

**Link:** [http://arxiv.org/abs/2606.23633v1](http://arxiv.org/abs/2606.23633v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `DeFi`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-06-23. Items are ranked by automated relevance scoring; verify before acting.*
