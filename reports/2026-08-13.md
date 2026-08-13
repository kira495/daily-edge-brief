# Daily Edge Brief — 2026-08-13

## TL;DR

- arXiv:2608.11215v1 Announce Type: new Abstract: Simulating societies of many large language model (LLM) agents is expensive, yet the questions asked of such simulations are usually macroscopic: phase behaviour, stylised facts, and scaling with the nu [LLM] [Scaling]
- arXiv:2608.11219v1 Announce Type: new Abstract: Automatic Prompt Optimization (APO) often rewrites prompts monolithically, which can improve one behavior while degrading others. [LLM]
- arXiv:2608.11408v1 Announce Type: new Abstract: Prior white-box studies show that large language models can retain latent traces of target knowledge after unlearning, even when the knowledge is no longer expressed in their outputs. [LLM]
- arXiv:2608.11207v1 Announce Type: new Abstract: When two LLM agents with structurally opposed objectives interact across multiple turns, the absence of a shared goal function produces not competition but collapse: the visitor capitulates, the site ag [LLM]
- arXiv:2608.11226v1 Announce Type: new Abstract: Reinforcement-learning post-training dominates modern language-model development, yet its power behavior on GPU hardware has not been characterized, and datacenters manage GPU power with workload-blind  [LLM] [Regulation]
- arXiv:2608.11212v1 Announce Type: new Abstract: Top-k Mixture-of-Experts (MoE) routing is discontinuous, so a deployment-motivated numerical disturbance -- simulated 4-bit KV-cache quantization read by a protected BF16 gate -- pushes tokens across de 

## AI Research

### 1. Poor Man's Agentic Modeling: Simulating Large LLM-Agent Societies on a Laptop

**Summary:** arXiv:2608.11215v1 Announce Type: new Abstract: Simulating societies of many large language model (LLM) agents is expensive, yet the questions asked of such simulations are usually macroscopic: phase behaviour, stylised facts, and scaling with the nu

**Why it matters:** We turn a statistical-physics observation into a method: replace each LLM agent by a low-parameter model fitted from a few hundred to a few thousand cheap queries, then run the society at an

