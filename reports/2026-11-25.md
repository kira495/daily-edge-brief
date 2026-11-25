# Daily Edge Brief — 2026-11-25

## TL;DR

- Reasoning models become long-horizon agents through reinforcement learning or, more cheaply, through fine-tuning on a stronger teacher's trajectories, which contain the teacher's chain-of-thought as well as its actions. [Reasoning]
- Large language models (LLMs) can generate parallel programs, but their correctness and performance depend strongly on the instructions that guide generation. [LLM]
- Speculative decoding accelerates large language model (LLM) generation using a lightweight draft. [LLM] [Scaling]
- Can randomly parameterized neural environments supply useful experience for learning a reinforcement learning algorithm? 
- Large language model (LLM) agents rely on external memory to retain and reuse information across interactions. [LLM]
- Solving systems of multivariate polynomial equations over finite fields is a central problem in algebraic cryptanalysis, commonly approached using Gröbner basis algorithms. [DeFi]

## AI Research

### 1. CoT-Proxy: Cross-Format Transfer for Distilling Long-Horizon Policies

**Summary:** Reasoning models become long-horizon agents through reinforcement learning or, more cheaply, through fine-tuning on a stronger teacher's trajectories, which contain the teacher's chain-of-thought as well as its actions.

**Why it matters:** The standard fine-tuning approach imitates both, yet the strongest teachers are closed models whose chain-of-thought is hidden behind an API.

