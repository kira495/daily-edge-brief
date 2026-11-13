# Daily Edge Brief — 2026-11-13

## TL;DR

- On-device inference requires kernels that make effective use of local accelerators. [Scaling]
- Decision models answer a question with a typed output, such as a choice among options with a probability for each, so one model can choose an agent's actions, evaluate actions already taken, or score every action to teach a policy with reinforcement  [LLM]
- Reinforcement learning with verifiable rewards (RLVR) typically relies on a verifier that can reliably judge whether sampled solutions are correct. 
- Oral exams are compelling because (1) students can be asked to provide their reasoning for an answer and (2) their interactive nature permits follow-up questions to resolve ambiguous answers. [LLM] [Reasoning]
- Remasking allows diffusion language models to revisit generated text, but effective correction requires knowing when and what to revise. [LLM]
- Structured Electronic Health Records (EHR) models typically treat each clinical concept as a dataset-specific token, discarding the natural-language semantics associated with the event. [LLM] [Security]

## AI Research

### 1. Metal Sandbox: Isolated Execution and Command Scheduling for GPU Coding Agents on Apple Silicon

**Summary:** On-device inference requires kernels that make effective use of local accelerators.

**Why it matters:** Efficient training and evaluation of models that generate Apple Metal kernels benefit from native macOS tools and concurrent agent sessions.

