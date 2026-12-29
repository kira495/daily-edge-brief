# Daily Edge Brief — 2026-12-29

## TL;DR

- We study two aspects of predicting mid-price direction from limit order book (LOB) events: input representation and temporal modeling. [Microstructure]
- Recent work has found that teams of LLM agents can far outperform single agents at a wide range of tasks, yet it remains unclear what is the optimal way to organize these teams of agents. [LLM] [DeFi]
- Solid geometry requires multimodal large language models (MLLMs) to jointly interpret 3D structures and perform mathematical and spatial reasoning, yet high-quality data with aligned diagrams and verifiable solutions remains scarce. [LLM] [Reasoning] [Multimodal]
- LLM agents may execute out-of-scope actions: tool calls permitted at the capability level but violating task-specific authorization constraints, whether induced by adversarial manipulation or spontaneous overreach. [LLM] [Robotics]
- Diffusion Large Language Models (dLLMs) have emerged as a promising non-autoregressive paradigm for text generation, offering parallel decoding and bidirectional context modeling. [LLM]
- The same phonological deficit may lead to dyslexia in one writing system but not another. [DeFi]

## AI Research

### 1. RISTO and Intraday Context: Factored Order Book Tokenization and Session Memory for Predicting Limit Order Book Mid-Price Direction

**Summary:** We study two aspects of predicting mid-price direction from limit order book (LOB) events: input representation and temporal modeling.

**Why it matters:** We evaluate discrimination, discrimination by confidence, calibration, and inference latency on 94 days of LOBSTER data for AAPL, TSLA, and NVDA.