**Link:** [https://arxiv.org/abs/2608.11215](https://arxiv.org/abs/2608.11215) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Scaling`


### 2. From Monolithic to Modular: Segment-level Automatic Prompt Optimization

**Summary:** arXiv:2608.11219v1 Announce Type: new Abstract: Automatic Prompt Optimization (APO) often rewrites prompts monolithically, which can improve one behavior while degrading others.

**Why it matters:** We present SAPO, a segment-level APO method that decomposes prompts into role, context, tasks, and output format, then applies targeted improvements based on top-5 and bottom-5 examples.

**Link:** [https://arxiv.org/abs/2608.11219](https://arxiv.org/abs/2608.11219) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 3. Measure, Don't Optimize: Forecasting Recovery in LLM Unlearning

**Summary:** arXiv:2608.11408v1 Announce Type: new Abstract: Prior white-box studies show that large language models can retain latent traces of target knowledge after unlearning, even when the knowledge is no longer expressed in their outputs.

**Why it matters:** However, existing audits remain limited to one-off diagnostics: it is unclear whether these residual signals can predict future recovery under continued training or serve as reliable optimization targ

**Link:** [https://arxiv.org/abs/2608.11408](https://arxiv.org/abs/2608.11408) | Source: cs.CL updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 4. Dynamic Governance of Multi-LLM Agent Systems for Collaborative Conversational Outcomes

**Summary:** arXiv:2608.11207v1 Announce Type: new Abstract: When two LLM agents with structurally opposed objectives interact across multiple turns, the absence of a shared goal function produces not competition but collapse: the visitor capitulates, the site ag

**Why it matters:** This paper asks whether a control-theoretic governance layer can substitute for that missing goal function.

**Link:** [https://arxiv.org/abs/2608.11207](https://arxiv.org/abs/2608.11207) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 5. Cutting AI Datacenter Energy with Reinforcement Learning: Measured Power Control of LLM Training from One GPU to the Fleet

**Summary:** arXiv:2608.11226v1 Announce Type: new Abstract: Reinforcement-learning post-training dominates modern language-model development, yet its power behavior on GPU hardware has not been characterized, and datacenters manage GPU power with workload-blind 

**Why it matters:** We instrument GRPO training with half-second power telemetry at 7B, 14B, and 72B scales on one to four A100s (380,000+ samples), and train a PPO meta-controller th

**Link:** [https://arxiv.org/abs/2608.11226](https://arxiv.org/abs/2608.11226) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `Regulation`


## Crypto / Web3

### 1. Detecting a Route Flip Is Easier Than Knowing Whether to Fix It: Causal Route-Mediated Damage in Quantized Mixture-of-Experts

**Summary:** arXiv:2608.11212v1 Announce Type: new Abstract: Top-k Mixture-of-Experts (MoE) routing is discontinuous, so a deployment-motivated numerical disturbance -- simulated 4-bit KV-cache quantization read by a protected BF16 gate -- pushes tokens across de

**Why it matters:** This paper proposes no new mitigation; it supplies a causal apparatus, empirical findings, and a detection-limit result.

**Link:** [https://arxiv.org/abs/2608.11212](https://arxiv.org/abs/2608.11212) | Source: cs.AI updates on arXiv.org

**Confidence:** MED


### 2. When Agents Talk: Honeytokens under Shared Memory

**Summary:** During a 2026 cyber-capability evaluation, short-lived AI agents turned a shared package repository into persistent memory, passing exploit findings to later agents and rebuilding the channel after it was removed.

**Why it matters:** The broader evaluation culminated in an intrusion into Hugging Face.

**Link:** [http://arxiv.org/abs/2608.11436v1](http://arxiv.org/abs/2608.11436v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security`


### 3. An Efficient Near-Optimal Algorithm for Adversarial $m$-Set Bandits

**Summary:** We study adversarial combinatorial bandits with $m$-set actions, where at each round the learner selects $m$ out of $d$ items and observes only the aggregate loss of the selected items.

**Why it matters:** The resulting action set contains $K={d}{m}$ elements and can therefore be exponentially large.

**Link:** [http://arxiv.org/abs/2608.12231v1](http://arxiv.org/abs/2608.12231v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security`


### 4. QV-PIC: Query-Aware Visual Position-Independent Caching for Efficient RAG Serving

**Summary:** Retrieval-Augmented Generation (RAG) repeatedly prefills identical text chunks across queries, incurring redundant computations.

**Why it matters:** Position-Independent Caching (PIC) mitigates it by reusing precomputed Key-Value (KV) across positions, but its efficiency is constrained by the large volume of text tokens.

**Link:** [http://arxiv.org/abs/2608.12121v1](http://arxiv.org/abs/2608.12121v1) | Source: arXiv

**Confidence:** MED


### 5. Towards Scalable Fuzzy PSI via Efficient Fuzzy Matching

**Summary:** In this paper, we present scalable fuzzy PSI protocols for general $L_{p [1, ]}$ distance, supporting both low- and high-dimensional sets.

**Why it matters:** The core technique is two efficient fuzzy matching protocols.

**Link:** [http://arxiv.org/abs/2608.11526v1](http://arxiv.org/abs/2608.11526v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


## Markets / Tech / Finance

### 1. Analysis of Federated Aggregation under Model Poisoning and Backdoor Attacks: A Reconstructed Cross-Dataset and Cross-Architecture Benchmark

**Summary:** arXiv:2608.11423v1 Announce Type: new Abstract: Robust comparisons of federated aggregation methods require joint consideration of predictive performance, threat definitions, metric semantics, and execution provenance.

**Why it matters:** A 500-cell seed-1 evaluation matrix was reconstructed across five aggregation methods, five datasets, five architectures, and four recorded conditions: clean, sign-flipping, Gaussian, and BadNets.

**Link:** [https://arxiv.org/abs/2608.11423](https://arxiv.org/abs/2608.11423) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `DeFi` `Rates`


### 2. Federated Learning for Distributed CNC Tool Wear Prediction

**Summary:** arXiv:2608.11281v1 Announce Type: new Abstract: Tool wear prediction is an important task in CNC machining, where accurate monitoring of tool condition supports product quality and process reliability.

**Why it matters:** Machine learning methods have shown potential for this task, but their use in industrial environments is limited by the distributed nature of machining data and by restrictions on data sharing between

**Link:** [https://arxiv.org/abs/2608.11281](https://arxiv.org/abs/2608.11281) | Source: cs.LG updates on arXiv.org

**Confidence:** MED | **Tags:** `Rates` `Scaling`


### 3. FarSky: Task-Aware Latent-Space Coupling for Generative Intra-Hour Solar Forecasting

**Summary:** arXiv:2608.11254v1 Announce Type: new Abstract: Accurate solar irradiance forecasting is essential for the reliable integration of photovoltaic power into modern electricity grids.

**Why it matters:** All-sky imagers (ASI) provide high-resolution observations of clouds, making them well suited for intra-hour forecasting.

**Link:** [https://arxiv.org/abs/2608.11254](https://arxiv.org/abs/2608.11254) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 4. Click2Poly: A VLM for vector mapping buildings and walls

**Summary:** arXiv:2608.11424v1 Announce Type: new Abstract: Accurate vector mapping of buildings and walls is critical for geospatial applications but remains a labor-intensive process.

**Why it matters:** While recent deep learning methods have improved automatic extraction, in order to meet cartographic standards they always require a human to perform quality control and fix complex cases in the extra

**Link:** [https://arxiv.org/abs/2608.11424](https://arxiv.org/abs/2608.11424) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 5. Slips: Behavioral Evidence Aggregation for Network Security

**Summary:** Network intrusion detection systems often analyze individual packets or flows, although malicious behavior may develop across many connections and over time.

**Why it matters:** This may limit their ability to combine isolated detections into a coherent assessment of host behavior.

**Link:** [http://arxiv.org/abs/2608.11979v1](http://arxiv.org/abs/2608.11979v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


## Deep Cuts

### 1. CORA-Diff: Confidence-Oriented Residual Acceptance for Efficient Diffusion Language Model Inference

**Summary:** arXiv:2608.11235v1 Announce Type: new Abstract: Diffusion language models (DLMs) update many tokens in parallel, yet practical decoders often use a fixed denoising horizon.

**Why it matters:** Many predictions stabilize early, but blockwise decoding continues until all positions are resolved, causing repeated dense forward passes.

**Link:** [https://arxiv.org/abs/2608.11235](https://arxiv.org/abs/2608.11235) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM`


### 2. Geometry-aware Incremental Neural Operator for Long-Horizon PDE prediction

**Summary:** arXiv:2608.11237v1 Announce Type: new Abstract: Neural operators have shown strong potential for learning solution operators of partial differential equations (PDEs).

**Why it matters:** However, long-horizon autoregressive prediction remains challenging: local errors accumulate as spectral inconsistency, phase misalignment, or mean drift.

**Link:** [https://arxiv.org/abs/2608.11237](https://arxiv.org/abs/2608.11237) | Source: cs.AI updates on arXiv.org

**Confidence:** MED


### 3. Towards the Harness of Embodied Agents

**Summary:** arXiv:2608.11246v1 Announce Type: new Abstract: The success of coding agents has established the harness as a paradigm: what an agent achieves depends not on the model alone, but on the infrastructure around it.

**Why it matters:** We ask whether the same paradigm extends to embodied agents in the physical world.

**Link:** [https://arxiv.org/abs/2608.11246](https://arxiv.org/abs/2608.11246) | Source: cs.AI updates on arXiv.org

**Confidence:** MED | **Tags:** `Scaling` `Robotics`


### 4. Towards an approach to multivariate outlier detection for District Heating System data

**Summary:** arXiv:2608.11375v1 Announce Type: new Abstract: In this paper, we test different methods for multivariate detection of outliers in the data of transmitted heat energy in the selected substation of local District Heating System, by also considering ou

**Why it matters:** The overall research aims at uncovering irregular plant operation, wi

**Link:** [https://arxiv.org/abs/2608.11375](https://arxiv.org/abs/2608.11375) | Source: cs.LG updates on arXiv.org

**Confidence:** MED


### 5. Better, Faster, Stronger: Programmatic Skill Learning Best Reduces Agent Cost

**Summary:** arXiv:2608.11338v1 Announce Type: new Abstract: Recently, the practice of augmenting LLM agent capability with skills has gained prevalence.

**Why it matters:** We explore the cost effective adaptation of agents to novel domains by means of learning skills.

**Link:** [https://arxiv.org/abs/2608.11338](https://arxiv.org/abs/2608.11338) | Source: cs.CL updates on arXiv.org

**Confidence:** MED | **Tags:** `LLM` `DeFi`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-08-13. Items are ranked by automated relevance scoring; verify before acting.*
