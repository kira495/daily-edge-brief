# Daily Edge Brief — 2026-02-23

## TL;DR

- Qualitative data analysis is labor-intensive, yet the privacy risks associated with commercial Large Language Models (LLMs) often preclude their use in sensitive research. [LLM] [Open Source]
- arXiv:2602.18095v1 Announce Type: new Abstract: Natural language understanding requires interleaving textual and logical reasoning, yet large language models often fail to perform such reasoning reliably. [LLM] [Reasoning]
- arXiv:2602.17692v1 Announce Type: cross Abstract: In this paper, we introduce agentic unlearning which removes specified information from both model parameters and persistent memory in agents with closed-loop interaction. [LLM]
- arXiv:2602.17696v1 Announce Type: cross Abstract: Large language models (LLMs) are often assumed to contain ``safety regions'' -- parameter subsets whose modification directly influences safety behaviors. [LLM]
- arXiv:2602.17682v1 Announce Type: new Abstract: Consistency-based generative models like Shortcut and MeanFlow achieve impressive results via a target-aware design for solving the Probability Flow ODE (PF-ODE). 
- Global illicit fund flows exceed an estimated $3.1 trillion annually, with stablecoins emerging as a preferred laundering medium due to their liquidity. [Regulation]

## AI Research

### 1. Qualitative Coding Analysis through Open-Source Large Language Models: A User Study and Design Recommendations

**Summary:** Qualitative data analysis is labor-intensive, yet the privacy risks associated with commercial Large Language Models (LLMs) often preclude their use in sensitive research.

**Why it matters:** To address this, we introduce ChatQDA, an on-device framework powered by open-source LLMs designed for privacy-preserving open coding.