**Link:** [http://arxiv.org/abs/2612.45357v1](http://arxiv.org/abs/2612.45357v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Microstructure`


### 2. Decorum: Rule Evolution in Multi-Agent Forums

**Summary:** Recent work has found that teams of LLM agents can far outperform single agents at a wide range of tasks, yet it remains unclear what is the optimal way to organize these teams of agents.

**Why it matters:** Automated multi-agent system design aims to resolve such challenges by searching over possible organizational structures and agent personas, which define communication.

**Link:** [http://arxiv.org/abs/2612.45269v1](http://arxiv.org/abs/2612.45269v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `DeFi`


### 3. SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation

**Summary:** Solid geometry requires multimodal large language models (MLLMs) to jointly interpret 3D structures and perform mathematical and spatial reasoning, yet high-quality data with aligned diagrams and verifiable solutions remains scarce.

**Why it matters:** Existing data-generation methods focus primarily on plane geometry, while solid-geometry problem generation remains limited in both diversity and reliability.

**Link:** [http://arxiv.org/abs/2612.45237v1](http://arxiv.org/abs/2612.45237v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning` `Multimodal`


### 4. Don't Let the Agent Choose the Evidence: AgentBounds for Preventing Out-of-Scope Actions

**Summary:** LLM agents may execute out-of-scope actions: tool calls permitted at the capability level but violating task-specific authorization constraints, whether induced by adversarial manipulation or spontaneous overreach.

**Why it matters:** Policy guards may rely on evidence selected by the agent itself.

**Link:** [http://arxiv.org/abs/2612.45306v1](http://arxiv.org/abs/2612.45306v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Robotics`


### 5. Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment

**Summary:** Diffusion Large Language Models (dLLMs) have emerged as a promising non-autoregressive paradigm for text generation, offering parallel decoding and bidirectional context modeling.

**Why it matters:** However, aligning dLLMs with reinforcement learning (RL) remains a significant challenge, as the marginal likelihood of sequences in masked diffusion is typically intractable, rendering standard polic

**Link:** [http://arxiv.org/abs/2612.45238v1](http://arxiv.org/abs/2612.45238v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


## Crypto / Web3

### 1. When a Phonological Deficit Becomes Dyslexia: Grain Size as Cost Minimization Across Orthographies

**Summary:** The same phonological deficit may lead to dyslexia in one writing system but not another.

**Why it matters:** The granularity-and-transparency hypothesis predicts this from the size of written units and how consistently they map to sounds.

**Link:** [http://arxiv.org/abs/2612.45337v1](http://arxiv.org/abs/2612.45337v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 2. Securing TEE-I/O Device Firmware through Lifecycle Conformance Checking

**Summary:** TEE-I/O admits PCIe devices, such as GPUs, into the trust boundary of a confidential virtual machine, and admission rests on device firmware correctly enforcing the TDISP lifecycle.

**Why it matters:** The TDISP specification defines this lifecycle but not where in the firmware its state and decisions should reside.

**Link:** [http://arxiv.org/abs/2612.45368v1](http://arxiv.org/abs/2612.45368v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi` `Regulation`


### 3. Opinion as Prior: Supervised VA Prediction for DimASQP

**Summary:** Aspect-based sentiment analysis increasingly represents sentiment as continuous Valence-Arousal (VA) values rather than discrete polarity.

**Why it matters:** In Dimensional Aspect Sentiment Quad Prediction (DimASQP), this raises the evaluation bar: the official Continuous F1 metric discounts every correctly extracted quadruplet by its VA error.

**Link:** [http://arxiv.org/abs/2612.45164v1](http://arxiv.org/abs/2612.45164v1) | Source: arXiv

**Confidence:** MED


### 4. AutoArsenal: Automating the Repair and Verification of In-the-Wild RCE Exploits

**Summary:** Public code repositories host a large collection of in-the-wild exploits for disclosed vulnerabilities, but availability does not imply usability.

**Why it matters:** These scripts are often unverified and fail because their target environments are missing, their dependencies are undocumented, or their code contains logic defects.

**Link:** [http://arxiv.org/abs/2612.44828v1](http://arxiv.org/abs/2612.44828v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security`


### 5. Zero-knowledge rollups - ethereum.org

**Summary:** Dec 22, 2026 · Zero-knowledge rollups (ZK-rollups) are layer 2 scaling solutions that increase throughput on Ethereum Mainnet by …

**Why it matters:** New development in zero-knowledge rollups - ethereum.org.

**Link:** [https://ethereum.org/developers/docs/scaling/zk-rollups/](https://ethereum.org/developers/docs/scaling/zk-rollups/) | Source: DuckDuckGo

**Confidence:** MED | **Tags:** `Scaling`


## Markets / Tech / Finance

### 1. Beyond the Error Weight: Sequential Monte Carlo Lower Bounds on HQC's Decoding Failure Rate

**Summary:** At the target decoding failure rates (DFRs) of $2^{-127}$, $2^{-192}$, and $2^{-256}$ for Hamming Quasi-Cyclic (HQC, v5.1), direct Monte Carlo simulation cannot observe a failure.

**Why it matters:** We develop a sequential Monte Carlo (SMC) method on finite fixed-weight spaces that guides particles through increasing decoder-margin thresholds, tests terminal failures with the reference decoder on

**Link:** [http://arxiv.org/abs/2612.45071v1](http://arxiv.org/abs/2612.45071v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 2. A predictive framework for non-stationary change-point detection

**Summary:** We study sequential change detection when the post-change distribution is unknown and evolves with time since the change.

**Why it matters:** We propose a predictive framework that combines CUSUM with window-limited estimation.

**Link:** [http://arxiv.org/abs/2612.45359v1](http://arxiv.org/abs/2612.45359v1) | Source: arXiv

**Confidence:** MED


### 3. Google News - Robotics - Latest

**Summary:** Read full articles, watch videos, browse thousands of titles and more on the 'Robotics' topic with Google News.

**Why it matters:** New development in google news - robotics - latest.

**Link:** [https://news.google.com/topics/CAAqKAgKIiJDQkFTRXdvS0wyMHZNREp3TUhRMVpoSUZaVzR0UjBJb0FBUAE?hl=en-PK&ceid=PK:en](https://news.google.com/topics/CAAqKAgKIiJDQkFTRXdvS0wyMHZNREp3TUhRMVpoSUZaVzR0UjBJb0FBUAE?hl=en-PK&ceid=PK:en) | Source: DuckDuckGo

**Confidence:** MED | **Tags:** `Robotics`


### 4. Robotics News -- ScienceDaily

**Summary:** 4 days ago · Robotics News.

**Why it matters:** Futuristic robots, robots that manipulate animal behavior and more.

**Link:** [https://www.sciencedaily.com/news/computers_math/robotics/](https://www.sciencedaily.com/news/computers_math/robotics/) | Source: DuckDuckGo

**Confidence:** MED | **Tags:** `Robotics`


### 5. Robotics | MIT News | Massachusetts Institute of Technology

**Summary:** Dec 17, 2026 · MIT engineers’ new aquabot offers a way to design small, efficient “biohybrid” robots.

**Why it matters:** The autonomous system could …

**Link:** [https://news.mit.edu/topic/robotics](https://news.mit.edu/topic/robotics) | Source: DuckDuckGo

**Confidence:** MED | **Tags:** `Robotics`


## Deep Cuts

### 1. Does Reasoning Improve Multilingual Factual Accuracy in LLMs? Evidence from Indic Languages

**Summary:** Large language models (LLMs) are often less accurate on factual questions outside English.

**Why it matters:** We examine whether inference-time reasoning narrows this gap using IndicQuest-v2, a parallel benchmark of 3,471 questions in English and 19 Indic languages.

**Link:** [http://arxiv.org/abs/2612.45210v1](http://arxiv.org/abs/2612.45210v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 2. FlashCodeReview: Efficient Agentic Code Review with Breadth-First Reasoning

**Summary:** Code review is essential for ensuring software quality, which yet usually incurs substantial token consumption and time overhead.

**Why it matters:** Most code review agents follow the paradigm of depth-first reasoning commonly adopted in code generation, where code is constructed incrementally through successive generation steps.

**Link:** [http://arxiv.org/abs/2612.45092v1](http://arxiv.org/abs/2612.45092v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning`


### 3. Trading Off Autonomy and Learning with Adaptive LLM Cascades

**Summary:** We present an adaptive system where two models, a large teacher and a small student, form a cascade in an online deployment scenario.

**Why it matters:** As the queries stream in, a router decides whether the teacher model is needed for each query.

**Link:** [http://arxiv.org/abs/2612.45373v1](http://arxiv.org/abs/2612.45373v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 4. Probabilistic Reasoning Over Visual Evidence for Compositional VQA

**Summary:** Training-free compositional methods answer visual questions by chaining pretrained vision and language models to collect intermediate evidence and compose answers.

**Why it matters:** Methods that execute a program to answer a question make hard decisions on each perception, discarding its uncertainty, while methods that keep perceptions uncertain follow a fixed evidence collection

**Link:** [http://arxiv.org/abs/2612.45335v1](http://arxiv.org/abs/2612.45335v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 5. Piece by Piece: Automatic Multimodal Registration of Unplaced Image Tiles

**Summary:** We address the problem of registering infrared image tiles to a high-resolution color image, without known tile positions or lens distortion.

**Why it matters:** Infrared reflectography, widely used in cultural heritage imaging, reveals artists' preparatory sketches through reduced absorption and scattering of paint in the near and shortwave infrared.

**Link:** [http://arxiv.org/abs/2612.45350v1](http://arxiv.org/abs/2612.45350v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Multimodal`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-12-29. Items are ranked by automated relevance scoring; verify before acting.*
