# Daily Edge Brief — 2026-09-29

## TL;DR

- arXiv:2609.30465v2 Announce Type: new Abstract: Mixture-of-experts (MoE) models activate only a few experts per token yet store the entire expert pool. [LLM] [Reasoning]
- LLM agents solve complex tasks by iteratively changing files, invoking local tools, and interacting with remote services, which modifies state across their local environment and remote services. [LLM]
- arXiv:2609.30405v1 Announce Type: new Abstract: Large language models (LLMs) are increasingly deployed in settings where responses must reflect multiple, potentially interacting social norms and human values. [LLM]
- arXiv:2609.30470v1 Announce Type: new Abstract: Multimodal Sentiment Analysis (MSA) aims to infer human emotions from multiple modalities such as text, audio, and vision. [Multimodal]
- Mechanistic interpretability (MI) aims to explain a model's behaviour through analyzing its internal computations; circuit-based explanations aim to isolate these computations with compact subnetworks validated by ablating the rest of the model. 
- In reinforcement learning with verifiable rewards (RLVR), imperfect verifiers can reward incorrect responses, creating opportunities for reward hacking. [Security]

## AI Research

### 1. RAZOR: Pruning Replaceable Experts in LLMs

**Summary:** arXiv:2609.30465v2 Announce Type: new Abstract: Mixture-of-experts (MoE) models activate only a few experts per token yet store the entire expert pool.

**Why it matters:** Whole-expert pruning shrinks that pool, but for reasoning models it must remove experts without eroding reasoning ability.