**Link:** [http://arxiv.org/abs/2602.18352v1](http://arxiv.org/abs/2602.18352v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Open Source`


### 2. Neurosymbolic Language Reasoning as Satisfiability Modulo Theory

**Summary:** arXiv:2602.18095v1 Announce Type: new Abstract: Natural language understanding requires interleaving textual and logical reasoning, yet large language models often fail to perform such reasoning reliably.

**Why it matters:** Existing neurosymbolic systems combine LLMs with solvers but remain limited to fully formalizable tasks such as math or program synthesis, leaving natural documents with only partial logical structure

**Link:** [https://arxiv.org/abs/2602.18095](https://arxiv.org/abs/2602.18095) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 3. Agentic Unlearning: When LLM Agent Meets Machine Unlearning

**Summary:** arXiv:2602.17692v1 Announce Type: cross Abstract: In this paper, we introduce agentic unlearning which removes specified information from both model parameters and persistent memory in agents with closed-loop interaction.

**Why it matters:** Existing unlearning methods target parameters alone, leaving two critical gaps: (i) parameter-memory backflow, where retrieval reactivates parametric remnants or memory artifacts reintroduce sensitive

**Link:** [https://arxiv.org/abs/2602.17692](https://arxiv.org/abs/2602.17692) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 4. Can LLM Safety Be Ensured by Constraining Parameter Regions?

**Summary:** arXiv:2602.17696v1 Announce Type: cross Abstract: Large language models (LLMs) are often assumed to contain ``safety regions'' -- parameter subsets whose modification directly influences safety behaviors.

**Why it matters:** We conduct a systematic evaluation of four safety region identification methods spanning different parameter granularities, from individual weights to entire Transformer layers, across four families o

**Link:** [https://arxiv.org/abs/2602.17696](https://arxiv.org/abs/2602.17696) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 5. Duality Models: An Embarrassingly Simple One-step Generation Paradigm

**Summary:** arXiv:2602.17682v1 Announce Type: new Abstract: Consistency-based generative models like Shortcut and MeanFlow achieve impressive results via a target-aware design for solving the Probability Flow ODE (PF-ODE).

**Why it matters:** Typically, such methods introduce a target time $r$ alongside the current time $t$ to modulate outputs between a local multi-step derivative ($r = t$) and a global few-step integral ($r = 0$).

**Link:** [https://arxiv.org/abs/2602.17682](https://arxiv.org/abs/2602.17682) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


## Crypto / Web3

### 1. StableAML: Machine Learning for Behavioral Wallet Detection in Stablecoin Anti-Money Laundering on Ethereum

**Summary:** Global illicit fund flows exceed an estimated $3.1 trillion annually, with stablecoins emerging as a preferred laundering medium due to their liquidity.

**Why it matters:** While decentralized protocols increasingly adopt zero-knowledge proofs to obfuscate transaction graphs, centralized stablecoins remain critical "transparent choke points" for compliance.

**Link:** [http://arxiv.org/abs/2602.17842v1](http://arxiv.org/abs/2602.17842v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


### 2. DesignAsCode: Bridging Structural Editability and Visual Fidelity in Graphic Design Generation

**Summary:** arXiv:2602.17690v1 Announce Type: cross Abstract: Graphic design generation demands a delicate balance between high visual fidelity and fine-grained structural editability.

**Why it matters:** However, existing approaches typically bifurcate into either non-editable raster image synthesis or abstract layout generation devoid of visual content.

**Link:** [https://arxiv.org/abs/2602.17690](https://arxiv.org/abs/2602.17690) | Source: cs.AI updates on arXiv.org

**Confidence:** MED


### 3. Many Tools, Few Exploitable Vulnerabilities: A Survey of 246 Static Code Analyzers for Security

**Summary:** Static security analysis is a widely used technique for detecting software vulnerabilities across a wide range of weaknesses, application domains, and programming languages.

**Why it matters:** While prior work surveyed static analyzes for specific weaknesses or application domains, no overview of the entire security landscape exists.

**Link:** [http://arxiv.org/abs/2602.18270v1](http://arxiv.org/abs/2602.18270v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `DeFi` `Regulation`


### 4. Distributed Security: From Isolated Properties to Synergistic Trust

**Summary:** Over the past four decades, distributed security has undergone a remarkable transformation -- from crash-fault tolerant protocols designed for controlled environments to sophisticated Byzantine-resilient architectures operating in open, adversarial s

**Why it matters:** This vision paper examines this evolution and argues for a fundamental shift in how we approach distributed security: from studying individual security properties in isolation to understanding their s

**Link:** [http://arxiv.org/abs/2602.18063v1](http://arxiv.org/abs/2602.18063v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Scaling` `Regulation`


### 5. Exploiting Liquidity Exhaustion Attacks in Intent-Based Cross-Chain Bridges

**Summary:** Intent-based cross-chain bridges have emerged as an alternative to traditional interoperability protocols by allowing off-chain entities (solvers) to immediately fulfill users' orders by fronting their own liquidity.

**Why it matters:** While improving user experience, this approach introduces new systemic risks, such as solver liquidity concentration and delayed settlement.

**Link:** [http://arxiv.org/abs/2602.17805v1](http://arxiv.org/abs/2602.17805v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security`


## Markets / Tech / Finance

### 1. Scientific Knowledge-Guided Machine Learning for Vessel Power Prediction: A Comparative Study

**Summary:** Accurate prediction of main engine power is essential for vessel performance optimization, fuel efficiency, and compliance with emission regulations.

**Why it matters:** Conventional machine learning approaches, such as Support Vector Machines, variants of Artificial Neural Networks (ANNs), and tree-based methods like Random Forests, Extra Tree Regressors, and XGBoost

**Link:** [http://arxiv.org/abs/2602.18403v1](http://arxiv.org/abs/2602.18403v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


### 2. Quantum-enhanced satellite image classification

**Summary:** We demonstrate the application of a quantum feature extraction method to enhance multi-class image classification for space applications.

**Why it matters:** By harnessing the dynamics of many-body spin Hamiltonians, the method generates expressive quantum features that, when combined with classical processing, lead to quantum-enhanced classification accur

**Link:** [http://arxiv.org/abs/2602.18350v1](http://arxiv.org/abs/2602.18350v1) | Source: arXiv

**Confidence:** MED


### 3. Grassmannian Mixture-of-Experts: Concentration-Controlled Routing on Subspace Manifolds

**Summary:** arXiv:2602.17798v1 Announce Type: new Abstract: Mixture-of-Experts models rely on learned routers to assign tokens to experts, yet standard softmax gating provides no principled mechanism to control the tradeoff between sparsity and utilization.

**Why it matters:** We propose Grassmannian MoE (GrMoE), a routing framework that operates on the Grassmannian manifold of subspaces, where gating weights arise from the concentration parameters of Matrix Bingham distrib

**Link:** [https://arxiv.org/abs/2602.17798](https://arxiv.org/abs/2602.17798) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `DeFi`


### 4. PenTiDef: Enhancing Privacy and Robustness in Decentralized Federated Intrusion Detection Systems against Poisoning Attacks

**Summary:** The increasing deployment of Federated Learning (FL) in Intrusion Detection Systems (IDS) introduces new challenges related to data privacy, centralized coordination, and susceptibility to poisoning attacks.

**Why it matters:** While significant research has focused on protecting traditional FL-IDS with centralized aggregation servers, there remains a notable gap in addressing the unique challenges of decentralized FL-IDS (D

**Link:** [http://arxiv.org/abs/2602.17973v1](http://arxiv.org/abs/2602.17973v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Rates`


### 5. Probabilistic NDVI Forecasting from Sparse Satellite Time Series and Weather Covariates

**Summary:** arXiv:2602.17683v1 Announce Type: new Abstract: Accurate short-term forecasting of vegetation dynamics is a key enabler for data-driven decision support in precision agriculture.

**Why it matters:** Normalized Difference Vegetation Index (NDVI) forecasting from satellite observations, however, remains challenging due to sparse and irregular sampling caused by cloud coverage, as well as the hetero

**Link:** [https://arxiv.org/abs/2602.17683](https://arxiv.org/abs/2602.17683) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `DeFi`


## Deep Cuts

### 1. Tethered Reasoning: Decoupling Entropy from Hallucination in Quantized LLMs via Manifold Steering

**Summary:** arXiv:2602.17691v1 Announce Type: new Abstract: Quantized language models face a fundamental dilemma: low sampling temperatures yield repetitive, mode-collapsed outputs, while high temperatures (T > 2.0) cause trajectory divergence and semantic incoh

**Why it matters:** We present HELIX, a geometric framework that decouples output entropy from hallucination by tethering hidden-state trajectories to a pre-computed truthfulness manifold.

**Link:** [https://arxiv.org/abs/2602.17691](https://arxiv.org/abs/2602.17691) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Reasoning` `DeFi`


### 2. Explaining AutoClustering: Uncovering Meta-Feature Contribution in AutoML for Clustering

**Summary:** AutoClustering methods aim to automate unsupervised learning tasks, including algorithm selection (AS), hyperparameter optimization (HPO), and pipeline synthesis (PS), by often leveraging meta-learning over dataset meta-features.

**Why it matters:** While these systems often achieve strong performance, their recommendations are often difficult to justify: the influence of dataset meta-features on algorithm and hyperparameter choices is typically 

**Link:** [http://arxiv.org/abs/2602.18348v1](http://arxiv.org/abs/2602.18348v1) | Source: arXiv

**Confidence:** MED


### 3. VeriSoftBench: Repository-Scale Formal Verification Benchmarks for Lean

**Summary:** Large language models have achieved striking results in interactive theorem proving, particularly in Lean.

**Why it matters:** However, most benchmarks for LLM-based proof automation are drawn from mathematics in the Mathlib ecosystem, whereas proofs in software verification are developed inside definition-rich codebases with

**Link:** [http://arxiv.org/abs/2602.18307v1](http://arxiv.org/abs/2602.18307v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `DeFi` `Open Source`


### 4. Separating Non-Interactive Classical Verification of Quantum Computation from Falsifiable Assumptions

**Summary:** Mahadev [SIAM J.

**Why it matters:** Comput.

**Link:** [http://arxiv.org/abs/2602.18034v1](http://arxiv.org/abs/2602.18034v1) | Source: arXiv

**Confidence:** MED


### 5. Ontology-Guided Neuro-Symbolic Inference: Grounding Language Models with Mathematical Domain Knowledge

**Summary:** arXiv:2602.17826v1 Announce Type: new Abstract: Language models exhibit fundamental limitations -- hallucination, brittleness, and lack of formal grounding -- that are particularly problematic in high-stakes specialist fields requiring verifiable rea

**Why it matters:** I investigate whether formal domain ontologies can enhance language model reliability through retrieval-augmented generation.

**Link:** [https://arxiv.org/abs/2602.17826](https://arxiv.org/abs/2602.17826) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-02-23. Items are ranked by automated relevance scoring; verify before acting.*