**Link:** [http://arxiv.org/abs/2611.33148v1](http://arxiv.org/abs/2611.33148v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning`


### 2. MetaFORGE: A Meta-Learning Framework for Harness Optimization in Automated Code Generation for Parallel Computing

**Summary:** Large language models (LLMs) can generate parallel programs, but their correctness and performance depend strongly on the instructions that guide generation.

**Why it matters:** We present {MetaFORGE}, an execution-grounded meta-learning framework that iteratively optimizes persistent natural-language skill specifications for MPI C code generation.

**Link:** [http://arxiv.org/abs/2611.33119v1](http://arxiv.org/abs/2611.33119v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 3. LEGOSpec: A Composable and Efficient Framework for Speculative Draft Design and Training

**Summary:** Speculative decoding accelerates large language model (LLM) generation using a lightweight draft.

**Why it matters:** Existing methods evaluate complete recipes under different training configurations, leaving component effects, interactions, and composition benefits unclear.

**Link:** [http://arxiv.org/abs/2611.33004v1](http://arxiv.org/abs/2611.33004v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Scaling`


### 4. GREMLIN: Generating Random Environments for Meta-Learning with Interacting Networks

**Summary:** Can randomly parameterized neural environments supply useful experience for learning a reinforcement learning algorithm?

**Why it matters:** We investigate this question using DiscoRL's rule-discovery framework, replacing human-designed training games with sixteen selected neural environments.

**Link:** [http://arxiv.org/abs/2611.33101v1](http://arxiv.org/abs/2611.33101v1) | Source: arXiv

**Confidence:** MED


### 5. Leto: Utility-Centric Agent Memory

**Summary:** Large language model (LLM) agents rely on external memory to retain and reuse information across interactions.

**Why it matters:** Existing memory systems treat memory as a record of the past and evaluate it by fidelity to the conversation.

**Link:** [http://arxiv.org/abs/2611.33005v1](http://arxiv.org/abs/2611.33005v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


## Crypto / Web3

### 1. On the solving degree and complexity of Gröbner Basis computation over finite fields

**Summary:** Solving systems of multivariate polynomial equations over finite fields is a central problem in algebraic cryptanalysis, commonly approached using Gröbner basis algorithms.

**Why it matters:** The complexity of Gröbner basis computation depends on the algorithm employed and is governed by the solving degree, defined as the maximum degree of the polynomials processed during the computation.

**Link:** [http://arxiv.org/abs/2611.32456v1](http://arxiv.org/abs/2611.32456v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 2. Ethereum treasury firm BTCS sells $43.8 million in ETH to cut Aave debt, CEO says ‘we do not take this lightly’

**Summary:** Nasdaq-listed BTCS sold 27,300 ETH during Friday's crypto rout to slash decentralized debt and curb collateral liquidation risk.

**Why it matters:** New development in ethereum treasury firm btcs sells $43.8 million in eth to cut aave debt, ceo says ‘we do not take this lightly’.

**Link:** [https://www.theblock.co/news/business/2026-11-24-ethereum-treasury-firm-btcs-sells-43-8-million-eth-cut-aave-debt-ceo-says-we-do-not-take-this-lightly-445562](https://www.theblock.co/news/business/2026-11-24-ethereum-treasury-firm-btcs-sells-43-8-million-eth-cut-aave-debt-ceo-says-we-do-not-take-this-lightly-445562) | Source: The Block

**Confidence:** MED | **Tags:** `Rates`


### 3. VanEck is dropping Gemini from nearly $1 billion in Bitcoin, Ethereum and Solana ETFs

**Summary:** Coinbase Custody will stay with all three funds, whose termination filings name no replacement for Gemini Clearing.

**Why it matters:** Read the full story on CryptoSlateUnderstand the crypto stories that matter and what to watch next.

**Link:** [https://cryptoslate.com/vaneck-is-dropping-gemini-from-nearly-1-billion-in-bitcoin-ethereum-and-solana-etfs/](https://cryptoslate.com/vaneck-is-dropping-gemini-from-nearly-1-billion-in-bitcoin-ethereum-and-solana-etfs/) | Source: CryptoSlate

**Confidence:** MED | **Tags:** `LLM`


### 4. AgentBank: Banking on Blockchain Agentic Payments

**Summary:** AI agents increasingly pay for data and computation through protocols such as x402 and AP2, but individually funded wallets idle and require asset transfers for every payment.

**Why it matters:** We present AgentBank, a smart-contract banking layer that lets agents spend bank liabilities under owner-issued mandates and on-chain spending limits.

**Link:** [http://arxiv.org/abs/2611.32389v1](http://arxiv.org/abs/2611.32389v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 5. Bitcoin miner CleanSpark swings to $987 million annual loss as BTC production declines

**Summary:** CleanSpark's annual revenue fell 25% as the bitcoin miner continues to shift toward AI infrastructure.

**Why it matters:** New development in bitcoin miner cleanspark swings to $987 million annual loss as btc production declines.

**Link:** [https://www.theblock.co/news/business/2026-11-24-bitcoin-miner-cleanspark-swings-987-million-annual-loss-btc-production-declines-446061](https://www.theblock.co/news/business/2026-11-24-bitcoin-miner-cleanspark-swings-987-million-annual-loss-btc-production-declines-446061) | Source: The Block

**Confidence:** MED | **Tags:** `Scaling`


## Markets / Tech / Finance

### 1. Sound Distributed Runtime Verification under Incomplete Evidence

**Summary:** Distributed runtime verification often requires combining evidence from several nodes to check properties that cannot be evaluated locally.

**Why it matters:** However, when messages are delayed, lost, or deliberately suppressed, the verifier may not know whether a violation occurred or whether the relevant evidence is missing.

**Link:** [http://arxiv.org/abs/2611.32868v1](http://arxiv.org/abs/2611.32868v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Scaling` `Regulation`


### 2. Spoofing Wireless Sensing with Metasurfase-based Physical Deepfakes

**Summary:** Wireless communication networks are expanding from mere information transfer to sensing: in the Integrated Sensing and Communication paradigm, existing infrastructure and signals are reused to capture physical information about the surroundings of de

**Why it matters:** From a security perspective, wireless sensing inherently trusts physical observations of the radio environment.

**Link:** [http://arxiv.org/abs/2611.32386v1](http://arxiv.org/abs/2611.32386v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Scaling` `Regulation`


### 3. OmniAct: One Policy, One Million Embodiments

**Summary:** A single policy that controls diverse robots must not only transfer task knowledge across embodiments, but also adapt its behavior to each robot's capabilities.

**Why it matters:** Existing approaches facilitate transfer through shared action representations, but these representations do not necessarily capture how differences in robot morphology should shape manipulation strate

**Link:** [http://arxiv.org/abs/2611.33158v1](http://arxiv.org/abs/2611.33158v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Robotics`


### 4. The Reliability Function of Error-Correcting Output Codes with Noisy Binary Classifiers

**Summary:** Error-correcting output coding (ECOC) builds a multi-class classifier from binary classifiers.

**Why it matters:** We study the excess error rate of ECOC over the Bayes (MAP) classifier when each binary classifier outputs a posterior estimate whose log-odds is corrupted by Gaussian noise.

**Link:** [http://arxiv.org/abs/2611.33068v1](http://arxiv.org/abs/2611.33068v1) | Source: arXiv

**Confidence:** MED | **Tags:** `DeFi`


### 5. PORTA: Systematic Discovery of Vulnerabilities in Identity Brokers

**Summary:** Identity brokers such as Keycloak, Vault, and Dex translate authentication proofs from an upstream identity provider into sessions for downstream services.

**Why it matters:** Due to their central role in authentication and trust mediation, a single vulnerability in a broker compromises every downstream service behind it.

**Link:** [http://arxiv.org/abs/2611.33015v1](http://arxiv.org/abs/2611.33015v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Security` `DeFi`


## Deep Cuts

### 1. One Style Fits All? Cultural Values Embedded in Conversational AI via a People-Pleasing Lens

**Summary:** Conversational AI systems trained on large-scale web corpora inevitably encode the cultural values and interactional norms embedded in their training data, yet our understanding of how deployed LLMs reflect or reinforce culture-specific social expect

**Why it matters:** This study examined how supportive versus challenging chatbot interaction styles shape user experience and continuance intention, and whether people-pleasing tendency (PPT) moderates these effects acr

**Link:** [http://arxiv.org/abs/2611.32939v1](http://arxiv.org/abs/2611.32939v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 2. Red-Teaming a Sovereign LLM, Its Reasoning and Its Training Stages

**Summary:** Open-weight large language models (LLMs) are increasingly deployed for applications with sensitive information.

**Why it matters:** We investigate whether confidentiality instructions in system prompt can protect such information.

**Link:** [http://arxiv.org/abs/2611.32710v1](http://arxiv.org/abs/2611.32710v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM` `Reasoning`


### 3. Temporal Conditioning for Human Behavioral Cloning in Chess

**Summary:** Behavioral cloning models in chess typically predict human moves from board states while ignoring temporal inputs such as the remaining clock.

**Why it matters:** However, time pressure is a major determinant of human decision-making quality, and temporal state is a missing dimension of human behavioral modeling.

**Link:** [http://arxiv.org/abs/2611.33106v1](http://arxiv.org/abs/2611.33106v1) | Source: arXiv

**Confidence:** MED


### 4. Auditing the Judge: Human-Derived Bias Discovery, Quantification, and Mitigation in LLM Judges

**Summary:** While Large Language Models (LLMs) are increasingly deployed as automated evaluators in evaluation and training pipelines, their judgements are often affected by systematic biases that conflict with human preferences.

**Why it matters:** Although prior work has identified various biases and proposed methods for detecting and mitigating them, less attention has been paid to using human preferences to inform bias identification and miti

**Link:** [http://arxiv.org/abs/2611.33065v1](http://arxiv.org/abs/2611.33065v1) | Source: arXiv

**Confidence:** MED | **Tags:** `LLM`


### 5. Hybrid AI for AI-Native RAN Control: A Functional Perspective

**Summary:** AI-native radio access network (RAN) control involves interdependent decisions across network entities, protocol layers, and timescales.

**Why it matters:** Understanding how AI and conventional methods can jointly support these decisions requires a common basis for comparing their functional roles.

**Link:** [http://arxiv.org/abs/2611.33035v1](http://arxiv.org/abs/2611.33035v1) | Source: arXiv

**Confidence:** MED | **Tags:** `Reasoning`


---
*Generated by [Daily Edge Brief](https://github.com/) on 2026-11-25. Items are ranked by automated relevance scoring; verify before acting.*