**Link:** [http://arxiv.org/abs/2611.17294v1](http://arxiv.org/abs/2611.17294v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Scaling`


### 2. Actor, Judge, or Teacher? Understanding Decision Models in Long-Horizon Agents

**Summary:** Decision models answer a question with a typed output, such as a choice among options with a probability for each, so one model can choose an agent's actions, evaluate actions already taken, or score every action to teach a policy with reinforcement 

**Why it matters:** Prior work has studied them mainly as actors, judging their usefulness by how well they act.

**Link:** [http://arxiv.org/abs/2611.17167v1](http://arxiv.org/abs/2611.17167v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 3. Negative-Only Policy Optimization for One-Sided Verifiable Rewards

**Summary:** Reinforcement learning with verifiable rewards (RLVR) typically relies on a verifier that can reliably judge whether sampled solutions are correct.

**Why it matters:** However, in many realistic settings, complete verification is generally unavailable, while cheap checks can only falsify failures.

**Link:** [http://arxiv.org/abs/2611.17287v1](http://arxiv.org/abs/2611.17287v1) | Source: arXiv

**Confidence:** MED


### 4. Scalable Conversational Assessment: Chat-Based Exams with a Two-Agent LLM Pipeline

**Summary:** Oral exams are compelling because (1) students can be asked to provide their reasoning for an answer and (2) their interactive nature permits follow-up questions to resolve ambiguous answers.

**Why it matters:** But oral exams scale poorly.

**Link:** [http://arxiv.org/abs/2611.17220v1](http://arxiv.org/abs/2611.17220v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 5. Learning When Diffusion Language Models Should Regenerate

**Summary:** Remasking allows diffusion language models to revisit generated text, but effective correction requires knowing when and what to revise.

**Why it matters:** Our diagnosis on Sudoku reveals two gaps.

**Link:** [http://arxiv.org/abs/2611.17320v1](http://arxiv.org/abs/2611.17320v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


## Crypto / Web3

### 1. Evaluating Pretrained Language Semantics for Structured EHR Prediction Tasks

**Summary:** Structured Electronic Health Records (EHR) models typically treat each clinical concept as a dataset-specific token, discarding the natural-language semantics associated with the event.

**Why it matters:** As a result, relationships between concepts must largely be learned from EHR co-occurrence, without directly exploiting any prior semantic knowledge.

**Link:** [http://arxiv.org/abs/2611.17053v1](http://arxiv.org/abs/2611.17053v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Security`


### 2. Solana treasury Forward Industries flashes a 30% SOL discount, with a catch

**Summary:** Forward’s November 9 snapshot shows a 16.8% discount on its in-the-money share count, while the broadest count includes conditional warrants.

**Why it matters:** Read the full story on CryptoSlateUnderstand the crypto stories that matter and what to watch next.

**Link:** [https://cryptoslate.com/solana-treasury-forward-industries-flashes-a-30-sol-discount-with-a-catch/](https://cryptoslate.com/solana-treasury-forward-industries-flashes-a-30-sol-discount-with-a-catch/) | Source: CryptoSlate

**Confidence:** MED | **Tags:** `Rates`


### 3. iTrustCapital | The #1 Crypto IRA Platform for Bitcoin & Digital Assets

**Summary:** Open a Crypto IRA with iTrustCapital to buy Bitcoin, Ethereum, gold and silver in a tax-advantaged retirement account.

**Why it matters:** Start …

**Link:** [https://www.itrustcapital.com/](https://www.itrustcapital.com/) | Source: DuckDuckGo

**Confidence:** MED


### 4. Bitcoin falls to 12-week low, Strategy and Metaplanet to lose MSCI index membership, and more

**Summary:** In today's newsletter, bitcoin falls to 12-week low as Jensen Huang's exit from Nvidia rattles markets; Strategy, Metaplanet to lose MSCI index membership on Nov.

**Why it matters:** 30; and more.

**Link:** [https://www.theblock.co/newsletters/the-daily/2026-11-12-bitcoin-12-week-low-strategy-metaplanet-msci-more-crypto-news-439049](https://www.theblock.co/newsletters/the-daily/2026-11-12-bitcoin-12-week-low-strategy-metaplanet-msci-more-crypto-news-439049) | Source: The Block

**Confidence:** MED | **Tags:** `DeFi`


### 5. Andreessen Horowitz, DeFi Education Fund push back against Illinois crypto tax

**Summary:** Crypto industry heavyweights are banding together to challenge Illinois over its controversial crypto tax.

**Why it matters:** New development in andreessen horowitz, defi education fund push back against illinois crypto tax.

**Link:** [https://www.theblock.co/news/regulation/2026-11-12-andreessen-horowitz-defi-education-fund-push-back-against-illinois-crypto-tax-438573](https://www.theblock.co/news/regulation/2026-11-12-andreessen-horowitz-defi-education-fund-push-back-against-illinois-crypto-tax-438573) | Source: The Block

**Confidence:** MED | **Tags:** `DeFi`


## Markets / Tech / Finance

### 1. Internalizing Investment Mandates: A Neurosymbolic RL Approach to Portfolio Allocation

**Summary:** Institutional portfolios operate under investment policy statements that specify asset allocation constraints, often conditioned on market regime information.

**Why it matters:** Deep reinforcement learning has been shown to optimize financial performance but typically does not enforce rule compliance, making it unsuitable for real-world deployment.

**Link:** [http://arxiv.org/abs/2611.17329v1](http://arxiv.org/abs/2611.17329v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Regulation`


### 2. Discovering Effective Agent Memory Designs through Program Evolution

**Summary:** Program evolution provides a promising approach to discover agent memory designs and study the choices underlying their effectiveness.

**Why it matters:** We introduce MAPE, a framework that evolves whole memory programs from minimal seeds through a standardized lifecycle interface and an iterative diagnosis-proposal loop.

**Link:** [http://arxiv.org/abs/2611.17068v1](http://arxiv.org/abs/2611.17068v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 3. GRID-MRI: Resilience Assessment of Power Systems under Coordinated Cyber-Physical Attacks

**Summary:** The increasing penetration of inverter-based resources and growing cyber-physical interdependencies expose electrical power systems to disturbances that challenge conventional resilience assessments.

**Why it matters:** Existing approaches often evaluate resilience dimensions independently, overlooking the non-additive effects of coordinated disruptions and the influence of exogenous stressors.

**Link:** [http://arxiv.org/abs/2611.17094v1](http://arxiv.org/abs/2611.17094v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 4. Data Archive for 2D and 3D Electrical Impedance Tomography with moderate conductivity contrast phantoms

**Summary:** This document describes open Electrical Impedance Tomography (EIT) measurement data that were collected from biomedical imaging inspired phantoms with moderate conductivity contrasts.

**Why it matters:** The data were collected with the KIT4 and KIT5 EIT measurement devices at the University of Eastern Finland, and are intended for EIT image reconstruction algorithm development and testing.

**Link:** [http://arxiv.org/abs/2611.17225v1](http://arxiv.org/abs/2611.17225v1) | Source: arXiv

**Confidence:** MED


### 5. Signed Dyadic Path Encoding for Efficient Non-Interactive Private Decision Tree Evaluation over TFHE

**Summary:** Private decision-tree evaluation lets a server classify a client's encrypted query without learning the input.

**Why it matters:** In the non-interactive, path-based setting over TFHE, the server returns a single encrypted prediction by aggregating per-path comparison outcomes, and the standard per-leaf formulation pays one progr

**Link:** [http://arxiv.org/abs/2611.16818v1](http://arxiv.org/abs/2611.16818v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


## Deep Cuts

### 1. Anonymous in Name Only: A Critical Review and a Reidentification Exercise on the European Commission's Anonymization Measures for Google Search Data under Article 6(11) of the DMA

**Summary:** In July 2026, the European Commission (EC) set out the anonymization measures Alphabet must implement to share Google Search data with competing search engines under Article 6(11) of the Digital Markets Act.

**Why it matters:** As the first concrete illustration of how the EC operationalizes anonymization under the EU digital rulebook, this methodology could become a regulatory benchmark.

**Link:** [http://arxiv.org/abs/2611.17012v1](http://arxiv.org/abs/2611.17012v1) | Source: arXiv

**Confidence:** MED


### 2. Classical Energies Learn to Reason 1,000x Faster than Looped Models

**Summary:** Looped models have emerged as a prominent paradigm for reasoning, with successes on simple reasoning puzzles such as Sudoku-Extreme and Maze-Unique.

**Why it matters:** However, these models can be unstable, slow to train, and use many parameters and FLOPs to solve simple puzzles.

**Link:** [http://arxiv.org/abs/2611.17309v1](http://arxiv.org/abs/2611.17309v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning`


### 3. Goal Encoding in LLMs

**Summary:** We investigate whether and how LLMs encode goals: internal neural representations that precede and guide action, and that are flexible enough to be realized through many different execution paths.

**Why it matters:** We construct a coding setting with multiple sub-tasks that allows us to evaluate goal-seeking behavior and the selection of sub-goals.

**Link:** [http://arxiv.org/abs/2611.17297v1](http://arxiv.org/abs/2611.17297v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 4. Ballad: Bandit-Based LLM Routing for Automated Heuristic Discovery

**Summary:** Modern automated heuristic discovery (AHD) systems increasingly rival hand-crafted heuristics by leveraging Large Language Models (LLMs) to iteratively mutate and refine solutions.

**Why it matters:** A natural assumption is that more powerful and more expensive models consistently yield better heuristics.

**Link:** [http://arxiv.org/abs/2611.17241v1](http://arxiv.org/abs/2611.17241v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `DeFi`


### 5. CapLite: Prompt-Injection Defense for Small Language Model Agents without Model-Written Security Artifacts

**Summary:** Enforcement defenses against prompt injection, such as CaMeL, Progent, IPIGuard and DRIFT, ask the agent's own model to write a security artifact (a program, a privilege policy, a dependency graph or a constraint list) that code then enforces.

**Why it matters:** We ask whether small language model (SLM) agents can be trusted to write these artifacts.

**Link:** [http://arxiv.org/abs/2611.17115v1](http://arxiv.org/abs/2611.17115v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Regulation`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-11-13. Items are ranked by automated relevance scoring; verify before acting.*