**Link:** [https://arxiv.org/abs/2609.30465](https://arxiv.org/abs/2609.30465) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 2. Planarian: Managing Agent State with Statepoints

**Summary:** LLM agents solve complex tasks by iteratively changing files, invoking local tools, and interacting with remote services, which modifies state across their local environment and remote services.

**Why it matters:** Today, agents and users must manage these changes explicitly, whether reverting exploratory actions or recovering from erroneous ones.

**Link:** [http://arxiv.org/abs/2609.35366v1](http://arxiv.org/abs/2609.35366v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 3. Adaptive Multi-Value Control in LLMs via Causal Activation Steering

**Summary:** arXiv:2609.30405v1 Announce Type: new Abstract: Large language models (LLMs) are increasingly deployed in settings where responses must reflect multiple, potentially interacting social norms and human values.

**Why it matters:** Activation steering offers a lightweight alternative to training-based alignment by modifying internal activations at inference time.

**Link:** [https://arxiv.org/abs/2609.30405](https://arxiv.org/abs/2609.30405) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 4. Reliability-aware Cross-sample Enhancement for Robust Multimodal Sentiment Analysis

**Summary:** arXiv:2609.30470v1 Announce Type: new Abstract: Multimodal Sentiment Analysis (MSA) aims to infer human emotions from multiple modalities such as text, audio, and vision.

**Why it matters:** In practice, inputs are often corrupted by noise and missing modalities, which degrades performance.

**Link:** [https://arxiv.org/abs/2609.30470](https://arxiv.org/abs/2609.30470) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `Multimodal`


### 5. Rethinking Circuit Evaluation: Do Circuits Explain Model Errors?

**Summary:** Mechanistic interpretability (MI) aims to explain a model's behaviour through analyzing its internal computations; circuit-based explanations aim to isolate these computations with compact subnetworks validated by ablating the rest of the model.

**Why it matters:** We show that circuits validated this way may fail to recover the underlying mechanism of the model's behaviour by closely reproducing its successful decisions while failing to account for most of its 

**Link:** [http://arxiv.org/abs/2609.35686v1](http://arxiv.org/abs/2609.35686v1) | Source: arXiv

**Confidence:** MED


## Crypto / Web3

### 1. Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control

**Summary:** In reinforcement learning with verifiable rewards (RLVR), imperfect verifiers can reward incorrect responses, creating opportunities for reward hacking.

**Why it matters:** Using gradient flow with a fixed verifier, we characterize the conditions under which reward rises while correctness falls.

**Link:** [http://arxiv.org/abs/2609.35677v1](http://arxiv.org/abs/2609.35677v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security`


### 2. Zero Knowledge Proofs in Quantum Networks

**Summary:** Zero-knowledge proofs (ZKPs) enable the verification of a statement without revealing any information beyond its validity and constitute a fundamental primitive in cryptography and information theory.

**Why it matters:** However, existing constructions rely on computational assumptions and are predominantly confined to bipartite settings, leaving their information-theoretic realization in bipartite or network scenario

**Link:** [http://arxiv.org/abs/2609.35339v1](http://arxiv.org/abs/2609.35339v1) | Source: arXiv

**Confidence:** MED | **Tags:** `ZK`


### 3. Succinct Arguments for QMA from Collapsing Hash Functions

**Summary:** We prove the existence of succinct arguments for QMA, assuming only the existence of collapsing hash functions.

**Why it matters:** This is the first scheme that relies only on unstructured ``Minicrypt'' assumptions, which are not known to imply public-key encryption.

**Link:** [http://arxiv.org/abs/2609.35633v1](http://arxiv.org/abs/2609.35633v1) | Source: arXiv

**Confidence:** MED


### 4. Altcoin spot volume nears 4x Bitcoin’s as ETF inflows shrink across five sessions

**Summary:** Altcoin spot volume has climbed to nearly four times Bitcoin's, the highest ratio since September 2025, according to Glassnode.

**Why it matters:** Wintermute says retail clients on its OTC desk sold BTC last week to fund that rotation, while US spot Bitcoin ETFs took in nearly $2.4 billion over the same five sessions.

**Link:** [https://cryptoslate.com/altcoin-spot-volume-nears-4x-bitcoins-as-etf-inflows-shrink-across-five-sessions/](https://cryptoslate.com/altcoin-spot-volume-nears-4x-bitcoins-as-etf-inflows-shrink-across-five-sessions/) | Source: CryptoSlate

**Confidence:** MED


### 5. Nearly 5,000 BTC leaves Bitget as hackers begin laundering $387 million haul

**Summary:** Nearly 5,000 Bitcoin has left Bitget’s tracked reserves after the crypto exchange reopened withdrawals following its $387.5 million hack.

**Why it matters:** On Sept.

**Link:** [https://cryptoslate.com/nearly-5000-btc-leaves-bitget-as-hackers-begin-laundering-387-million-haul/](https://cryptoslate.com/nearly-5000-btc-leaves-bitget-as-hackers-begin-laundering-387-million-haul/) | Source: CryptoSlate

**Confidence:** MED | **Tags:** `LLM` `Security` `DeFi`


## Markets / Tech / Finance

### 1. When the Preconditioning Exponent Turns Negative: Learning-Rate Coupling and Cross-Environment Generalization

**Summary:** arXiv:2609.30271v1 Announce Type: new Abstract: Adaptive optimizers are commonly parameterized by a fixed power of the second-moment estimate.

**Why it matters:** Existing partially adaptive methods study exponents between momentum-like updates and the standard Adam square root, while the interaction between this exponent and the global learning rate is less un

**Link:** [https://arxiv.org/abs/2609.30271](https://arxiv.org/abs/2609.30271) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `Regulation`


### 2. Bringing AI to Autonomous Systems -- From Cognition to Collective Intelligence

**Summary:** arXiv:2609.30291v1 Announce Type: new Abstract: The purpose of this article is to highlight the central role of autonomous systems as the ultimate stage in the development of AI, to explain the underlying technical challenges that require a combinati

**Why it matters:** We present a comprehensive framework for the design and evaluation of autonomous systems, based on a generic agent architecture that characterizes their behavior as

**Link:** [https://arxiv.org/abs/2609.30291](https://arxiv.org/abs/2609.30291) | Source: cs.AI updates on arXiv.org

**Confidence:** MED


### 3. Offline Policy Evaluation as a decision support tool for designing Adaptive Experiments

**Summary:** arXiv:2609.30273v1 Announce Type: new Abstract: We investigate how historical data from fixed randomized experiments (A/B tests) can be used to inform the deployment of adaptive experiments based on contextual bandits.

**Why it matters:** Given data collected under a static allocation, our goal is to assess which adaptive policies, if any, would have outperformed the original design and under what conditions.

**Link:** [https://arxiv.org/abs/2609.30273](https://arxiv.org/abs/2609.30273) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 4. Why Clipping Matters in AdaGrad? Toward a High-Probability Theory under Generalized Smoothness

**Summary:** arXiv:2609.30276v1 Announce Type: new Abstract: We analyze the original same-step coordinate-wise AdaGrad under generalized smoothness and heavy-tailed noise with bounded variance.

**Why it matters:** In this setting, local curvature may grow sub-quadratically with the gradient norm, and stochastic gradients are assumed to have only bounded conditional second moments.

**Link:** [https://arxiv.org/abs/2609.30276](https://arxiv.org/abs/2609.30276) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `Regulation`


### 5. Hybrid QKD-PQC Network Emulation through Automated and Scalable Cloud-Native Orchestration

**Summary:** The ongoing transition toward quantum-safe networking has motivated the development of hybrid network architectures integrating Quantum Key Distribution (QKD) and Post-Quantum Cryptography (PQC).

**Why it matters:** However, the experimental evaluation of hybrid QKD-PQC network architectures remains constrained by the high cost and limited accessibility of quantum hardware, as well as by the limited support for h

**Link:** [http://arxiv.org/abs/2609.35358v1](http://arxiv.org/abs/2609.35358v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Open Source`


## Deep Cuts

### 1. Harness Learning Enables Generalizable Test-Time Adaptation

**Summary:** A language-model agent is jointly defined by its model and its harness, the executable program that organizes model calls, tool use, and information flow.

**Why it matters:** Because different tasks call for different ways of organizing these operations, the harness needs to be adapted using feedback from the task at hand.

**Link:** [http://arxiv.org/abs/2609.35738v1](http://arxiv.org/abs/2609.35738v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 2. AI-Based Vulnerability Assessment Capability and Cyber Attack Graph Analysis

**Summary:** Cyber threats targeting mission-critical infrastructure are becoming more sophisticated while the barrier to launching attacks continues to fall.

**Why it matters:** Traditional point solutions like antivirus and firewalls are reactive and fail to address the combinatorial complexity of modern attack surfaces.

**Link:** [http://arxiv.org/abs/2609.35414v1](http://arxiv.org/abs/2609.35414v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `Scaling`


### 3. From Weak Data to Strong Policy: Q-Targets Enable Provable In-Context Reinforcement Learning

**Summary:** arXiv:2609.30391v1 Announce Type: new Abstract: Existing in-context reinforcement learning methods mainly pretrain Transformers with supervised behavior-prediction objectives.

**Why it matters:** This enables task inference from context, but makes the learned policy strongly depend on the quality of offline actions: when trajectories are weak or suboptimal, imitation itself becomes a biased le

**Link:** [https://arxiv.org/abs/2609.30391](https://arxiv.org/abs/2609.30391) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 4. Learning Native Reflection in Unified Models with Interleaved Reinforcement Learning

**Summary:** Unified multimodal models can both look at and render images, so in principle they can repair their own generations: diagnose what an image gets wrong, revise it, observe the result, and diagnose again.

**Why it matters:** Whether a revision helps is known only after it is rendered, so the reflection text and the image generation must be learned jointly, over the whole loop.

**Link:** [http://arxiv.org/abs/2609.35767v1](http://arxiv.org/abs/2609.35767v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Multimodal`


### 5. Reasoning with Continuous Latent Diffusion

**Summary:** Continuous diffusion generates complete reasoning solutions through iterative refinement in latent space.

**Why it matters:** We introduce Latent Flow Reasoning Models (LFRMs), an ELF-based training and inference recipe.

**Link:** [http://arxiv.org/abs/2609.35694v1](http://arxiv.org/abs/2609.35694v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-09-29. Items are ranked by automated relevance scoring; verify before acting.*
