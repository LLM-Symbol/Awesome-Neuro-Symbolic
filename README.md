<p align="center"><img src="assets/cover.jpg" width="100%" alt="Neuro-Symbolic AI meets Foundation Models"></p>

<div align="center">

[![Papers](https://img.shields.io/badge/papers-2275-14213d?style=flat-square)](#contents) [![Benchmarks](https://img.shields.io/badge/benchmarks-247-2a9d8f?style=flat-square)](#sec-t) [![With code](https://img.shields.io/badge/with%20code-642-e4572e?style=flat-square)](#contents) [![Updated](https://img.shields.io/badge/updated-2026--12--16-5c6b88?style=flat-square)](#news) [![LLM-Symbol](https://img.shields.io/badge/series-LLM--Symbol-7b5ea7?style=flat-square)](https://llm-symbol.github.io/) [![BibTeX](https://img.shields.io/badge/BibTeX-references.bib-c08a1e?style=flat-square)](references.bib) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-2a9d8f?style=flat-square)](CONTRIBUTING.md)

</div>

# Awesome Neuro-Symbolic AI

A curated, structured reading list on **neuro-symbolic AI in the era of foundation models**: how large language and multimodal models work with logic, programs, proofs, plans, graphs and constraints, so that their reasoning can be executed, checked and reused.

The list follows the structure of our forthcoming book, ***Foundation Models Meet Reasoning: A Neuro-Symbolic Perspective***. It goes from symbolic representations, through five integration patterns, to tasks, applications and open questions. It also covers the classic neuro-symbolic learning literature and the surveys, benchmarks, tools and venues of the field.

> **2275** papers · **247** benchmarks · **642** with official code · **228** discussed in the book (marked 📖) · last updated 2026-12-16

<a id="news"></a>

## News

- **2026-12** · First public release.

## Browse

<p align="center">
  <a href="#sec-s"><img src="assets/nav/surveys.png" width="23%" alt="Surveys, Position Papers and Books"></a>
  <a href="#sec-h"><img src="assets/nav/foundations.png" width="23%" alt="Foundations: Classic Neuro-Symbolic Learning"></a>
  <a href="#sec-r"><img src="assets/nav/representations.png" width="23%" alt="Symbolic Representations"></a>
  <a href="#sec-a"><img src="assets/nav/integration.png" width="23%" alt="Integration Patterns"></a>
  <br>
  <a href="#sec-t"><img src="assets/nav/benchmarks.png" width="23%" alt="Tasks, Datasets and Benchmarks"></a>
  <a href="#sec-p"><img src="assets/nav/applications.png" width="23%" alt="Applications"></a>
  <a href="#sec-f"><img src="assets/nav/open-questions.png" width="23%" alt="Faithfulness, Verification and Open Questions"></a>
  <a href="#resources"><img src="assets/nav/resources.png" width="23%" alt="Resources"></a>
</p>

## The field at a glance

We group foundation-model-era systems by **where the symbolic computation happens**. The patterns compose: a single system may search over candidate proofs, check them with an external prover, store the lemmas that work, and learn from the verified results.

<p align="center"><img src="assets/figures/patterns.png" width="100%" alt="Five integration patterns"></p>

| Pattern | Where symbolic computation happens | Typical symbolic object | What the symbolic side adds | Papers |
| :--- | :--- | :--- | :--- | ---: |
| [Neural-Simulated Symbolic Reasoning](#sec-a-1) | Inside the model's generated trace | Logical forms, structured steps | Structure and readability; no external guarantee | 81 |
| [Tool-Executed Symbolic Reasoning](#sec-a-2) | In an external engine (solver, interpreter, prover, database, planner) | Formulas, programs, queries, PDDL | Exact execution or checking of the submitted artefact | 531 |
| [Search and Discovery](#sec-a-3) | In an evaluator inside a propose-and-test loop | Equations, proofs, programs | Exploration of large spaces with automatic scoring | 247 |
| [Symbolic Memory and Persistent State](#sec-a-4) | In a store that persists across steps and tasks | Facts, states, skills, lemmas, world models | Reuse, consistency and long-horizon state | 77 |
| [Learning-Time Integration](#sec-a-5) | In training, through rewards or verified data | Verifier outcomes, formal corpora | Symbolic checks absorbed into the weights | 118 |

<p align="center"><img src="assets/figures/timeline.png" width="100%" alt="A short history of neuro-symbolic AI"></p>

<p align="center"><img src="assets/figures/stats.svg" width="100%" alt="Papers by year and by integration pattern"></p>

<a id="contents"></a>

## Contents

<details open>
<summary><b>Show / hide the full table of contents</b></summary>

- [Surveys, Position Papers and Books](#sec-s) · 198
  - [Neuro-Symbolic AI in General](#sec-s-general) · 46
  - [Reasoning with Foundation Models](#sec-s-llm-reasoning) · 27
  - [Formal Mathematics, Autoformalization and Theorem Proving](#sec-s-formal-math) · 16
  - [Program Synthesis and Code Reasoning](#sec-s-program) · 15
  - [Planning and Decision Making](#sec-s-planning) · 14
  - [Knowledge Graphs and Structured Knowledge](#sec-s-kg) · 24
  - [Causal Reasoning](#sec-s-causal) · 11
  - [Symbolic Regression and Scientific Discovery](#sec-s-symbolic-regression) · 6
  - [Tool Use and Agents](#sec-s-tools-agents) · 18
  - [Multimodal and Visual Reasoning](#sec-s-multimodal) · 8
  - [Other Surveys](#sec-s-other) · 13
- [Foundations: Classic Neuro-Symbolic Learning](#sec-h) · 417
  - [Historical Milestones](#sec-h-0) · 42
  - [Differentiable and Probabilistic Logic Programming](#sec-h-1) · 90
  - [Inductive Logic Programming and Rule Learning](#sec-h-2) · 44
  - [Neuro-Symbolic Concept Learning and Visual Reasoning](#sec-h-3) · 65
  - [Neural Theorem Proving and Reasoning over Knowledge Bases](#sec-h-4) · 35
  - [Abductive Learning, Program Induction and Library Learning](#sec-h-5) · 46
  - [Knowledge Infusion and Logic-Constrained Training](#sec-h-6) · 55
  - [Neuro-Symbolic Reinforcement Learning and Programmatic Policies](#sec-h-7) · 40
- [Symbolic Representations](#sec-r) · 278
  - [Formal Reasoning, Verification and Execution](#sec-r-1) · 71
    - [Propositional Logic and SAT](#sec-r-1-1) · 10
    - [First-Order Logic](#sec-r-1-2) · 20
    - [Higher-Order and Typed Logics](#sec-r-1-3) · 21
    - [Programs](#sec-r-1-4) · 20
  - [Structured Environment Grounding](#sec-r-2) · 133
    - [Knowledge Graphs](#sec-r-2-1) · 50
    - [Scene Graphs](#sec-r-2-2) · 22
    - [Spatio-Temporal Representations](#sec-r-2-3) · 26
    - [Causal and Event Representations](#sec-r-2-4) · 18
    - [Executable Physical Representations](#sec-r-2-5) · 17
  - [States, Goals and Actions](#sec-r-3) · 74
    - [PDDL and Action Models](#sec-r-3-1) · 31
    - [Constraint Satisfaction and Optimization](#sec-r-3-2) · 25
    - [Symbolic State and Belief](#sec-r-3-3) · 18
- [Integration Patterns](#sec-a) · 1054
  - [Pattern 1 · Neural-Simulated Symbolic Reasoning](#sec-a-1) · 81
    - [From Natural Language to Explicit Symbolic Traces](#sec-a-1-1) · 34
    - [Grounded Traces in Multimodal Reasoning](#sec-a-1-2) · 47
  - [Pattern 2 · Tool-Executed Symbolic Reasoning](#sec-a-2) · 531
    - [Logic and Constraint Solvers](#sec-a-2-1) · 80
    - [Program Execution and Tool Orchestration](#sec-a-2-2) · 74
    - [Proof Assistants and Formal Verification](#sec-a-2-3) · 120
    - [Structured Query Engines](#sec-a-2-4) · 157
    - [Planning Engines and Replanning](#sec-a-2-5) · 67
    - [Simulation, Optimization and Physical Execution](#sec-a-2-6) · 33
  - [Pattern 3 · Search and Discovery](#sec-a-3) · 247
    - [Symbolic Equation Discovery](#sec-a-3-1) · 48
    - [Formal Proof Search](#sec-a-3-2) · 155
    - [Program and Algorithm Discovery](#sec-a-3-3) · 44
  - [Pattern 4 · Symbolic Memory and Persistent State](#sec-a-4) · 77
    - [Declarative Knowledge Memory](#sec-a-4-1) · 22
    - [Working and State Memory](#sec-a-4-2) · 6
    - [Reusable Artefacts and Skills](#sec-a-4-3) · 28
    - [Symbolic World Models](#sec-a-4-4) · 21
  - [Pattern 5 · Learning-Time Integration](#sec-a-5) · 118
    - [Learning with Symbolic Tools and Formal Environments](#sec-a-5-1) · 52
    - [Verified Symbolic Data and Self-Training](#sec-a-5-2) · 66
- [Tasks, Datasets and Benchmarks](#sec-t) · 367
  - [Logical Inference and Consistency](#sec-t-1) · 122
  - [Mathematical Problem Solving and Theorem Proving](#sec-t-2) · 72
  - [Causal and Counterfactual Reasoning](#sec-t-3) · 30
  - [Symbolic Regression and Scientific Law Discovery](#sec-t-4) · 19
  - [Program Synthesis and Coding](#sec-t-5) · 53
  - [Planning, Constraint Solving and World Modelling](#sec-t-6) · 71
- [Applications](#sec-p) · 120
  - [Scientific Discovery and Formal Knowledge](#sec-p-1) · 14
  - [Medicine and Healthcare](#sec-p-2) · 24
  - [Finance](#sec-p-3) · 13
  - [Law and Regulation](#sec-p-4) · 12
  - [Robotics and Embodied Agents](#sec-p-5) · 22
  - [Education and Tutoring](#sec-p-6) · 10
  - [Enterprise Knowledge and Structured Reasoning](#sec-p-7) · 25
- [Faithfulness, Verification and Open Questions](#sec-f) · 88
- [Resources: venues, tutorials and software](#resources)
- [Related lists](#related-lists)
- [Contributing](#contributing) · [Citation](#citation) · [Contact](#contact)

</details>

**Legend.** `Venue Year` · **Short name**: title · [paper] [code] [project] · 📖 discussed in the book.
Entries are sorted by year, newest first. Each paper is listed once, under its main section; `data/papers.json` keeps up to two section tags per paper.

<a id="sec-s"></a>

---

## <img src="assets/nav/icon-s.png" height="30" align="top" alt=""> Surveys, Position Papers and Books

> Overviews of the field and of its neighbours: neuro-symbolic AI in general, and surveys on logical, mathematical, program, planning, causal and multimodal reasoning with foundation models.

<a id="sec-s-general"></a>

### Neuro-Symbolic AI in General

- **`Communications of the ACM 2026`** Building Intelligent Agents with Neuro-Symbolic Concepts. [[paper](https://arxiv.org/abs/2505.06191)]
- **`Neurosymbolic AI Journal 2026`** **Neuro-Symbolic Frameworks**: Conceptual Characterization and Empirical Comparative Analysis. [[paper](https://arxiv.org/abs/2509.07122)]
- **`Wiley-IEEE Press 2026`** Neurosymbolic AI. [[paper](https://doi.org/10.1002/9781394302406)]
- **`IJCAI 2025`** **Neuro-Symbolic Artificial Intelligence**: A Task-Directed Survey in the Black-Box Models Era. [[paper](https://arxiv.org/abs/2603.03177)] [[code](https://github.com/disi-unibo-nlp/task-oriented-neuro-symbolic)]
- **`IJCAI 2025`** **Neuro-Symbolic Artificial Intelligence**: Towards Improving the Reasoning Abilities of Large Language Models. [[paper](https://arxiv.org/abs/2508.13678)] [[code](https://github.com/NJUAgent/Awesome-LLM-Reasoning-with-NeSy)]
- **`TPAMI 2025`** **Towards Data-and Knowledge-Driven Artificial Intelligence**: A Survey on Neuro-Symbolic Computing. [[paper](https://arxiv.org/abs/2210.15889)]
- **`IOS Press (FAIA 400) 2025`** **NeSy+KG handbook**: Handbook on Neurosymbolic AI and Knowledge Graphs. [[paper](https://doi.org/10.3233/FAIA400)]
- **`arXiv 2025`** **Neuro-Symbolic AI in 2024**: A Systematic Review. [[paper](https://arxiv.org/abs/2501.05435)]
- **`International Convention on Information and Communication Technology, Electronics and Microelectronics 2024`** A Review on Neuro-symbolic AI Improvements to Natural Language Processing. [[paper](https://doi.org/10.1109/MIPRO60963.2024.10569741)]
- **`IEEE TAI 2024`** A Survey on Symbolic Knowledge Distillation of Large Language Models. [[paper](https://arxiv.org/abs/2408.10210)]
- **`IEEE TAI 2024`** A Survey on Verification and Validation, Testing and Evaluations of Neurosymbolic Artificial Intelligence. [[paper](https://arxiv.org/abs/2401.03188)]
- **`Artificial Intelligence 2024`** From Statistical Relational to Neurosymbolic Artificial Intelligence: a Survey. [[paper](https://arxiv.org/abs/2108.11451)]
- **`Semantic Web 2024`** Is Neuro-Symbolic AI Meeting its Promise in Natural Language Processing? A Structured Review. [[paper](https://arxiv.org/abs/2202.12205)]
- **`IEEE Intelligent Systems 2024`** Neurosymbolic Value-Inspired Artificial Intelligence (Why, What, and How). [[paper](https://arxiv.org/abs/2312.09928)]
- **`Studies in Computational Intelligence 2024`** Overview of Neuro-Symbolic Integration Frameworks. [[paper](https://doi.org/10.1007/978-981-97-8171-3_10)]
- **`arXiv 2024`** **Bridging the Gap**: Representation Spaces in Neuro-Symbolic AI. [[paper](https://arxiv.org/abs/2411.04393)]
- **`arXiv 2024`** **Mapping the Neuro-Symbolic AI Landscape by Architectures**: A Handbook on Augmenting Deep Learning Through Symbolic Reasoning. [[paper](https://arxiv.org/abs/2410.22077)]
- **`arXiv 2024`** **Neuro-Symbolic AI**: Explainability, Challenges, and Future Trends. [[paper](https://arxiv.org/abs/2411.04383)]
- **`arXiv 2024`** **Towards Cognitive AI Systems**: a Survey and Prospective on Neuro-Symbolic AI. [[paper](https://arxiv.org/abs/2401.01040)]
- **`Neural Networks 2023`** A Survey on Neural-symbolic Learning Systems. [[paper](https://arxiv.org/abs/2111.08164)]
- **`TKDE 2023`** Informed Machine Learning - A Taxonomy and Survey of Integrating Prior Knowledge into Learning Systems. [[paper](https://doi.org/10.1109/TKDE.2021.3079836)]
- **`AI Review 2023`** **Neurosymbolic AI**: The 3rd Wave. [[paper](https://doi.org/10.1007/s10462-023-10448-w)]
- **`IEEE Intelligent Systems 2023`** Neurosymbolic Artificial Intelligence (Why, What, and How). [[paper](https://arxiv.org/abs/2305.00813)]
- **`ACM CSUR 2023`** Survey of Hallucination in Natural Language Generation. [[paper](https://doi.org/10.1145/3571730)] 📖
- **`IOS Press (FAIA 369) 2023`** **NeSy Compendium**: Compendium of Neurosymbolic Artificial Intelligence. [[paper](https://doi.org/10.3233/FAIA369)]
- **`River Publishers 2023`** **Foundations of Probabilistic Logic Programming**: Languages, Semantics, Inference and Learning. [[paper](https://doi.org/10.1201/9781003427421)]
- **`arXiv 2023`** **Neurosymbolic AI and its Taxonomy**: a survey. [[paper](https://arxiv.org/abs/2305.08876)]
- **`Scientific Reports 2022`** A review of some techniques for inclusion of domain-knowledge into deep neural networks. [[paper](https://doi.org/10.1038/s41598-021-04590-0)]
- **`IJCAI 2022`** Deep Learning with Logical Constraints. [[paper](https://doi.org/10.24963/ijcai.2022/767)]
- **`Machine Learning 2022`** Inductive logic programming at 30. [[paper](https://doi.org/10.1007/s10994-021-06089-1)]
- **`JAIR 2022`** **Inductive logic programming at 30**: a new introduction. [[paper](https://arxiv.org/abs/2008.07912)]
- **`National Science Review 2022`** Neuro-symbolic approaches in artificial intelligence. [[paper](https://doi.org/10.1093/nsr/nwac035)]
- **`AI Magazine 2022`** **Neurocompositional computing**: From the Central Paradox of Cognition to a new generation of AI systems. [[paper](https://doi.org/10.1002/aaai.12065)]
- **`AI Magazine 2022`** **The Third AI Summer**: AAAI Robert S. Engelmore Memorial Lecture. [[paper](https://doi.org/10.1609/aimag.v43i1.19122)]
- **`arXiv 2022`** Survey on Applications of Neurosymbolic Artificial Intelligence. [[paper](https://arxiv.org/abs/2209.12618)]
- **`AI Communications 2021`** **Neuro-Symbolic Artificial Intelligence**: Current Trends. [[paper](https://arxiv.org/abs/2105.05330)]
- **`IOS Press 2021`** **Neuro-Symbolic Artificial Intelligence**: The State of the Art. [[paper](https://doi.org/10.3233/faia342)]
- **`arXiv 2021`** **Neuro-Symbolic AI**: An Emerging Class of AI Workloads and their Characterization. [[paper](https://arxiv.org/abs/2109.06133)] [[code](https://github.com/vacancy/NSCL-PyTorch-Release)]
- **`IJCAI 2020`** From Statistical Relational to Neuro-Symbolic Artificial Intelligence. [[paper](https://doi.org/10.24963/ijcai.2020/688)]
- **`IJCAI 2020`** **Graph Neural Networks Meet Neural-Symbolic Computing**: A Survey and Perspective. [[paper](https://doi.org/10.24963/ijcai.2020/679)]
- **`arXiv 2020`** On the Binding Problem in Artificial Neural Networks. [[paper](https://arxiv.org/abs/2012.05208)]
- **`arXiv 2020`** **Symbolic Logic meets Machine Learning**: A Brief Survey in Infinite Domains. [[paper](https://arxiv.org/abs/2006.08480)]
- **`arXiv 2019`** **Neural-Symbolic Computing**: An Effective Methodology for Principled Integration of Machine Learning and Reasoning. [[paper](https://arxiv.org/abs/1905.06088)]
- **`arXiv 2017`** **Neural-Symbolic Learning and Reasoning**: A Survey and Interpretation. [[paper](https://arxiv.org/abs/1711.03902)]
- **`TPAMI 2013`** **Representation Learning**: A Review and New Perspectives. [[paper](https://doi.org/10.1109/TPAMI.2013.50)] 📖
- **`Science Research Council 1973`** **Artificial Intelligence**: A General Survey.  📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-llm-reasoning"></a>

### Reasoning with Foundation Models

- **`AAAI 2026`** A Survey on LLM Symbolic Reasoning. [[paper](https://openreview.net/forum?id=L3zwjjdI1x)]
- **`CCIS 2026`** **Advancing Reasoning in Large Language Models**: Promising Methods and Approaches. [[paper](https://arxiv.org/abs/2502.03671)]
- **`TPAMI 2026`** **From System 1 to System 2**: A Survey of Reasoning Large Language Models. [[paper](https://arxiv.org/abs/2502.17419)] [[code](https://github.com/zzli2022/Awesome-System2-Reasoning-LLM)]
- **`TPAMI 2026`** **LLM Post-Training**: A Deep Dive Into Reasoning Large Language Models. [[paper](https://arxiv.org/abs/2502.21321)]
- **`ACM CSUR 2026`** Multi-Step Reasoning with Large Language Models, a Survey. [[paper](https://arxiv.org/abs/2407.11511)]
- **`TPAMI 2026`** **Reasoning Language Models**: A Blueprint. [[paper](https://arxiv.org/abs/2501.11223)]
- **`Sci. China Inf. Sci. 2026`** **Towards Reasoning Era**: A Survey of Long Chain-of-Thought for Reasoning Large Language Models. [[paper](https://arxiv.org/abs/2503.09567)]
- **`TMLR 2026`** **Wiring the 'Why'**: A Unified Taxonomy and Survey of Abductive Reasoning in LLMs. [[paper](https://arxiv.org/abs/2604.08016)]
- **`IJCAI 2025`** **Empowering LLMs with Logical Reasoning**: A Comprehensive Survey. [[paper](https://arxiv.org/abs/2502.15652)]
- **`TMLR 2025`** **From Reasoning to Learning**: A Survey on Hypothesis Discovery and Rule Learning with Large Language Models. [[paper](https://arxiv.org/abs/2505.21935)]
- **`ACM CSUR 2025`** **Survey on Factuality in Large Language Models**: Knowledge, Retrieval and Domain-Specificity. [[paper](https://arxiv.org/abs/2310.07521)]
- **`LMPL 2025`** **Position**: Vibe Coding Needs Vibe Reasoning: Improving Vibe Coding with Formal Verification. [[paper](https://arxiv.org/abs/2511.00202)]
- **`arXiv 2025`** A Survey on Post-training of Large Language Models. [[paper](https://arxiv.org/abs/2503.06072)]
- **`arXiv 2025`** **LLM Inference Enhanced by External Knowledge**: A Survey. [[paper](https://arxiv.org/abs/2505.24377)] [[code](https://github.com/MiuLab/KG-Survey)]
- **`arXiv 2025`** **Logical Reasoning in Large Language Models**: A Survey. [[paper](https://arxiv.org/abs/2502.09100)]
- **`arXiv 2025`** **Towards Large Reasoning Models**: A Survey of Reinforced Reasoning with Large Language Models. [[paper](https://arxiv.org/abs/2501.09686)]
- **`Logics and Type Systems in Theory and Practice 2024`** **Learning Guided Automated Reasoning**: A Brief Survey. [[paper](https://arxiv.org/abs/2403.04017)]
- **`ACM CSUR 2024`** Natural Language Reasoning, A Survey. [[paper](https://arxiv.org/abs/2303.14725)] [[code](https://github.com/FreedomIntelligence/ReasoningNLP)]
- **`ACL 2024`** Navigate through Enigmatic Labyrinth A Survey of Chain of Thought Reasoning: Advances, Frontiers and Future. [[paper](https://aclanthology.org/2024.acl-long.65/)] [[code](https://github.com/zchuz/CoT-Reasoning-Survey)]
- **`EMNLP 2024`** **Puzzle Solving using Reasoning of Large Language Models**: A Survey. [[paper](https://arxiv.org/abs/2402.11291)]
- **`arXiv 2024`** A Survey on LLM Inference-Time Self-Improvement. [[paper](https://arxiv.org/abs/2412.14352)]
- **`ACL 2023`** **Reasoning with Language Model Prompting**: A Survey. [[paper](https://aclanthology.org/2023.acl-long.294/)] [[code](https://github.com/zjunlp/Prompt4ReasoningPapers)]
- **`Findings ACL 2023`** **Towards Reasoning in Large Language Models**: A Survey. [[paper](https://arxiv.org/abs/2212.10403)] [[code](https://github.com/jeffhj/LM-reasoning)]
- **`arXiv 2023`** A Survey of Reasoning with Foundation Models. [[paper](https://arxiv.org/abs/2312.11562)] [[code](https://github.com/reasoning-survey/Awesome-Reasoning-Foundation-Models)]
- **`arXiv 2023`** Logical Reasoning over Natural Language as Knowledge Representation: A Survey. [[paper](https://arxiv.org/abs/2303.12023)] [[code](https://github.com/zongliny/lrnl-bench)]
- **`Applied Intelligence 2021`** Modular design patterns for hybrid learning and reasoning systems. [[paper](https://arxiv.org/abs/2102.11965)]
- **`Machine Learning 2013`** From machine learning to machine reasoning. [[paper](https://arxiv.org/abs/1102.1808)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-formal-math"></a>

### Formal Mathematics, Autoformalization and Theorem Proving

- **`ACM CSUR 2026`** A Survey on Large Language Models for Mathematical Reasoning. [[paper](https://arxiv.org/abs/2506.08446)]
- **`AAAI 2026`** Towards a Common Framework for Autoformalization. [[paper](https://arxiv.org/abs/2509.09810)]
- **`arXiv 2026`** **Artificial Intelligence for Mathematical Reasoning**: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery. [[paper](https://arxiv.org/abs/2606.08728)]
- **`Preprint 2026`** **Theory-Level Autoformalization**: From Isolated Statements to Unified Formal Knowledge Bases. [[paper](https://doi.org/10.2139/ssrn.6922158)]
- **`Findings ACL 2025`** A Survey of Mathematical Reasoning in the Era of Multimodal Large Language Model: Benchmark, Method & Challenges. [[paper](https://aclanthology.org/2025.findings-acl.614/)]
- **`ACM CSUR 2025`** **Mathematical Language Models**: A Survey. [[paper](https://arxiv.org/abs/2312.07622)]
- **`arXiv 2025`** A Survey on Mathematical Reasoning and Optimization with Large Language Models. [[paper](https://arxiv.org/abs/2503.17726)]
- **`arXiv 2025`** **Autoformalization in the Era of Large Language Models**: A Survey. [[paper](https://arxiv.org/abs/2505.23486)]
- **`COLM 2024`** A Survey on Deep Learning for Theorem Proving. [[paper](https://arxiv.org/abs/2404.09939)] [[code](https://github.com/zhaoyu-li/DL4TP)]
- **`European Journal for Philosophy of Science 2024`** **Theorem proving in artificial neural networks**: new frontiers in mathematical AI. [[paper](https://doi.org/10.1007/s13194-024-00569-6)]
- **`EACL 2024 SRW`** **Large Language Models for Mathematical Reasoning**: Progresses and Challenges. [[paper](https://aclanthology.org/2024.eacl-srw.17/)]
- **`arXiv 2024`** **Formal Mathematical Reasoning**: A New Frontier in AI. [[paper](https://arxiv.org/abs/2412.16075)]
- **`ACL 2023`** A Survey of Deep Learning for Mathematical Reasoning. [[paper](https://aclanthology.org/2023.acl-long.817/)] [[code](https://github.com/lupantech/dl4math)]
- **`CADE 2021`** Towards the Automatic Mathematician. [[paper](https://doi.org/10.1007/978-3-030-79876-5_2)]
- **`CICM 2020`** A Promising Path Towards Autoformalization and General Artificial Intelligence. [[paper](https://doi.org/10.1007/978-3-030-53518-6_1)]
- **`CICM 2020`** A Survey of Languages for Formalizing Mathematics. [[paper](https://arxiv.org/abs/2005.12876)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-program"></a>

### Program Synthesis and Code Reasoning

- **`ACM TOSEM 2026`** A Survey on Large Language Models for Code Generation. [[paper](https://arxiv.org/abs/2406.00515)]
- **`IEEE TEVC 2025`** **Evolutionary Computation in the Era of Large Language Model**: Survey and Roadmap. [[paper](https://arxiv.org/abs/2401.10034)]
- **`arXiv 2025`** A Survey on Code Generation with LLM-based Agents. [[paper](https://arxiv.org/abs/2508.00083)]
- **`arXiv 2025`** **Code to Think, Think to Code**: A Survey on Code-Enhanced Reasoning and Reasoning-Driven Code Intelligence in LLMs. [[paper](https://arxiv.org/abs/2502.19411)] [[code](https://github.com/dayuyang1999/awesome-code-reasoning)]
- **`arXiv 2025`** Dafny as Verification-Aware Intermediate Language for Code Generation. [[paper](https://arxiv.org/abs/2501.06283)]
- **`ACM TOSEM 2024`** **Large Language Models for Software Engineering**: A Systematic Literature Review. [[paper](https://arxiv.org/abs/2308.10620)] [[code](https://github.com/xinyi-hou/LLM4SE_SLR)]
- **`TMLR 2024`** **Unifying the Perspectives of NLP and Software Engineering**: A Survey on Language Models for Code. [[paper](https://arxiv.org/abs/2311.07989)] [[code](https://github.com/codefuse-ai/Awesome-Code-LLM)]
- **`arXiv 2024`** Enhancing Code LLMs with Reinforcement Learning in Code Generation: A Survey. [[paper](https://arxiv.org/abs/2412.20367)]
- **`arXiv 2024`** **If LLM Is the Wizard, Then Code Is the Wand**: A Survey on How Code Empowers Large Language Models to Serve as Intelligent Agents. [[paper](https://arxiv.org/abs/2401.00812)]
- **`arXiv 2024`** Towards Compositionally Generalizable Semantic Parsing in Large Language Models: A Survey. [[paper](https://arxiv.org/abs/2404.13074)]
- **`FnT Prog. Lang. 2021`** Neurosymbolic Programming. [[paper](https://doi.org/10.1561/2500000049)]
- **`arXiv 2021`** **Toward Code Generation**: A Survey and Lessons from Semantic Parsing. [[paper](https://arxiv.org/abs/2105.03317)]
- **`ACM CSUR 2018`** A Survey of Machine Learning for Big Code and Naturalness. [[paper](https://arxiv.org/abs/1709.06182)]
- **`arXiv 2018`** Recent Advances in Neural Program Synthesis. [[paper](https://arxiv.org/abs/1802.02353)]
- **`FnT Prog. Lang. 2017`** Program Synthesis. [[paper](https://doi.org/10.1561/2500000010)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-planning"></a>

### Planning and Decision Making

- **`arXiv 2026`** **Large Language Models for Operations Research**: A Comprehensive Survey. [[paper](https://arxiv.org/abs/2605.20849)] [[code](https://github.com/xianchaoxiu/LLM4OR)]
- **`IEEE/ASME Transactions on Mechatronics 2025`** **A Survey of Optimization-Based Task and Motion Planning**: From Classical to Learning Approaches. [[paper](https://arxiv.org/abs/2404.02817)]
- **`Findings of ACL 2025`** **LLMs as Planning Formalizers**: A Survey for Leveraging Large Language Models to Construct Automated Planning Models. [[paper](https://arxiv.org/abs/2503.18971)]
- **`ACL 2025`** **PlanGenLLMs**: A Modern Survey of LLM Planning Capabilities. [[paper](https://aclanthology.org/2025.acl-long.958/)]
- **`arXiv 2025`** A Survey on Large Language Models for Automated Planning. [[paper](https://arxiv.org/abs/2502.12435)]
- **`arXiv 2025`** **Large Language Models for Planning**: A Comprehensive and Systematic Survey. [[paper](https://arxiv.org/abs/2505.19683)]
- **`arXiv 2025`** **PLANET**: A Collection of Benchmarks for Evaluating LLMs' Planning Capabilities. [[paper](https://arxiv.org/abs/2504.14773)]
- **`IEEE TAI 2024`** **Neurosymbolic Reinforcement Learning and Planning**: A Survey. [[paper](https://doi.org/10.1109/tai.2023.3311428)]
- **`ICAPS 2024`** On the Prospects of Incorporating Large Language Models (LLMs) in Automated Planning and Scheduling (APS). [[paper](https://arxiv.org/abs/2401.02500)]
- **`arXiv 2024`** Introduction to AI Planning. [[paper](https://arxiv.org/abs/2412.11642)]
- **`arXiv 2024`** **LASP**: Surveying the State-of-the-Art in Large Language Model-Assisted AI Planning. [[paper](https://arxiv.org/abs/2409.01806)]
- **`arXiv 2024`** **Understanding the planning of LLM agents**: A survey. [[paper](https://arxiv.org/abs/2402.02716)]
- **`TPLP 2022`** **Answer Set Planning**: A Survey. [[paper](https://arxiv.org/abs/2202.05793)]
- **`Synthesis Lectures on AI and ML 2019`** **PDDL book**: An Introduction to the Planning Domain Definition Language. [[paper](https://doi.org/10.1007/978-3-031-01584-7)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-kg"></a>

### Knowledge Graphs and Structured Knowledge

- **`Dagstuhl Reports 2025`** **(Actual) Neurosymbolic AI**: Combining Deep Learning and Knowledge Graphs (Dagstuhl Seminar 25291). [[paper](https://doi.org/10.4230/DagRep.15.7.53)]
- **`Journal of Web Semantics 2025`** **Knowledge Graphs, Large Language Models, and Hallucinations**: An NLP Perspective. [[paper](https://doi.org/10.1016/j.websem.2024.100844)]
- **`EMNLP 2025`** Large Language Models Meet Knowledge Graphs for Question Answering: Synthesis and Opportunities. [[paper](https://arxiv.org/abs/2505.20099)] [[code](https://github.com/machuangtao/LLM-KG4QA)] [[project](https://machuangtao.github.io/LLM-KG4QA/survey-emnlp25)]
- **`SIGKDD Explorations 2025`** **Neural-Symbolic Reasoning over Knowledge Graphs**: A Survey from a Query Perspective. [[paper](https://arxiv.org/abs/2412.10390)]
- **`IEEE TNNLS 2025`** **Neurosymbolic AI for Reasoning over Knowledge Graphs**: A Survey. [[paper](https://arxiv.org/abs/2302.07200)]
- **`arXiv 2025`** Dealing with Inconsistency for Reasoning over Knowledge Graphs: A Survey. [[paper](https://arxiv.org/abs/2502.19023)]
- **`arXiv 2025`** **LLM-empowered knowledge graph construction**: A survey. [[paper](https://arxiv.org/abs/2510.20345)]
- **`NAACL 2024`** **Can Knowledge Graphs Reduce Hallucinations in LLMs? **: A Survey. [[paper](https://arxiv.org/abs/2311.07914)]
- **`ICKG 2024`** **Knowledge Graph Reasoning with Logics and Embeddings**: Survey and Perspective. [[paper](https://arxiv.org/abs/2202.07412)]
- **`TKDE 2024`** **Large Language Models on Graphs**: A Comprehensive Survey. [[paper](https://arxiv.org/abs/2312.02783)]
- **`World Wide Web Journal 2024`** **LLMs for knowledge graph construction and reasoning**: recent capabilities and future opportunities. [[paper](https://arxiv.org/abs/2305.13168)] [[code](https://github.com/zjunlp/autokg)]
- **`LREC 2024`** Multi-perspective Improvement of Knowledge Graph Completion with Large Language Models. [[paper](https://arxiv.org/abs/2403.01972)]
- **`TKDE 2024`** **Unifying Large Language Models and Knowledge Graphs**: A Roadmap. [[paper](https://arxiv.org/abs/2306.08302)]
- **`arXiv 2024`** **A short Survey**: Exploring knowledge graph-based neural-symbolic system from application perspective. [[paper](https://arxiv.org/abs/2405.03524)]
- **`arXiv 2024`** **Graph Retrieval-Augmented Generation**: A Survey. [[paper](https://arxiv.org/abs/2408.08921)] [[code](https://github.com/pengboci/GraphRAG-Survey)]
- **`arXiv 2024`** Retrieval-Augmented Generation with Graphs (GraphRAG). [[paper](https://arxiv.org/abs/2501.00309)]
- **`TGDK 2023`** **Large Language Models and Knowledge Graphs**: Opportunities and Challenges. [[paper](https://arxiv.org/abs/2308.06374)]
- **`Neurosymbolic AI Journal 2023`** **Neuro-Symbolic RDF and Description Logic Reasoners**: The State-Of-The-Art and Challenges. [[paper](https://arxiv.org/abs/2308.04814)]
- **`KONVENS Workshop 2023`** **Answer Candidate Type Selection**: Text-To-Text Language Model for Closed Book Question Answering Meets Knowledge Graphs. [[paper](https://arxiv.org/abs/2310.07008)]
- **`arXiv 2023`** **Neural Graph Reasoning**: Complex Logical Query Answering Meets Graph Databases. [[paper](https://arxiv.org/abs/2303.14617)]
- **`IEEE TNNLS 2022`** **A Survey on Knowledge Graphs**: Representation, Acquisition and Applications. [[paper](https://arxiv.org/abs/2002.00388)]
- **`ACM CSUR 2021`** Knowledge Graphs. [[paper](https://arxiv.org/abs/2003.02320)]
- **`AI Open 2021`** Neural, symbolic and neural-symbolic reasoning on knowledge graphs. [[paper](https://doi.org/10.1016/j.aiopen.2021.03.001)]
- **`AI Open 2021`** Neural-Symbolic Reasoning on Knowledge Graphs. [[paper](https://arxiv.org/abs/2010.05446)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-causal"></a>

### Causal Reasoning

- **`Findings EMNLP 2026`** **Contextual Causality with Large Language Models**: A Survey. [[paper](https://aclanthology.org/2026.findings-emnlp.493/)]
- **`PAKDD 2025`** A Survey on Enhancing Causal Reasoning Ability of Large Language Models. [[paper](https://arxiv.org/abs/2503.09326)]
- **`Findings NAACL 2025`** **Causal Inference with Large Language Model**: A Survey. [[paper](https://aclanthology.org/2025.findings-naacl.327/)]
- **`Findings NAACL 2025`** **Large Language Models and Causal Inference in Collaboration**: A Survey. [[paper](https://arxiv.org/abs/2403.09606)]
- **`IJCAI 2025`** **Large Language Models for Causal Discovery**: Current Landscape and Future Directions. [[paper](https://arxiv.org/abs/2402.11068)]
- **`arXiv 2025`** **Causal MAS**: A Survey of Large Language Model Architectures for Discovery and Effect Estimation. [[paper](https://arxiv.org/abs/2509.00987)]
- **`TMLR 2024`** **Causal Reasoning and Large Language Models**: Opening a New Frontier for Causality. [[paper](https://arxiv.org/abs/2305.00050)] [[code](https://github.com/py-why/pywhy-llm)]
- **`arXiv 2024`** A Critical Review of Causal Reasoning Benchmarks for Large Language Models. [[paper](https://arxiv.org/abs/2407.08029)]
- **`arXiv 2024`** Causality for Large Language Models. [[paper](https://arxiv.org/abs/2410.15319)]
- **`Proceedings of the IEEE 2021`** Towards Causal Representation Learning. [[paper](https://arxiv.org/abs/2102.11107)]
- **`MIT Press 2017`** **Elements of Causal Inference**: Foundations and Learning Algorithms. [[paper](https://mitpress.mit.edu/books/elements-causal-inference)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-symbolic-regression"></a>

### Symbolic Regression and Scientific Discovery

- **`arXiv 2026`** Are you sure? A Comprehensive and Comprehensible Survey of Uncertainty Quantification in Symbolic Regression. [[paper](https://arxiv.org/abs/2606.06567)]
- **`EMNLP 2025`** **From Automation to Autonomy**: A Survey on Large Language Models in Scientific Discovery. [[paper](https://aclanthology.org/2025.emnlp-main.895/)] [[code](https://github.com/HKUST-KnowComp/Awesome-LLM-Scientific-Discovery)]
- **`arXiv 2025`** A Survey on Hypothesis Generation for Scientific Discovery in the Era of Large Language Models. [[paper](https://arxiv.org/abs/2504.05496)]
- **`arXiv 2025`** **LLM4SR**: A Survey on Large Language Models for Scientific Research. [[paper](https://arxiv.org/abs/2501.04306)] [[code](https://github.com/du-nlp-lab/LLM4SR)]
- **`AI Review 2024`** **Interpretable Scientific Discovery with Symbolic Regression**: A Review. [[paper](https://arxiv.org/abs/2211.10873)]
- **`Nature 2023`** Scientific discovery in the age of artificial intelligence. [[paper](https://doi.org/10.1038/s41586-023-06221-2)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-tools-agents"></a>

### Tool Use and Agents

- **`TMLR 2026`** **A Survey of Agent Memory in the Second Half**: Towards Self-Evolving and Long-Horizon Agents. [[paper](https://arxiv.org/abs/2602.06052)] [[code](https://github.com/AgentMemoryWorld/Awesome-Agent-Memory)]
- **`ACM Comput. Surv. 2026`** A Survey on Employing Large Language Models for Text-to-SQL Tasks. [[paper](https://arxiv.org/abs/2407.15186)]
- **`arXiv 2026`** **Agent Skills for Large Language Models**: Architecture, Acquisition, Security, and the Path Forward. [[paper](https://arxiv.org/abs/2602.12430)]
- **`arXiv 2026`** **Neuro-Symbolic Agents for Regulated Process Automation**: Challenges and Research Agenda. [[paper](https://arxiv.org/abs/2606.13405)]
- **`arXiv 2026`** **SoK**: Agentic Skills - Beyond Tool Use in LLM Agents. [[paper](https://arxiv.org/abs/2602.20867)] [[project](https://delong-l.github.io/papers/agentic-skills/)]
- **`TKDE 2025`** **A Survey of Text-to-SQL in the Era of LLMs**: Where Are We, and Where Are We Going?. [[paper](https://arxiv.org/abs/2408.05109)] [[code](https://github.com/hkustdial/nl2sql_handbook)]
- **`ACM Trans. Inf. Syst. 2025`** A Survey on the Memory Mechanism of Large Language Model-based Agents. [[paper](https://arxiv.org/abs/2404.13501)] [[code](https://github.com/nuster1128/LLM_Agent_Memory_Survey)]
- **`TKDE 2025`** **Next-Generation Database Interfaces**: A Survey of LLM-Based Text-to-SQL. [[paper](https://arxiv.org/abs/2406.08426)]
- **`ACM CSUR 2025`** Tool Learning with Foundation Models. [[paper](https://arxiv.org/abs/2304.08354)]
- **`Front. Comput. Sci. 2025`** **Tool Learning with Large Language Models**: A Survey. [[paper](https://arxiv.org/abs/2405.17935)]
- **`arXiv 2025`** **Empowering Multimodal LLMs with External Tools**: A Comprehensive Survey. [[paper](https://arxiv.org/abs/2508.10955)]
- **`Front. Comput. Sci. 2024`** A Survey on Large Language Model based Autonomous Agents. [[paper](https://arxiv.org/abs/2308.11432)] [[code](https://github.com/Paitesanshi/LLM-Agent-Survey)]
- **`TMLR 2024`** **CoALA**: Cognitive Architectures for Language Agents. [[paper](https://arxiv.org/abs/2309.02427)] [[code](https://github.com/ysymyth/awesome-language-agents)]
- **`COLM 2024`** What Are Tools Anyway? A Survey from the Language Model Perspective. [[paper](https://arxiv.org/abs/2403.15452)]
- **`arXiv 2024`** **Converging Paradigms**: The Synergy of Symbolic and Connectionist AI in LLM-Empowered Autonomous Agents. [[paper](https://arxiv.org/abs/2407.08516)]
- **`arXiv 2024`** **LLM With Tools**: A Survey. [[paper](https://arxiv.org/abs/2409.18807)]
- **`TMLR 2023`** **Augmented Language Models**: a Survey. [[paper](https://arxiv.org/abs/2302.07842)]
- **`arXiv 2023`** **The Rise and Potential of Large Language Model Based Agents**: A Survey. [[paper](https://arxiv.org/abs/2309.07864)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-multimodal"></a>

### Multimodal and Visual Reasoning

- **`arXiv 2025`** **Multimodal Chain-of-Thought Reasoning**: A Comprehensive Survey. [[paper](https://arxiv.org/abs/2503.12605)] [[code](https://github.com/yaotingwangofficial/Awesome-MCoT)]
- **`arXiv 2025`** **Multimodal Spatial Reasoning in the Large Model Era**: A Survey and Benchmarks. [[paper](https://arxiv.org/abs/2510.25760)] [[code](https://github.com/zhengxuJosh/Awesome-Multimodal-Spatial-Reasoning)]
- **`arXiv 2025`** **Perception, Reason, Think, and Plan**: A Survey on Large Multimodal Reasoning Models. [[paper](https://arxiv.org/abs/2505.04921)] [[code](https://github.com/HITsz-TMG/Awesome-Large-Multimodal-Reasoning-Models)]
- **`arXiv 2025`** Why Reasoning Matters? A Survey of Advancements in Multimodal Reasoning (v1). [[paper](https://arxiv.org/abs/2504.03151)]
- **`Neurocomputing 2024`** **Scene Graph Generation**: A Comprehensive Survey. [[paper](https://arxiv.org/abs/2201.00443)]
- **`arXiv 2024`** Exploring the Reasoning Abilities of Multimodal Large Language Models (MLLMs): A Comprehensive Survey on Emerging Trends in Multimodal Reasoning. [[paper](https://arxiv.org/abs/2401.06805)]
- **`TPAMI 2023`** **A Comprehensive Survey of Scene Graphs**: Generation and Application. [[paper](https://arxiv.org/abs/2104.01111)]
- **`arXiv 2021`** **Neuro-Symbolic VQA**: A review from the perspective of AGI desiderata. [[paper](https://arxiv.org/abs/2104.06365)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-s-other"></a>

### Other Surveys

- **`IJCAI 2025`** **A Survey of Optimization Modeling Meets LLMs**: Progress and Future Directions. [[paper](https://arxiv.org/abs/2508.10047)]
- **`Qeios 2025`** Challenges and Paths Towards AI for Software Engineering. [[paper](https://arxiv.org/abs/2503.22625)]
- **`arXiv 2024`** The Fusion of Large Language Models and Formal Methods for Trustworthy AI Agents: A Roadmap. [[paper](https://arxiv.org/abs/2412.06512)]
- **`EVAL4NLP Workshop 2020`** A survey on Recognizing Textual Entailment as an NLP Evaluation. [[paper](https://aclanthology.org/2020.eval4nlp-1.10/)]
- **`arXiv 2020`** **Abduction and Argumentation for Explainable Machine Learning**: A Position Survey. [[paper](https://arxiv.org/abs/2010.12896)]
- **`Foundations and Trends® in Programming Languages 2019`** **QED at Large**: A Survey of Engineering of Formally Verified Software. [[paper](https://arxiv.org/abs/2003.06458)]
- **`arXiv 2019`** **Recent Advances in Natural Language Inference**: A Survey of Benchmarks, Resources, and Approaches. [[paper](https://arxiv.org/abs/1904.01172)]
- **`IJCAI 2018`** **The Facets of Artificial Intelligence**: A Framework to Track the Evolution of AI. [[paper](https://doi.org/10.24963/ijcai.2018/718)]
- **`arXiv 2018`** Verification for Machine Learning, Autonomy, and Neural Networks Survey. [[paper](https://arxiv.org/abs/1810.01989)]
- **`*SEM/SemEval 2017`** Learning to Solve Geometry Problems from Natural Language Demonstrations in Textbooks. [[paper](https://aclanthology.org/S17-1029/)]
- **`Frontiers in Robotics and AI 2017`** Symbolic, Distributed, and Distributional Representations for Natural Language Processing in the Era of Deep Learning: A Survey. [[paper](https://arxiv.org/abs/1702.00764)]
- **`ACL Workshop 2017`** **An overview of Natural Language Inference Data Collection**: The way forward?. [[paper](https://aclanthology.org/W17-7203/)]
- **`ALTA 2006`** **Questions require an answer**: A deductive perspective on questions and answers. [[paper](https://aclanthology.org/U06-1016/)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h"></a>

---

## <img src="assets/nav/icon-h.png" height="30" align="top" alt=""> Foundations: Classic Neuro-Symbolic Learning

> Work from before and alongside foundation models that made logic, rules and programs part of learning itself. Much of today's tool- and verifier-based work builds on these ideas.

<a id="sec-h-0"></a>

### Historical Milestones

- **`ICLR 2024`** **MetaGPT**: Meta Programming for A Multi-Agent Collaborative Framework. [[paper](https://arxiv.org/abs/2308.00352)] [[code](https://github.com/FoundationAgents/MetaGPT)] 📖
- **`NeurIPS 2023`** **Toolformer**: Language Models Can Teach Themselves to Use Tools. [[paper](https://arxiv.org/abs/2302.04761)] 📖
- **`NeurIPS 2022`** **Chinchilla**: Training Compute-Optimal Large Language Models. [[paper](https://arxiv.org/abs/2203.15556)] 📖
- **`ACL 2022`** **TruthfulQA**: Measuring How Models Mimic Human Falsehoods. [[paper](https://aclanthology.org/2022.acl-long.229/)] [[code](https://github.com/sylinrl/TruthfulQA)] 📖
- **`arXiv 2021`** On the Opportunities and Risks of Foundation Models. [[paper](https://arxiv.org/abs/2108.07258)] [[project](https://crfm.stanford.edu/report.html)] 📖
- **`NeurIPS 2020`** **GPT-3**: Language Models are Few-Shot Learners. [[paper](https://arxiv.org/abs/2005.14165)] [[code](https://github.com/openai/gpt-3)] 📖
- **`arXiv 2020`** Scaling Laws for Neural Language Models. [[paper](https://arxiv.org/abs/2001.08361)] 📖
- **`Behavioral and Brain Sciences 2017`** Building Machines That Learn and Think Like People. [[paper](https://doi.org/10.1017/S0140525X16001837)] 📖
- **`NeurIPS 2012`** **AlexNet**: ImageNet Classification with Deep Convolutional Neural Networks. [[paper](https://proceedings.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)] 📖
- **`Cognitive Computation 2009`** **Hyperdimensional Computing**: An Introduction to Computing in Distributed Representation with High-Dimensional Random Vectors. [[paper](https://doi.org/10.1007/s12559-009-9009-8)]
- **`Springer (Cognitive Technologies) 2009`** Neural-Symbolic Cognitive Reasoning. [[paper](https://doi.org/10.1007/978-3-540-73246-4)]
- **`Cambridge University Press 2009`** **The Quest for Artificial Intelligence**: A History of Ideas and Achievements. [[paper](https://doi.org/10.1017/CBO9780511819346)] 📖
- **`Theoretical Computer Science 2007`** **Connectionist modal logic**: Representing modalities in neural networks. [[paper](https://doi.org/10.1016/j.tcs.2006.10.023)] [[code](https://github.com/rkirsling/modallogic)]
- **`MIT Press 2007`** Introduction to Statistical Relational Learning. [[paper](https://doi.org/10.7551/mitpress/7432.001.0001)] 📖
- **`AAAI 2006`** Knowledge Infusion. [[paper](https://dl.acm.org/doi/10.5555/1597348.1597438)]
- **`arXiv 2005`** Dimensions of Neural-symbolic Integration - A Structured Survey. [[paper](https://arxiv.org/abs/cs/0511042)]
- **`Journal of Applied Logic 2004`** Logic programs and connectionist networks. [[paper](https://doi.org/10.1016/j.jal.2004.03.002)]
- **`arXiv 2004`** **VSA**: Vector Symbolic Architectures answer Jackendoff's challenges for cognitive neuroscience. [[paper](https://arxiv.org/abs/cs/0412059)]
- **`Springer (Perspectives in Neural Computing) 2002`** **Neural-Symbolic Learning Systems**: Foundations and Applications. [[paper](https://doi.org/10.1007/978-1-4471-0211-3)]
- **`Artificial Intelligence 2001`** **Symbolic knowledge extraction from trained neural networks**: A sound approach. [[paper](https://doi.org/10.1016/s0004-3702(00)00077-1)]
- **`Applied Intelligence 1999`** **CILP**: The Connectionist Inductive Learning and Logic Programming System. [[paper](https://doi.org/10.1023/a:1008328630915)]
- **`NeurIPS 1995`** **TREPAN**: Extracting Tree-Structured Representations of Trained Networks. [[paper](https://proceedings.neurips.cc/paper_files/paper/1995/hash/45f31d16b1058d586fc3be7207b58053-Abstract.html)]
- **`IEEE Transactions on Neural Networks 1995`** **HRR**: Holographic reduced representations. [[paper](https://doi.org/10.1109/72.377968)]
- **`KBS 1995`** Survey and critique of techniques for extracting rules from trained artificial neural networks. [[paper](https://doi.org/10.1016/0950-7051(96)81920-4)]
- **`Artificial Intelligence 1994`** **KBANN**: Knowledge-Based Artificial Neural Networks. [[paper](https://doi.org/10.1016/0004-3702(94)90105-8)] 📖
- **`Machine Learning 1993`** Extracting refined rules from knowledge-based neural networks. [[paper](https://doi.org/10.1023/a:1022683529158)]
- **`Behavioral and Brain Sciences 1993`** **From simple associations to systematic reasoning**: A connectionist representation of rules, variables and dynamic bindings using temporal synchrony. [[paper](https://doi.org/10.1017/s0140525x00030910)]
- **`Neural Computation 1991`** Symmetric neural networks and propositional logic satisfiability. [[paper](https://doi.org/10.1162/neco.1991.3.2.282)]
- **`Artificial Intelligence 1990`** Mapping part-whole hierarchies into connectionist networks. [[paper](https://doi.org/10.1016/0004-3702(90)90004-j)]
- **`Artificial Intelligence 1990`** **RAAM**: Recursive distributed representations. [[paper](https://doi.org/10.1016/0004-3702(90)90005-k)]
- **`Artificial Intelligence 1990`** **TPR**: Tensor product variable binding and the representation of symbolic structures in connectionist systems. [[paper](https://doi.org/10.1016/0004-3702(90)90007-m)]
- **`Physica D 1990`** The Symbol Grounding Problem. [[paper](https://doi.org/10.1016/0167-2789(90)90087-6)] 📖
- **`Proceedings of the IEEE 1989`** A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition. [[paper](https://doi.org/10.1109/5.18626)] 📖
- **`Cognitive Science 1988`** **DCPS**: A distributed connectionist production system. [[paper](https://doi.org/10.1016/0364-0213(88)90029-8)]
- **`Cognition 1988`** **Connectionism and cognitive architecture**: A critical analysis. [[paper](https://doi.org/10.1016/0010-0277(88)90031-5)]
- **`Behavioral and Brain Sciences 1988`** On the Proper Treatment of Connectionism. [[paper](https://doi.org/10.1017/s0140525x00052432)] 📖
- **`Morgan Kaufmann 1988`** **Probabilistic Reasoning in Intelligent Systems**: Networks of Plausible Inference. [[paper](https://doi.org/10.1016/C2009-0-27609-4)] 📖
- **`Communications of the ACM 1976`** **Computer Science as Empirical Inquiry**: Symbols and Search. [[paper](https://doi.org/10.1145/360018.360022)] 📖
- **`Elsevier 1976`** **Computer-Based Medical Consultations**: MYCIN. [[paper](https://doi.org/10.1016/B978-0-444-00179-5.X5001-X)] 📖
- **`Machine Intelligence 4 1969`** **Heuristic DENDRAL**: A Program for Generating Explanatory Hypotheses in Organic Chemistry.  📖
- **`Mechanisation of Thought Processes (Teddington) 1959`** Programs with Common Sense. [[paper](http://www-formal.stanford.edu/jmc/mcc59/mcc59.html)] 📖
- **`IRE Transactions on Information Theory 1956`** **The Logic Theory Machine**: A Complex Information Processing System. [[paper](https://doi.org/10.1109/TIT.1956.1056797)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-1"></a>

### Differentiable and Probabilistic Logic Programming

- **`arXiv 2026`** **DeepSWIP**: Quotient-WMC Counterfactuals for Neural Probabilistic Logic Programs. [[paper](https://arxiv.org/abs/2606.20526)]
- **`arXiv 2026`** **Differentiate the Evaluator, Not the Program**: An Efficient Runtime Representation for Neuro-Symbolic Learning. [[paper](https://arxiv.org/abs/2607.03574)]
- **`ICML 2025`** **Dolphin**: A Programmable Framework for Scalable Neurosymbolic Learning. [[paper](https://proceedings.mlr.press/v267/naik25a.html)]
- **`IJCAI 2025`** Grounding Methods for Neural-Symbolic AI. [[paper](https://arxiv.org/abs/2507.08216)]
- **`arXiv 2025`** The DeepLog Neurosymbolic Machine. [[paper](https://arxiv.org/abs/2508.13697)] [[code](https://github.com/ML-KULeuven/deeplog)]
- **`UAI 2024`** BEARS Make Neuro-Symbolic Models Aware of their Reasoning Shortcuts. [[paper](https://proceedings.mlr.press/v244/marconato24a.html)] [[code](https://github.com/samuelebortolotti/bears)]
- **`NeurIPS 2024`** **ISED**: Data-Efficient Learning with Neural Programs. [[paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1a958c6e813989a0d4b677e6a6f3339a-Abstract-Conference.html)]
- **`PNAS 2024`** Foundations of reasoning with uncertainty via real-valued logics. [[paper](https://arxiv.org/abs/2008.02429)]
- **`Machine Learning 2024`** Learning differentiable logic programs for abstract visual reasoning. [[paper](https://arxiv.org/abs/2307.00928)] [[code](https://github.com/ml-research/neumann)]
- **`ICML 2024`** On the Hardness of Probabilistic Neurosymbolic Learning. [[paper](https://proceedings.mlr.press/v235/maene24a.html)]
- **`ICML 2024`** On the Independence Assumption in Neurosymbolic Learning. [[paper](https://proceedings.mlr.press/v235/van-krieken24a.html)]
- **`arXiv 2024`** A Mathematical Framework and a Suite of Learning Techniques for Neural-Symbolic Systems. [[paper](https://arxiv.org/abs/2407.09693)]
- **`arXiv 2024`** **Answer Set Networks**: Casting Answer Set Programming into Deep Learning. [[paper](https://arxiv.org/abs/2412.14814)]
- **`arXiv 2024`** Declarative Design of Neural Predicates in Neuro-Symbolic Systems. [[paper](https://arxiv.org/abs/2405.09521)]
- **`arXiv 2024`** Simple and Effective Transfer Learning for Neuro-Symbolic Integration. [[paper](https://arxiv.org/abs/2402.14047)]
- **`arXiv 2024`** Symbol Correctness in Deep Neural Networks Containing Symbolic Layers. [[paper](https://arxiv.org/abs/2402.03663)]
- **`NeurIPS 2023`** **A-NeSI**: A Scalable Approximate Method for Probabilistic Neurosymbolic Inference. [[paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/4d9944ab3330fe6af8efb9260aa9f307-Abstract-Conference.html)] [[code](https://github.com/HEmile/a-nesi)]
- **`Machine Learning 2023`** Composition of relational features with an application to explaining black-box predictors. [[paper](https://doi.org/10.1007/s10994-023-06399-6)] [[code](https://github.com/Devanshu24/crm)]
- **`TPAMI 2023`** **DeepLogic**: Joint Learning of Neural Perception and Logical Reasoning. [[paper](https://doi.org/10.1109/tpami.2022.3191093)]
- **`Findings of ACL 2023`** **DSR-LM**: Improved Logical Reasoning of Language Models via Differentiable Symbolic Programming. [[paper](https://arxiv.org/abs/2305.03742)] [[code](https://github.com/moqingyan/dsr-lm)]
- **`ICCV 2023`** **LogicSeg**: Parsing Visual Semantics with Neural Logic Learning and Reasoning. [[paper](https://arxiv.org/abs/2309.13556)] [[code](https://github.com/lingorX/LogicSeg)]
- **`IJCAI 2023`** **NeuPSL**: Neural Probabilistic Soft Logic. [[paper](https://doi.org/10.24963/ijcai.2023/461)] [[code](https://github.com/linqs/neupsl-ijcai23)]
- **`UAI 2023`** **DeepSeaProbLog**: Neural Probabilistic Logic Programming in Discrete-Continuous Domains. [[paper](https://proceedings.mlr.press/v216/de-smet23a.html)]
- **`NeurIPS 2023`** **Not All Neuro-Symbolic Concepts Are Created Equal**: Analysis and Mitigation of Reasoning Shortcuts. [[paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/e560202b6e779a82478edb46c6f8f4dd-Abstract-Conference.html)]
- **`AAAI 2023`** Out-of-Distribution Generalization by Neural-Symbolic Joint Training. [[paper](https://doi.org/10.1609/aaai.v37i10.26444)] [[code](https://github.com/sbx126/NToC)]
- **`PLDI 2023`** **Scallop**: A Language for Neurosymbolic Programming. [[paper](https://doi.org/10.1145/3591280)] [[code](https://github.com/scallop-lang/scallop)] [[project](https://www.scallop-lang.org/)]
- **`AISTATS 2023`** Semantic Strengthening of Neuro-Symbolic Learning. [[paper](https://proceedings.mlr.press/v206/ahmed23a.html)] [[code](https://github.com/UCLA-StarAI/Semantic-Strengthening)]
- **`NeurIPS 2023`** **DeepSoftLog**: Soft-Unification in Deep Probabilistic Logic. [[paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/bf215fa7fe70a38c5e967e59c44a99d0-Abstract-Conference.html)]
- **`ICLR 2023`** Softened Symbol Grounding for Neuro-symbolic Systems. [[paper](https://iclr.cc/virtual/2023/poster/10685)] [[code](https://github.com/SoftWiser-group/Soften-NeSy-learning)]
- **`NeSy 2023`** **Continual Reasoning**: Non-Monotonic Reasoning in Neurosymbolic AI using Continual Learning. [[paper](https://arxiv.org/abs/2305.02171)]
- **`arXiv 2023`** A Novel Neural-symbolic System under Statistical Relational Learning. [[paper](https://arxiv.org/abs/2309.08931)]
- **`Artificial Intelligence 2022`** Analyzing Differentiable Fuzzy Logic Operators. [[paper](https://doi.org/10.1016/j.artint.2021.103602)]
- **`AAAI 2022`** **DeepStochLog**: Neural Stochastic Logic Programming. [[paper](https://doi.org/10.1609/aaai.v36i9.21248)] [[code](https://github.com/ML-KULeuven/deepstochlog)]
- **`KR 2022`** Embed2Sym - Scalable Neuro-Symbolic Reasoning via Clustered Embeddings. [[paper](https://doi.org/10.24963/kr.2022/44)]
- **`Artificial Intelligence 2022`** **LTN**: Logic Tensor Networks. [[paper](https://doi.org/10.1016/j.artint.2021.103649)] [[code](https://github.com/logictensornetworks/logictensornetworks)]
- **`NeurIPS 2022`** Logical Credal Networks. [[paper](https://arxiv.org/abs/2109.12240)] [[code](https://github.com/radum2275/crema)]
- **`Information Sciences 2022`** Neural logic rule layers. [[paper](https://doi.org/10.1016/j.ins.2022.03.021)]
- **`KR 2022`** **SLASH**: Neural-Probabilistic Answer Set Programming. [[paper](https://doi.org/10.24963/kr.2022/48)] [[code](https://github.com/ml-research/SLASH)]
- **`International Conference on Pattern Recognition 2022`** PROTOtypical Logic Tensor Networks (PROTO-LTN) for Zero Shot Learning. [[paper](https://arxiv.org/abs/2207.00433)] [[code](https://github.com/FrancescoManigrass/PROTO-LTN)]
- **`NeurIPS 2022`** **SPL**: Semantic Probabilistic Layers for Neuro-Symbolic Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/c182ec594f38926b7fcb827635b9a8f4-Abstract-Conference.html)] [[code](https://github.com/KareemYousrii/SPL)]
- **`arXiv 2022`** **Differentiable Fuzzy ALC**: A Neural-Symbolic Representation Language for Symbol Grounding. [[paper](https://arxiv.org/abs/2211.12006)]
- **`arXiv 2022`** Extending Logical Neural Networks using First-Order Theories. [[paper](https://arxiv.org/abs/2207.02978)]
- **`SoftwareX 2021`** **2P-Kt**: A logic-based ecosystem for symbolic AI. [[paper](https://doi.org/10.1016/j.softx.2021.100817)] [[code](https://github.com/tuProlog/2p-kt)]
- **`KR 2021`** **DPLA***: Approximate Inference for Neural Probabilistic Logic Programming. [[paper](https://doi.org/10.24963/kr.2021/45)]
- **`Machine Learning 2021`** **NeuraLogic**: Beyond graph neural networks with lifted relational neural networks. [[paper](https://doi.org/10.1007/s10994-021-06017-3)] [[code](https://github.com/LukasZahradnik/PyNeuraLogic)]
- **`AAAI 2021`** Clinical Temporal Relation Extraction with Probabilistic Soft Logic Regularization and Global Inference. [[paper](https://arxiv.org/abs/2012.08790)] [[code](https://github.com/yuyanislearning/CTRL-PG)]
- **`NAACL 2021`** Faithfully Explainable Recommendation via Neural Logic Reasoning. [[paper](https://aclanthology.org/2021.naacl-main.245/)] [[code](https://github.com/orcax/LOGER)]
- **`Machine Learning 2021`** Inclusion of domain-knowledge into GNNs using mode-directed inverse entailment. [[paper](https://doi.org/10.1007/s10994-021-06090-8)] [[code](https://github.com/tirtharajdash/BotGNN)]
- **`Machine Learning 2021`** Incorporating symbolic domain knowledge into graph neural networks. [[paper](https://arxiv.org/abs/2010.13900)] [[code](https://github.com/tirtharajdash/VEGNN)]
- **`ACL 2021`** **LNN-EL**: A Neuro-Symbolic Approach to Short-text Entity Linking. [[paper](https://aclanthology.org/2021.acl-long.64/)]
- **`UAI 2021`** **NMLN**: Neural Markov Logic Networks. [[paper](https://proceedings.mlr.press/v161/marra21a.html)] [[code](https://github.com/GiuseppeMarra/nmln)]
- **`Artificial Intelligence 2021`** Neural probabilistic logic programming in DeepProbLog. [[paper](https://doi.org/10.1016/j.artint.2021.103504)] [[code](https://github.com/ML-KULeuven/deepproblog)]
- **`AAAI 2021`** **Neural-Symbolic Integration**: A Compositional Perspective. [[paper](https://doi.org/10.1609/aaai.v35i6.16639)]
- **`NeurIPS 2021`** **Scallop**: From Probabilistic Deductive Databases to Scalable Differentiable Reasoning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d367eef13f90793bd8121e2f675f0dc2-Abstract.html)] [[code](https://github.com/scallop-lang/scallop)] [[project](https://www.scallop-lang.org/)]
- **`NeurIPS 2021`** Techniques for Symbol Grounding with SATNet. [[paper](https://www.cs.mcgill.ca/~xsi/data/neurips21a.pdf)]
- **`ICASSP 2021`** Training Logical Neural Networks by Primal–Dual Methods for Neuro-Symbolic Reasoning. [[paper](https://doi.org/10.1109/icassp39728.2021.9415044)] [[code](https://github.com/songtaogithub/LNN)]
- **`arXiv 2021`** **SLASH**: Embracing Probabilistic Circuits into Neural Answer Set Programming. [[paper](https://arxiv.org/abs/2110.03395)]
- **`NeurIPS 2020`** Assessing SATNet's Ability to Solve the Symbol Grounding Problem. [[paper](https://proceedings.neurips.cc/paper_files/paper/2020/hash/0ff8033cf9437c213ee13937b1c4c455-Abstract.html)]
- **`ICLR 2020`** Differentiation of Blackbox Combinatorial Solvers. [[paper](https://iclr.cc/virtual/2020/poster/2083)] [[code](https://github.com/martius-lab/blackbox-backprop)]
- **`ICLR 2020`** **Measuring Compositional Generalization**: A Comprehensive Method on Realistic Data. [[paper](https://arxiv.org/abs/1912.09713)] [[code](https://github.com/google-research/google-research)]
- **`CIKM 2020`** **LINN**: Neural Logic Reasoning. [[paper](https://doi.org/10.1145/3340531.3411949)] [[code](https://github.com/rutgerswiselab/NLR)]
- **`IJCAI 2020`** **NeurASP**: Embracing Neural Networks into Answer Set Programming. [[paper](https://doi.org/10.24963/ijcai.2020/243)] [[code](https://github.com/azreasoners/NeurASP)]
- **`ECAI 2020`** **RNM**: Relational Neural Machines. [[paper](https://doi.org/10.3233/faia200237)]
- **`JAIR 2020`** **TensorLog**: A Probabilistic Database Implemented Using Deep-Learning Infrastructure. [[paper](https://doi.org/10.1613/jair.1.11944)]
- **`JAIR 2020`** **TensorLog**: Deep Learning Meets Probabilistic DBs. [[paper](https://arxiv.org/abs/1707.05390)] [[code](https://github.com/TeamCohen/TensorLog)]
- **`arXiv 2020`** Integrating Logical Rules Into Neural Multi-Hop Reasoning for Drug Repurposing. [[paper](https://arxiv.org/abs/2007.05292)]
- **`arXiv 2020`** **LNN**: Logical Neural Networks. [[paper](https://arxiv.org/abs/2006.13155)] [[code](https://github.com/IBM/LNN)]
- **`AAAI 2019`** **DeepLogic**: Towards End-to-End Differentiable Logical Reasoning. [[paper](https://arxiv.org/abs/1805.07433)] [[code](https://github.com/nuric/deeplogic)]
- **`ECML-PKDD 2019`** **DLM**: Integrating Learning and Reasoning with Deep Logic Models. [[paper](https://doi.org/10.1007/978-3-030-46147-8_31)]
- **`ICML 2019`** **SATNet**: Bridging deep learning and logical reasoning using a differentiable satisfiability solver. [[paper](https://proceedings.mlr.press/v97/wang19e.html)] [[code](https://github.com/locuslab/SATNet)]
- **`IJCAI 2019`** Synthesizing Datalog Programs Using Numerical Relaxation. [[paper](https://arxiv.org/abs/1906.00163)] [[code](https://github.com/petablox/difflog)]
- **`ICML 2018`** A Semantic Loss Function for Deep Learning with Symbolic Knowledge. [[paper](https://proceedings.mlr.press/v80/xu18h.html)] [[code](https://github.com/UCLA-StarAI/Semantic-Loss)]
- **`NeurIPS 2018`** **DeepProbLog**: Neural Probabilistic Logic Programming. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/dc5d637ed5e62c36ecb73b654b05ba2a-Abstract.html)] [[code](https://github.com/ML-KULeuven/deepproblog)] 📖
- **`ILP 2018`** Large-Scale Assessment of Deep Relational Machines. [[paper](https://doi.org/10.1007/978-3-319-99960-9_2)]
- **`JAIR 2018`** **Lifted Relational Neural Networks**: Efficient Learning of Latent Relational Structures. [[paper](https://doi.org/10.1613/jair.1.11203)] [[code](https://github.com/GustikS/NeuraLogic)]
- **`Symposium on the Theory of Computing 2017`** Answering FAQs in CSPs, probabilistic graphical models, databases, logic and matrix operations (invited talk). [[paper](https://doi.org/10.1145/3055399.3079073)]
- **`JMLR 2017`** **PSL**: Hinge-Loss Markov Random Fields and Probabilistic Soft Logic. [[paper](https://jmlr.org/papers/v18/15-631.html)]
- **`IJCAI 2017`** **LTN**: Logic Tensor Networks for Semantic Image Interpretation. [[paper](https://doi.org/10.24963/ijcai.2017/221)] 📖
- **`arXiv 2016`** **Logic Tensor Networks**: Deep Learning and Logical Reasoning from Data and Knowledge. [[paper](https://arxiv.org/abs/1606.04422)]
- **`arXiv 2016`** **TensorLog**: A Differentiable Deductive Database. [[paper](https://arxiv.org/abs/1605.06523)] [[code](https://github.com/TeamCohen/TensorLog)]
- **`TPLP 2015`** Inference and learning in probabilistic logic programs using weighted Boolean formulas. [[paper](https://doi.org/10.1017/s1471068414000076)]
- **`JMLR 2014`** Exact Learning of Lightweight Description Logic Ontologies. [[paper](https://arxiv.org/abs/1709.07314)]
- **`ICONIP 2013`** Deep Relational Machines. [[paper](https://doi.org/10.1007/978-3-642-42042-9_27)]
- **`ECCV 2008`** Event Modeling and Recognition Using Markov Logic Networks. [[paper](https://doi.org/10.1007/978-3-540-88688-4_45)]
- **`European Conference on Principles of Data Mining and Knowledge Discovery 2007`** Efficient Weight Learning for Markov Logic Networks. [[paper](https://doi.org/10.1007/978-3-540-74976-9_21)]
- **`IJCAI 2007`** **ProbLog**: A Probabilistic Prolog and Its Application in Link Discovery. [[paper](https://www.ijcai.org/Proceedings/07/Papers/396.pdf)] [[code](https://github.com/ML-KULeuven/problog)]
- **`Machine Learning 2006`** **MLN**: Markov Logic Networks. [[paper](https://doi.org/10.1007/s10994-006-5833-1)] 📖
- **`AAAI 2005`** Discriminative Training of Markov Logic Networks. [[paper](https://www.aaai.org/Papers/AAAI/2008/AAAI08-175.pdf)]
- **`ICML 2005`** Learning the structure of Markov logic networks. [[paper](https://doi.org/10.1145/1102351.1102407)]
- **`ILP 2000`** Bayesian Logic Programs. [[paper](https://arxiv.org/abs/cs/0111058)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-2"></a>

### Inductive Logic Programming and Rule Learning

- **`Machine Learning 2026`** Symbolic Neural Generation with Applications to Lead Discovery in Drug Design. [[paper](https://arxiv.org/abs/2510.23379)]
- **`NeurIPS 2025`** Neuro-Symbolic Entity Alignment via Variational Inference. [[paper](https://arxiv.org/abs/2410.04153)]
- **`arXiv 2025`** Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models. [[paper](https://arxiv.org/abs/2509.21874)]
- **`arXiv 2025`** Enhancing Symbolic Machine Learning by Subsymbolic Representations. [[paper](https://arxiv.org/abs/2506.14569)]
- **`arXiv 2025`** Hypothesis Generation via LLM-Automated Language Bias for ILP. [[paper](https://arxiv.org/abs/2505.21486)]
- **`NeurIPS 2024`** **Rule Extrapolation in Language Models**: A Study of Compositional Generalization on OOD Prompts. [[paper](https://arxiv.org/abs/2409.13728)]
- **`TMLR 2023`** **DLM**: Differentiable Logic Machines. [[paper](https://openreview.net/forum?id=mXfkKtu5JA)]
- **`Machine Learning 2023`** **FFNSL**: Feed-Forward Neural-Symbolic Learner. [[paper](https://doi.org/10.1007/s10994-022-06278-6)] [[code](https://github.com/DanCunnington/FFNSL)]
- **`TMLR 2023`** **MetaQNL**: Learning Symbolic Rules for Reasoning in Quasi-Natural Language. [[paper](https://openreview.net/forum?id=gwRwHUZUgz)]
- **`Artificial Intelligence 2023`** **LEN**: Logic Explained Networks. [[paper](https://doi.org/10.1016/j.artint.2022.103822)] [[code](https://github.com/pietrobarbiero/pytorch_explain)]
- **`ICLR 2023`** **LERP**: Logical Entity Representation in Knowledge-Graphs for Differentiable Rule Learning. [[paper](https://iclr.cc/virtual/2023/poster/12221)]
- **`ICLR 2023`** **NCRL**: Neural Compositional Rule Learning for Knowledge Graph Reasoning. [[paper](https://iclr.cc/virtual/2023/poster/10932)]
- **`IJCAI 2023`** **NSIL**: Neuro-Symbolic Learning of Answer Set Programs from Raw Data. [[paper](https://doi.org/10.24963/ijcai.2023/399)] [[code](https://github.com/DanCunnington/NSIL)]
- **`IJCAI 2023`** **RuleMatch**: Matching Abstract Rules for Semi-supervised Learning of Human Standard Intelligence Tests. [[paper](https://doi.org/10.24963/ijcai.2023/179)] [[code](https://github.com/ZjjConan/AVR-RuleMatch)]
- **`Machine Learning 2023`** **αILP**: Thinking Visual Scenes as Differentiable Logic Programs. [[paper](https://doi.org/10.1007/s10994-023-06320-1)] [[code](https://github.com/ml-research/alphailp)]
- **`PNAS 2022`** Acquisition of chess knowledge in AlphaZero. [[paper](https://arxiv.org/abs/2111.09259)]
- **`NeurIPS 2022`** **difflogic**: Deep Differentiable Logic Gate Networks. [[paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/0d3496dd0cec77a999c98d35003203ca-Abstract-Conference.html)] [[code](https://github.com/Felix-Petersen/difflogic)]
- **`ACL 2022`** Deep Inductive Logic Reasoning for Multi-Hop Reading Comprehension. [[paper](https://aclanthology.org/2022.acl-long.343/)]
- **`ACL 2022`** Knowledge Neurons in Pretrained Transformers. [[paper](https://arxiv.org/abs/2104.08696)]
- **`IJCAI 2022`** **DFOL**: Learning First-Order Rules with Differentiable Logic Program Semantics. [[paper](https://doi.org/10.24963/ijcai.2022/417)]
- **`ICML 2022`** **HRI**: Neuro-Symbolic Hierarchical Rule Induction. [[paper](https://proceedings.mlr.press/v162/glanois22a.html)]
- **`AAAI 2022`** Neuro-Symbolic Inductive Logic Programming with Logical Neural Networks. [[paper](https://doi.org/10.1609/aaai.v36i8.20795)]
- **`KDD 2022`** **RLogic**: Recursive Logical Rule Learning from Knowledge Graphs. [[paper](https://doi.org/10.1145/3534678.3539421)]
- **`EMNLP 2021`** Conversational Multi-Hop Reasoning with Neural Commonsense Knowledge and Symbolic Logic Rules. [[paper](https://arxiv.org/abs/2109.08544)]
- **`Artificial Intelligence 2021`** **Apperception Engine**: Making sense of raw input. [[paper](https://doi.org/10.1016/j.artint.2021.103521)] [[code](https://github.com/RichardEvans/apperception)]
- **`Artificial Intelligence 2021`** **Apperception Engine**: Making sense of sensory input. [[paper](https://doi.org/10.1016/j.artint.2020.103438)] [[code](https://github.com/RichardEvans/apperception)]
- **`ICLR 2021`** **RNNLogic**: Learning Logic Rules for Reasoning on Knowledge Graphs. [[paper](https://iclr.cc/virtual/2021/poster/3084)] [[code](https://github.com/DeepGraphLearning/RNNLogic)]
- **`NeurIPS 2021`** **RRL**: Scalable Rule-Based Representation Learning for Interpretable Classification. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/ffbd6cbb019a1413183c8d08f2929307-Abstract.html)] [[code](https://github.com/12wang3/rrl)]
- **`ACL 2021`** Weakly Supervised Named Entity Tagging with Learnable Logical Rules. [[paper](https://aclanthology.org/2021.acl-long.352/)] [[code](https://github.com/JiachengLi1995/TALLOR)]
- **`NeSy 2021`** **pix2rule**: End-to-end Neuro-symbolic Rule Learning. [[paper](https://arxiv.org/abs/2106.07487)]
- **`ICLR 2020`** **ExpressGNN**: Efficient Probabilistic Logic Reasoning with Graph Neural Networks. [[paper](https://iclr.cc/virtual/2020/poster/1733)] [[code](https://github.com/expressGNN/ExpressGNN)]
- **`ICLR 2020`** **NLIL**: Learn to Explain Efficiently via Neural Logic Inductive Learning. [[paper](https://iclr.cc/virtual/2020/poster/1688)] [[code](https://github.com/gblackout/NLIL)]
- **`EMNLP 2020`** Learning Explainable Linguistic Expressions with Neural Inductive Logic Programming for Sentence Classification. [[paper](https://aclanthology.org/2020.emnlp-main.345/)]
- **`NeurIPS 2019`** **DRUM**: End-To-End Differentiable Rule Mining On Knowledge Graphs. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/0c72cb7ee1512f800abe27823a792d03-Abstract.html)] [[code](https://github.com/alisadeghian/DRUM)]
- **`ICLR 2019`** **NLM**: Neural Logic Machines. [[paper](https://iclr.cc/virtual/2019/poster/816)] [[code](https://github.com/google/neural-logic-machines)] 📖
- **`NeurIPS 2019`** **pLogicNet**: Probabilistic Logic Neural Networks for Reasoning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/13e5ebb0fa112fe1b31a1067962d74a7-Abstract.html)] [[code](https://github.com/DeepGraphLearning/pLogicNet)]
- **`RANLP 2019`** The Impact of Semantic Linguistic Features in Relation Extraction: A Logical Relational Learning Approach. [[paper](https://aclanthology.org/R19-1076/)]
- **`arXiv 2019`** **dNL-ILP**: Inductive Logic Programming via Differentiable Deep Neural Logic Networks. [[paper](https://arxiv.org/abs/1906.03523)]
- **`JAIR 2018`** **∂ILP**: Learning Explanatory Rules from Noisy Data. [[paper](https://doi.org/10.1613/jair.5714)] [[code](https://github.com/ai-systems/DILP-Core)]
- **`arXiv 2018`** Logical Explanations for Deep Relational Machines Using Relevance Information. [[paper](https://arxiv.org/abs/1807.00595)]
- **`NeurIPS 2017`** **Neural LP**: Differentiable Learning of Logical Rules for Knowledge Base Reasoning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2017/hash/0e55666a4ad822e0e34299df3591d979-Abstract.html)] [[code](https://github.com/fanyangxyz/Neural-LP)] 📖
- **`IJCAI 2017`** Unsupervised Neural-Symbolic Integration. [[paper](https://arxiv.org/abs/1706.01991)]
- **`Machine Learning 2014`** **CILP++**: Fast relational learning using bottom clause propositionalization with artificial neural networks. [[paper](https://doi.org/10.1007/s10994-013-5392-1)]
- **`ACL Workshop 2000`** Incorporating Linguistics Constraints into Inductive Logic Programming. [[paper](https://aclanthology.org/W00-0740/)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-3"></a>

### Neuro-Symbolic Concept Learning and Visual Reasoning

- **`Neurosymbolic AI Journal 2025`** **Neuro-symbolic Predicate Invention**: Learning relational concepts from visual scenes. [[paper](https://doi.org/10.3233/nai-240712)] [[code](https://github.com/ml-research/NeSy-PI)]
- **`ICLR 2024`** Bridging Neural and Symbolic Representations with Transitional Dictionary Learning. [[paper](https://arxiv.org/abs/2308.02000)]
- **`Cognition 2024`** Compositional diversity in visual concept learning. [[paper](https://arxiv.org/abs/2305.19374)]
- **`ACL 2024`** Modality-Aware Integration with Large Language Models for Knowledge-based Visual Question Answering. [[paper](https://arxiv.org/abs/2402.12728)]
- **`Machine Learning 2024`** Reduced implication-bias logic loss for neuro-symbolic learning. [[paper](https://doi.org/10.1007/s10994-023-06436-4)]
- **`ECCV 2024`** **Take A Step Back**: Rethinking the Two Stages in Visual Reasoning. [[paper](https://arxiv.org/abs/2407.19666)]
- **`arXiv 2024`** **MathVerse**: Does Your Multi-modal LLM Truly See the Diagrams in Visual Math Problems?. [[paper](https://arxiv.org/abs/2403.14624)]
- **`Nat. Mach. Intell. 2023`** **NVSA**: A neuro-vector-symbolic architecture for solving Raven's progressive matrices. [[paper](https://doi.org/10.1038/s42256-023-00630-8)]
- **`ICML 2023`** Motion Question Answering via Modular Motion Programs. [[paper](https://arxiv.org/abs/2305.08953)] [[code](https://github.com/markendo/HumanMotionQA)]
- **`CVPR 2023`** **NS3D**: Neuro-Symbolic Grounding of 3D Objects and Relations. [[paper](https://doi.org/10.1109/cvpr52729.2023.00257)] [[code](https://github.com/joyhsu0504/NS3D)]
- **`ICLR 2023`** **ProgramPort**: Programmatically Grounded, Compositionally Generalizable Robotic Manipulation. [[paper](https://iclr.cc/virtual/2023/poster/11828)]
- **`CVPR 2023`** **Super-CLEVR**: A Virtual Benchmark to Diagnose Domain Robustness in Visual Reasoning. [[paper](https://doi.org/10.1109/cvpr52729.2023.01437)] [[code](https://github.com/Lizw14/Super-CLEVR)]
- **`arXiv 2023`** Learning Modulo Theories. [[paper](https://arxiv.org/abs/2301.11435)]
- **`arXiv 2023`** **logLTN**: Differentiable Fuzzy Logic in the Logarithm Space. [[paper](https://arxiv.org/abs/2306.14546)] [[code](https://github.com/sbadredd/logltn-experiments)]
- **`arXiv 2023`** Sample-Efficient Learning of Novel Visual Concepts. [[paper](https://arxiv.org/abs/2306.09482)]
- **`J. Log. Algebraic Methods Program. 2022`** A probabilistic approximate logic for neuro-symbolic learning and reasoning. [[paper](https://doi.org/10.1016/j.jlamp.2021.100719)]
- **`CVPR 2022`** A Probabilistic Graphical Model Based on Neural-symbolic Reasoning for Visual Relationship Detection. [[paper](https://doi.org/10.1109/CVPR52688.2022.01035)]
- **`ICLR 2022`** **ComPhy**: Compositional Physical Reasoning of Objects and Events from Videos. [[paper](https://iclr.cc/virtual/2022/poster/6457)]
- **`AAAI 2022`** Entropy-based Logic Explanations of Neural Networks. [[paper](https://arxiv.org/abs/2106.06804)] [[code](https://github.com/pietrobarbiero/entropy-lens)]
- **`ICLR 2022`** **FALCON**: Fast Visual Concept Learning by Integrating Images, Linguistic descriptions, and Conceptual Relations. [[paper](https://iclr.cc/virtual/2022/poster/6120)] [[code](https://github.com/JerryLingjieMei/FALCON-Release)]
- **`ECCV 2022`** **ALANS**: Learning Algebraic Representation for Systematic Generalization in Abstract Reasoning. [[paper](https://doi.org/10.1007/978-3-031-19842-7_40)] [[code](https://github.com/WellyZhang/ALANS)]
- **`AAAI 2021`** A Scalable Reasoning and Learning Approach for Neural-Symbolic Stream Fusion. [[paper](https://doi.org/10.1609/aaai.v35i6.16633)]
- **`CVPR 2021`** **PrAE**: Abstract Spatial-Temporal Reasoning via Probabilistic Abduction and Execution. [[paper](https://doi.org/10.1109/cvpr46437.2021.00961)] [[code](https://github.com/WellyZhang/PrAE)]
- **`ICCV 2021`** **Calibrating Concepts and Operations**: Towards Symbolic Reasoning on Real Images. [[paper](https://doi.org/10.1109/iccv48922.2021.01464)] [[code](https://github.com/Lizw14/CaliCO)]
- **`NeurIPS 2021`** **VRDP**: Dynamic Visual Reasoning by Learning Differentiable Physics Models from Video and Language. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/07845cd9aefa6cde3f8926d25138a3a2-Abstract.html)] [[code](https://github.com/dingmyu/VRDP)]
- **`NeurIPS 2021`** **G2L2**: Grammar-Based Grounded Lexicon Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/4158f6d19559955bae372bb00f6204e4-Abstract.html)]
- **`ICLR 2021`** **DCL**: Grounding Physical Concepts of Objects and Events Through Dynamic Visual Reasoning. [[paper](https://iclr.cc/virtual/2021/poster/2994)] [[code](https://github.com/zfchenUnique/DCL-Release)]
- **`WACV 2021`** Meta Module Network for Compositional Visual Reasoning. [[paper](https://arxiv.org/abs/1910.03230)] [[code](https://github.com/wenhuchen/Meta-Module-Network)]
- **`NeurIPS 2021`** **PTR**: A Benchmark for Part-based Conceptual, Relational, and Physical Reasoning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/918f5cd5a5c0d48671d4d4fc54bab2e9-Abstract.html)]
- **`CVPR 2021`** **Right for the Right Concept**: Revising Neuro-Symbolic Concepts by Interacting with their Explanations. [[paper](https://doi.org/10.1109/cvpr46437.2021.00362)] [[code](https://github.com/ml-research/NeSyXIL)]
- **`IJCAI 2021`** Temporal and Object Quantification Networks. [[paper](https://doi.org/10.24963/ijcai.2021/386)]
- **`Medical Image Analysis 2021`** Unifying neural learning and symbolic reasoning for spinal medical report generation. [[paper](https://doi.org/10.1016/j.media.2020.101872)]
- **`ICMLA 2021`** Visual Question Answering based on Formal Logic. [[paper](https://doi.org/10.1109/icmla52953.2021.00157)]
- **`arXiv 2021`** **Faster-LTN**: a neuro-symbolic, end-to-end object detection architecture. [[paper](https://arxiv.org/abs/2107.01877)] [[code](https://gitlab.com/grains2/Faster-LTN)]
- **`arXiv 2021`** Neural-Symbolic Integration for Interactive Learning and Conceptual Grounding. [[paper](https://arxiv.org/abs/2112.11805)]
- **`arXiv 2021`** **NSFR**: Neuro-Symbolic Forward Reasoning. [[paper](https://arxiv.org/abs/2110.09383)] [[code](https://github.com/ml-research/nsfr)]
- **`ICML 2020`** **PrediNet**: An Explicitly Relational Neural Network Architecture. [[paper](https://proceedings.mlr.press/v119/shanahan20a.html)]
- **`IJCAI 2020`** An Interactive Visualization Platform for Deep Symbolic Regression. [[paper](https://doi.org/10.24963/ijcai.2020/763)]
- **`IJCAI 2020`** Learning to Discretely Compose Reasoning Module Networks for Video Captioning. [[paper](https://arxiv.org/abs/2007.09049)] [[code](https://github.com/tgc1997/RMN)]
- **`ICLR 2020`** **Text-NMN**: Neural Module Networks for Reasoning over Text. [[paper](https://iclr.cc/virtual/2020/poster/1484)] [[code](https://github.com/nitishgupta/nmn-drop)]
- **`ICML 2020`** **Neuro-Symbolic Visual Reasoning**: Disentangling "Visual" from "Reasoning". [[paper](https://proceedings.mlr.press/v119/amizadeh20a.html)] [[code](https://github.com/microsoft/DFOL-VQA)]
- **`arXiv 2020`** **LRTA**: A Transparent Neural-Symbolic Reasoning Framework with Modular Supervision for Visual Question Answering. [[paper](https://arxiv.org/abs/2011.10731)]
- **`IJCAI 2019`** Composing Neural Learning and Symbolic Reasoning with an Application to Visual Discrimination. [[paper](https://arxiv.org/abs/1907.05878)] [[code](https://github.com/muraliadithya/vdp)]
- **`CVPR 2019`** Explainable and Explicit Visual Reasoning Over Scene Graphs. [[paper](https://arxiv.org/abs/1812.01855)] [[code](https://github.com/shijx12/XNM-Net)]
- **`CVPR 2019`** **GQA**: A New Dataset for Real-World Visual Reasoning and Compositional Question Answering. [[paper](https://doi.org/10.1109/cvpr.2019.00686)] [[project](https://cs.stanford.edu/people/dorarad/gqa/)]
- **`NeurIPS 2019`** **Learning by Abstraction**: The Neural State Machine. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/c20a7ce2a627ba838cfbff082db35197-Abstract.html)]
- **`ICCV 2019`** Learning to Assemble Neural Module Tree Networks for Visual Grounding. [[paper](https://arxiv.org/abs/1812.03299)] [[code](https://github.com/daqingliu/NMTree)]
- **`ICLR 2019`** Learning to Describe Scenes with Programs. [[paper](https://iclr.cc/virtual/2019/poster/769)]
- **`ICML 2019`** **Prob-NMN**: Probabilistic Neural Symbolic Models for Interpretable Visual Question Answering. [[paper](https://proceedings.mlr.press/v97/vedantam19a.html)] [[code](https://github.com/kdexd/probnmn-clevr)]
- **`EMNLP 2019`** Self-Assembling Modular Networks for Interpretable Multi-Hop Reasoning. [[paper](https://arxiv.org/abs/1909.05803)] [[code](https://github.com/jiangycTarheel/NMN-MultiHopQA)]
- **`ICLR 2019`** **The Neuro-Symbolic Concept Learner**: Interpreting Scenes, Words, and Sentences From Natural Supervision. [[paper](https://iclr.cc/virtual/2019/poster/843)] [[code](https://github.com/vacancy/NSCL-PyTorch-Release)] [[project](http://nscl.csail.mit.edu/)]
- **`NeurIPS 2019`** **VCML**: Visual Concept-Metaconcept Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/98d8a23fd60826a2a474c5b4f5811707-Abstract.html)] [[code](https://github.com/Glaciohound/VCML)]
- **`ACL 2019`** Visually Grounded Neural Syntax Acquisition. [[paper](https://arxiv.org/abs/1906.02890)]
- **`arXiv 2019`** **CLOSURE**: Assessing Systematic Generalization of CLEVR Models. [[paper](https://arxiv.org/abs/1912.05783)] [[code](https://github.com/rizar/CLOSURE)]
- **`arXiv 2019`** Structure Learning for Neural Module Networks. [[paper](https://arxiv.org/abs/1905.11532)]
- **`Biologically Inspired Cognitive Architectures 2018`** **Compositional models for VQA**: Can neural module networks really count?. [[paper](https://doi.org/10.1016/J.PROCS.2018.11.110)]
- **`ECCV 2018`** **SNMN**: Explainable Neural Computation via Stack Neural Module Networks. [[paper](https://doi.org/10.1007/978-3-030-01234-2_4)] [[code](https://github.com/ronghanghu/snmn)]
- **`CVPR 2018`** **Transparency by Design**: Closing the Gap Between Performance and Interpretability in Visual Reasoning. [[paper](https://doi.org/10.1109/cvpr.2018.00519)] [[code](https://github.com/davidmascharka/tbd-nets)]
- **`CVPR 2018`** Visual Question Reasoning on General Dependency Tree. [[paper](https://doi.org/10.1109/cvpr.2018.00757)] [[code](https://github.com/bezorro/ACMN-Pytorch)]
- **`ICCV 2017`** **IEP**: Inferring and Executing Programs for Visual Reasoning. [[paper](https://doi.org/10.1109/iccv.2017.325)] [[code](https://github.com/facebookresearch/clevr-iep)]
- **`ICMLA 2017`** Integrating Prior Knowledge into Deep Learning. [[paper](https://doi.org/10.1109/ICMLA.2017.00-37)]
- **`ICCV 2017`** **Learning to Reason**: End-to-End Module Networks for Visual Question Answering. [[paper](https://doi.org/10.1109/iccv.2017.93)] [[code](https://github.com/ronghanghu/n2nmn)]
- **`CVPR 2017`** Neural Scene De-rendering. [[paper](https://doi.org/10.1109/cvpr.2017.744)]
- **`NAACL 2016`** **D-NMN**: Learning to Compose Neural Networks for Question Answering. [[paper](https://doi.org/10.18653/v1/n16-1181)] [[code](https://github.com/jacobandreas/nmn2)]
- **`CVPR 2016`** **NMN**: Neural Module Networks. [[paper](https://doi.org/10.1109/CVPR.2016.12)] [[code](https://github.com/jacobandreas/nmn2)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-4"></a>

### Neural Theorem Proving and Reasoning over Knowledge Bases

- **`KDD 2026`** Efficient and Scalable Neural Symbolic Search for Knowledge Graph Complex Query Answering. [[paper](https://arxiv.org/abs/2505.08155)]
- **`arXiv 2025`** Neural-Symbolic Message Passing with Dynamic Pruning. [[paper](https://arxiv.org/abs/2501.14661)]
- **`NeurIPS 2023`** **CQD-A**: Adapting Neural Link Predictors for Data-Efficient Complex Query Answering. [[paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/55c518a17bd17dcb69aa14d69d085994-Abstract-Conference.html)]
- **`ICML 2023`** **QTO**: Answering Complex Logical Queries on Knowledge Graphs via Query Computation Tree Optimization. [[paper](https://proceedings.mlr.press/v202/bai23b.html)] [[code](https://github.com/bys0318/QTO)]
- **`TKDE 2023`** Contrastive Graph Representations for Logical Formulas Embedding. [[paper](https://doi.org/10.1109/TKDE.2021.3139333)]
- **`ICLR 2023`** **LMPNN**: Logical Message Passing Networks with One-hop Inference on Atomic Formulas. [[paper](https://iclr.cc/virtual/2023/poster/11066)] [[code](https://github.com/HKUST-KnowComp/LMPNN)]
- **`KBS 2023`** **RNNCTPs**: A Neural Symbolic Reasoning Method Using Dynamic Knowledge Partitioning Technology. [[paper](https://arxiv.org/abs/2204.08810)]
- **`AAAI 2022`** **FuzzQE**: Fuzzy Logic Based Logical Query Answering on Knowledge Graphs. [[paper](https://doi.org/10.1609/aaai.v36i4.20310)]
- **`NeurIPS 2022`** **ENeSy**: Neural-Symbolic Entangled Framework for Complex Query Answering. [[paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/0bcfb525c8f8f07ae10a93d0b2a40e00-Abstract-Conference.html)]
- **`ICML 2022`** **GNN-QE**: Neural-Symbolic Models for Logical Queries on Knowledge Graphs. [[paper](https://proceedings.mlr.press/v162/zhu22c.html)] [[code](https://github.com/DeepGraphLearning/GNN-QE)]
- **`ICLR 2021`** **CQD**: Complex Query Answering with Neural Link Predictors. [[paper](https://iclr.cc/virtual/2021/poster/3140)] [[code](https://github.com/uclnlp/cqd)]
- **`NeurIPS 2021`** **ConE**: Cone Embeddings for Multi-Hop Reasoning over Knowledge Graphs. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/a0160709701140704575d499c997b6ca-Abstract.html)] [[code](https://github.com/MIRALab-USTC/QE-ConE)]
- **`arXiv 2021`** Logic Embeddings for Complex Query Answering. [[paper](https://arxiv.org/abs/2103.00418)]
- **`NeurIPS 2020`** **BetaE**: Beta Embeddings for Multi-Hop Logical Reasoning in Knowledge Graphs. [[paper](https://proceedings.neurips.cc/paper_files/paper/2020/hash/e43739bba7cdb577e9e3e4e42447f5a5-Abstract.html)] [[code](https://github.com/snap-stanford/KGReasoning)]
- **`AAAI 2020`** **GNTP**: Differentiable Reasoning on Large Knowledge Bases and Natural Language. [[paper](https://doi.org/10.1609/aaai.v34i04.5962)] [[code](https://github.com/uclnlp/gntp)]
- **`PAAR+SC²@IJCAI 2020`** Directed Graph Networks for Logical Reasoning (Extended Abstract). [[paper](https://ceur-ws.org/Vol-2752/paper8.pdf)]
- **`ICML 2020`** **CTP**: Learning Reasoning Strategies in End-to-End Differentiable Proving. [[paper](https://proceedings.mlr.press/v119/minervini20a.html)] [[code](https://github.com/uclnlp/ctp)]
- **`JAIR 2020`** Ontology Reasoning with Deep Neural Networks. [[paper](https://doi.org/10.1613/jair.1.11661)]
- **`ICLR 2020`** **Query2box**: Reasoning over Knowledge Graphs in Vector Space using Box Embeddings. [[paper](https://iclr.cc/virtual/2020/poster/1644)] [[code](https://github.com/hyren/query2box)]
- **`ICLR 2020`** Scalable Neural Methods for Reasoning With a Symbolic Knowledge Base. [[paper](https://arxiv.org/abs/2002.06115)]
- **`arXiv 2020`** **GPT-f**: Generative Language Modeling for Automated Theorem Proving. [[paper](https://arxiv.org/abs/2009.03393)]
- **`ICLR 2019`** **NeuroSAT**: Learning a SAT Solver from Single-Bit Supervision. [[paper](https://iclr.cc/virtual/2019/poster/726)] [[code](https://github.com/dselsam/neurosat)]
- **`ACL 2019`** **NLProlog**: Reasoning with Weak Unification for Question Answering in Natural Language. [[paper](https://doi.org/10.18653/v1/p19-1618)] [[code](https://github.com/leonweber/nlprolog)]
- **`arXiv 2019`** Improving Graph Neural Network Representations of Logical Formulae with Subgraph Pooling. [[paper](https://arxiv.org/abs/1911.06904)]
- **`arXiv 2019`** Learning representations of Logical Formulae using Graph Neural Networks. [[paper](https://grlearning.github.io/papers/58.pdf)]
- **`ICLR 2018`** **PossibleWorldNets**: Can Neural Networks Understand Logical Entailment?. [[paper](https://iclr.cc/virtual/2018/poster/175)]
- **`NeurIPS 2018`** **GQE**: Embedding Logical Queries on Knowledge Graphs. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/ef50c335cca9f340bde656363ebd02fd-Abstract.html)] [[code](https://github.com/williamleif/graphqembed)]
- **`arXiv 2018`** Towards Neural Theorem Proving at Scale. [[paper](https://arxiv.org/abs/1807.08204)]
- **`EACL 2017`** Chains of Reasoning over Entities, Relations, and Text using Recurrent Neural Networks. [[paper](https://doi.org/10.18653/v1/e17-1013)]
- **`NeurIPS 2017`** **NTP**: End-to-end Differentiable Proving. [[paper](https://proceedings.neurips.cc/paper_files/paper/2017/hash/b2ab001909a8a6f04b51920306046ce5-Abstract.html)] [[code](https://github.com/uclnlp/ntp)] 📖
- **`CICM 2017`** **ENIGMA**: Efficient Learning-Based Inference Guiding Machine. [[paper](https://doi.org/10.1007/978-3-319-62075-6_20)]
- **`ICML 2017`** Learning Continuous Semantic Representations of Symbolic Expressions. [[paper](https://arxiv.org/abs/1611.01423)]
- **`ACL 2017`** **Neural Symbolic Machines**: Learning Semantic Parsers on Freebase with Weak Supervision. [[paper](https://doi.org/10.18653/v1/p17-1003)] [[code](https://github.com/crazydonkey200/neural-symbolic-machines)]
- **`NeurIPS 2017`** Premise Selection for Theorem Proving by Deep Graph Embedding. [[paper](https://proceedings.neurips.cc/paper_files/paper/2017/hash/18d10dc6e666eab6de9215ae5b3d54df-Abstract.html)]
- **`NeurIPS 2016`** DeepMath - Deep Sequence Models for Premise Selection. [[paper](https://proceedings.neurips.cc/paper_files/paper/2016/hash/f197002b9a0853eca5e046d9ca4663d5-Abstract.html)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-5"></a>

### Abductive Learning, Program Induction and Library Learning

- **`TKDE 2025`** Are Large Language Models Really Good Logical Reasoners? A Comprehensive Evaluation and Beyond. [[paper](https://arxiv.org/abs/2306.09841)]
- **`Front. Comput. Sci. 2024`** **ABLkit**: A Python Toolkit for Abductive Learning. [[paper](https://doi.org/10.1007/s11704-024-40085-7)] [[code](https://github.com/AbductiveLearning/ABLkit)]
- **`ICML 2024`** Analysis for Abductive Learning and Neural-Symbolic Reasoning Shortcuts. [[paper](https://openreview.net/forum?id=AQYabSOfci)]
- **`ACL 2024`** Forward-Backward Reasoning in Large Language Models for Mathematical Verification. [[paper](https://arxiv.org/abs/2308.07758)]
- **`ICLR 2024`** **NSR**: Neural-Symbolic Recursive Machine for Systematic Generalization. [[paper](https://iclr.cc/virtual/2024/poster/19061)]
- **`ACL 2023`** Abductive Commonsense Reasoning Exploiting Mutually Exclusive Explanations. [[paper](https://aclanthology.org/2023.acl-long.831/)]
- **`POPL 2023`** **babble**: Learning Better Abstractions with E-Graphs and Anti-Unification. [[paper](https://doi.org/10.1145/3571207)] [[code](https://github.com/dcao/babble)]
- **`IJCAI 2023`** **Deep Symbolic Learning**: Discovering Symbols and Rules from Perceptions. [[paper](https://arxiv.org/abs/2208.11561)]
- **`ACL 2023`** Multi-modal Action Chain Abductive Reasoning. [[paper](https://aclanthology.org/2023.acl-long.254/)]
- **`IJCNLP-AACL 2023`** Self-Consistent Narrative Prompts on Abductive Natural Language Inference. [[paper](https://aclanthology.org/2023.ijcnlp-main.67/)]
- **`POPL 2023`** **Stitch**: Top-Down Synthesis for Library Learning. [[paper](https://doi.org/10.1145/3571234)] [[code](https://github.com/mlb2251/stitch)]
- **`ICLP Workshops 2023`** How well do SOTA legal reasoning models support abductive reasoning?. [[paper](https://arxiv.org/abs/2304.06912)]
- **`Findings of ACL 2022`** **AbductionRules**: Training Transformers to Explain Unexpected Inputs. [[paper](https://aclanthology.org/2022.findings-acl.19/)]
- **`COLING 2022`** Case-Based Abductive Natural Language Inference. [[paper](https://aclanthology.org/2022.coling-1.134/)]
- **`arXiv 2022`** Enhancing Neural Mathematical Reasoning by Abductive Combination with Symbolic Library. [[paper](https://arxiv.org/abs/2203.14487)]
- **`IJCAI 2021`** **MetaAbd**: Abductive Knowledge Induction From Raw Data. [[paper](https://doi.org/10.24963/ijcai.2021/254)] [[code](https://github.com/AbductiveLearning/Meta_Abd)]
- **`PLDI 2021`** **DreamCoder**: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning. [[paper](https://doi.org/10.1145/3453483.3454080)] [[code](https://github.com/ellisk42/ec)]
- **`NeurIPS 2021`** **ABLSim**: Fast Abductive Learning by Similarity-based Consistency Optimization. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/df7e148cabfd9b608090fa5ee3348bfe-Abstract.html)]
- **`Machine Learning 2021`** Learning programs by learning from failures. [[paper](https://arxiv.org/abs/2005.02259)]
- **`ICML 2021`** **LAPS**: Leveraging Language to Learn Program Abstractions and Search Heuristics. [[paper](https://proceedings.mlr.press/v139/wong21a.html)] [[code](https://github.com/lio-wong/laps)]
- **`ICLR 2020`** Abductive Commonsense Reasoning. [[paper](https://arxiv.org/abs/1908.05739)]
- **`ICML 2020`** **NGS**: Closed Loop Neural-Symbolic Learning via Integrating Neural Perception, Grammar Parsing, and Symbolic Reasoning. [[paper](https://proceedings.mlr.press/v119/li20f.html)] [[code](https://github.com/liqing-ustc/NGS)]
- **`NeurIPS 2020`** **NeSS**: Compositional Generalization via Neural-Symbolic Stack Machines. [[paper](https://proceedings.neurips.cc/paper_files/paper/2020/hash/12b1e42dc0746f22cf361267de07073f-Abstract.html)]
- **`CogSci 2020`** Generating new concepts with hybrid neuro-symbolic models. [[paper](https://arxiv.org/abs/2003.08978)]
- **`NeurIPS 2020`** Learning Compositional Rules via Neural Program Synthesis. [[paper](https://proceedings.neurips.cc/paper_files/paper/2020/hash/7a685d9edd95508471a9d3d6fcace432-Abstract.html)]
- **`NeurIPS 2020`** **NEAR**: Learning Differentiable Programs with Admissible Neural Heuristics. [[paper](https://proceedings.neurips.cc/paper_files/paper/2020/hash/342285bb2a8cadef22f667eeb6a63732-Abstract.html)] [[code](https://github.com/trishullab/near)]
- **`ICLR 2020`** **Neural Symbolic Reader**: Scalable Integration of Distributed and Symbolic Representations for Reading Comprehension. [[paper](https://iclr.cc/virtual/2020/poster/1848)]
- **`STARSEM Workshop 2020`** **Learning as Abduction**: Trainable Natural Logic Theorem Prover for Natural Language Inference. [[paper](https://aclanthology.org/2020.starsem-1.3/)] [[code](https://github.com/kovvalsky/LangPro)]
- **`Sci. China Inf. Sci. 2019`** **Abductive learning**: towards bridging machine learning and logical reasoning. [[paper](https://doi.org/10.1007/s11432-018-9801-4)]
- **`NeurIPS 2019`** **ABL**: Bridging Machine Learning and Logical Reasoning by Abductive Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/9c19a2aa1d84e04b0bd4bc888792bd1e-Abstract.html)] [[code](https://github.com/labhinav/AbductiveLearning)]
- **`ICLR 2019`** Execution-Guided Neural Program Synthesis. [[paper](https://iclr.cc/virtual/2019/poster/760)]
- **`ICLR 2019`** Learning to Infer and Execute 3D Shape Programs. [[paper](https://iclr.cc/virtual/2019/poster/639)] [[code](https://github.com/HobbitLong/shape2prog)]
- **`ICML 2019`** **SketchAdapt**: Learning to Infer Program Sketches. [[paper](https://proceedings.mlr.press/v97/nye19a.html)]
- **`NeurIPS 2019`** **Write, Execute, Assess**: Program Synthesis with a REPL. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/50d2d2262762648589b1943078712aa6-Abstract.html)]
- **`ICLR 2018`** Combining Symbolic and Function Evaluation Expressions In Neural Programs. [[paper](https://arxiv.org/abs/1801.04342)]
- **`CVPR 2018`** **CSGNet**: Neural Shape Parser for Constructive Solid Geometry. [[paper](https://doi.org/10.1109/cvpr.2018.00578)] [[code](https://github.com/hippogriff/CSGNet)]
- **`NeurIPS 2018`** **HOUDINI**: Lifelong Learning as Program Synthesis. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/edc27f139c3b4e4bb29d1cdbc45663f9-Abstract.html)] [[code](https://github.com/trishullab/houdini)]
- **`NeurIPS 2018`** **EC2**: Learning Libraries of Subroutines for Neurally-Guided Bayesian Program Induction. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/7aa685b3b1dc1d6780bf36f7340078c9-Abstract.html)]
- **`NeurIPS 2018`** Learning to Infer Graphics Programs from Hand-Drawn Images. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/6788076842014c83cedadbe6b0ba0314-Abstract.html)] [[code](https://github.com/ellisk42/TikZ)]
- **`ICRA 2018`** **Neural Task Programming**: Learning to Generalize Across Hierarchical Tasks. [[paper](https://doi.org/10.1109/icra.2018.8460689)]
- **`ICLR 2017`** **DeepCoder**: Learning to Write Programs. [[paper](https://arxiv.org/abs/1611.01989)]
- **`ICML 2017`** **RobustFill**: Neural Program Learning under Noisy I/O. [[paper](https://proceedings.mlr.press/v70/devlin17a.html)]
- **`ICLR 2016`** **NPI**: Neural Programmer-Interpreters. [[paper](https://arxiv.org/abs/1511.06279)]
- **`ICLR 2016`** **Neural Programmer**: Inducing Latent Programs with Gradient Descent. [[paper](https://arxiv.org/abs/1511.04834)]
- **`Science 2015`** **BPL**: Human-level concept learning through probabilistic program induction. [[paper](https://doi.org/10.1126/science.aab3050)] [[code](https://github.com/brendenlake/BPL)]
- **`ACL Workshop 2003`** Abductive Explanation-based Learning Improves Parsing Accuracy and Efficiency. [[paper](https://aclanthology.org/W03-1715/)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-6"></a>

### Knowledge Infusion and Logic-Constrained Training

- **`AAAI 2026`** Constraints-Guided Diffusion Reasoner for Neuro-Symbolic Learning. [[paper](https://arxiv.org/abs/2508.16524)]
- **`arXiv 2025`** **Hybrid Learners Do Not Forget**: A Brain-Inspired Neuro-Symbolic Approach to Continual Learning. [[paper](https://arxiv.org/abs/2503.12635)]
- **`CogSci 2024`** Distilling Symbolic Priors for Concept Learning into Neural Networks. [[paper](https://arxiv.org/abs/2402.07035)]
- **`LREC 2024`** Enhancing Zero-Shot Chain-of-Thought Reasoning in Large Language Models through Logic. [[paper](https://arxiv.org/abs/2309.13339)] [[code](https://github.com/xf-zhao/LoT)]
- **`ICLR 2024`** **LogicMP**: A Neuro-symbolic Approach for Encoding First-order Logic Constraints. [[paper](https://arxiv.org/abs/2309.15458)]
- **`NeurIPS 2023`** A Logic for Expressing Log-Precision Transformers. [[paper](https://arxiv.org/abs/2210.02671)]
- **`NeurIPS 2023`** A Pseudo-Semantic Loss for Autoregressive Models with Logical Constraints. [[paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/3accfe8332366a6f740d8740cd4cd653-Abstract-Conference.html)]
- **`ICLR 2023`** Learning Language Representations with Logical Inductive Bias. [[paper](https://arxiv.org/abs/2302.09458)]
- **`ICLR 2023`** Learning with Logical Constraints but without Shortcut Satisfaction. [[paper](https://iclr.cc/virtual/2023/poster/10738)] [[code](https://github.com/SoftWiser-group/NeSy-without-Shortcuts)]
- **`Machine Learning 2023`** **KENN**: Refining neural network predictions using background knowledge. [[paper](https://doi.org/10.1007/s10994-023-06310-3)] [[code](https://github.com/DanieleAlessandro/IterativeLocalRefinement)]
- **`Neurosymbolic AI Journal 2023`** Semantic Loss Functions for Neuro-Symbolic Structured Prediction. [[paper](https://arxiv.org/abs/2405.07387)]
- **`ICML 2023`** **GeLaTo**: Tractable Control for Autoregressive Language Generation. [[paper](https://proceedings.mlr.press/v202/zhang23g.html)]
- **`Information Fusion 2022`** EXplainable Neural-Symbolic Learning (X-NeSyL) methodology to fuse deep learning representations with expert knowledge graphs: the MonuMAI cultural heritage use case. [[paper](https://arxiv.org/abs/2104.11914)]
- **`ICML 2022`** Injecting Logical Constraints into Neural Networks via Straight-Through Estimators. [[paper](https://arxiv.org/abs/2307.04347)]
- **`AAAI 2022`** **MultiplexNet**: Towards Fully Satisfied Logical Constraints in Neural Networks. [[paper](https://doi.org/10.1609/aaai.v36i5.20512)]
- **`UAI 2022`** Neuro-Symbolic Entropy Regularization. [[paper](https://proceedings.mlr.press/v180/ahmed22a.html)]
- **`TACL 2022`** Neuro-symbolic Natural Logic with Introspective Revision for Natural Language Inference. [[paper](https://arxiv.org/abs/2203.04857)]
- **`ICLR 2022`** Safe Neurosymbolic Learning with Differentiable Symbolic Execution. [[paper](https://arxiv.org/abs/2203.07671)]
- **`arXiv 2022`** Neural Feature-Adaptation for Symbolic Predictions Using Pre-Training and Semantic Loss. [[paper](https://arxiv.org/abs/2211.16047)]
- **`EMNLP 2021`** **DomiKnowS**: A Library for Integration of Symbolic Domain Knowledge in Deep Learning. [[paper](https://doi.org/10.18653/v1/2021.emnlp-demo.27)] [[code](https://github.com/HLR/DomiKnowS)]
- **`TACL 2021`** Modeling Content and Context with Deep Relational Learning. [[paper](https://aclanthology.org/2021.tacl-1.7/)] [[code](https://gitlab.com/purdueNlp/DRaiL)]
- **`JAIR 2021`** **CCN(h)**: Multi-Label Classification Neural Networks with Hard Logical Constraints. [[paper](https://doi.org/10.1613/jair.1.12850)] [[code](https://github.com/EGiunchiglia/CCN)]
- **`NAACL 2021`** **NeuroLogic Decoding**: (Un)supervised Neural Text Generation with Predicate Logic Constraints. [[paper](https://doi.org/10.18653/v1/2021.naacl-main.339)] [[code](https://github.com/GXimingLu/neurologic_decoding)]
- **`AAAI 2020`** A Constraint-Based Approach to Learning and Explanation. [[paper](https://doi.org/10.1609/AAAI.V34I04.5774)] [[code](https://github.com/gabrieleciravegna/Information-based-Constrained-Learning)]
- **`NeurIPS 2020`** **C-HMCNN**: Coherent Hierarchical Multi-Label Classification Networks. [[paper](https://proceedings.neurips.cc/paper_files/paper/2020/hash/6dd4e10e3296fa63738371ec0d5df818-Abstract.html)] [[code](https://github.com/EGiunchiglia/C-HMCNN)]
- **`AAAI 2020`** Integrating Deep Learning with Logic Fusion for Information Extraction. [[paper](https://arxiv.org/abs/1912.03041)] [[code](https://github.com/happywwy/RuleFusionForIE)]
- **`EMNLP 2020`** Joint Constrained Learning for Event-Event Relation Extraction. [[paper](https://arxiv.org/abs/2010.06727)]
- **`ICLR 2020`** **ImplyLoss**: Learning from Rules Generalizing Labeled Exemplars. [[paper](https://iclr.cc/virtual/2020/poster/1895)]
- **`EMNLP 2020`** Leveraging Declarative Knowledge in Text and First-Order Logic for Fine-Grained Propaganda Detection. [[paper](https://arxiv.org/abs/2004.14201)]
- **`ACL 2020`** Logic-Guided Data Augmentation and Regularization for Consistent Question Answering. [[paper](https://doi.org/10.18653/v1/2020.acl-main.499)] [[code](https://github.com/AkariAsai/logic_guided_qa)]
- **`Psychological Review 2020`** Relational reasoning and generalization using non-symbolic neural networks. [[paper](https://arxiv.org/abs/2006.07968)]
- **`ACL 2020`** Structured Tuning for Semantic Role Labeling. [[paper](https://arxiv.org/abs/2005.00496)] [[code](https://github.com/utahnlp/structured_tuning_srl)]
- **`ICLR 2020`** What Can Neural Networks Reason About?. [[paper](https://arxiv.org/abs/1905.13211)] [[code](https://github.com/NNReasoning/What-Can-Neural-Networks-Reason-About)]
- **`EMNLP 2019`** A Logic-Driven Framework for Consistency of Neural Models. [[paper](https://doi.org/10.18653/v1/d19-1405)] [[code](https://github.com/utahnlp/consistency)]
- **`ACL 2019`** Augmenting Neural Networks with First-order Logic. [[paper](https://doi.org/10.18653/v1/p19-1028)]
- **`ACL 2019`** Correlating Neural and Symbolic Representations of Language. [[paper](https://aclanthology.org/P19-1283/)] [[code](https://github.com/gchrupala/ursa)]
- **`ICML 2019`** **DL2**: Training and Querying Neural Networks with Logic. [[paper](https://proceedings.mlr.press/v97/fischer19a.html)] [[code](https://github.com/eth-sri/dl2)]
- **`NeurIPS 2019`** **LENSR**: Embedding Symbolic Knowledge into Deep Networks. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/7b66b4fd401a271a1c7224027ce111bc-Abstract.html)] [[code](https://github.com/ZiweiXU/LENSR)]
- **`PRICAI 2019`** **KENN**: Knowledge Enhanced Neural Networks. [[paper](https://doi.org/10.1007/978-3-030-29908-8_43)]
- **`ECML-PKDD 2019`** **LYRICS**: a General Interface Layer to Integrate Logic Inference and Deep Learning. [[paper](https://doi.org/10.1007/978-3-030-46147-8_17)]
- **`CoNLL 2018`** Adversarially Regularising Neural NLI Models to Integrate Logical Background Knowledge. [[paper](https://aclanthology.org/K18-1007/)] [[code](https://github.com/uclnlp/adversarial-nli)]
- **`EMNLP 2018`** **Deep Probabilistic Logic**: A Unifying Framework for Indirect Supervision. [[paper](https://doi.org/10.18653/v1/d18-1215)]
- **`ACL 2018`** Improving Knowledge Graph Embedding Using Simple Constraints. [[paper](https://doi.org/10.18653/v1/p18-1011)]
- **`AAAI 2018`** **RUGE**: Knowledge Graph Embedding With Iterative Guidance From Soft Rules. [[paper](https://doi.org/10.1609/aaai.v32i1.11918)]
- **`UAI 2017`** Adversarial Sets for Regularising Neural Link Predictors. [[paper](https://arxiv.org/abs/1707.07596)]
- **`ICML 2017`** **GVAE**: Grammar Variational Autoencoder. [[paper](https://proceedings.mlr.press/v70/kusner17a.html)] [[code](https://github.com/mkusner/grammarVAE)]
- **`Artificial Intelligence 2017`** **SBR**: Semantic-based regularization for learning and inference. [[paper](https://doi.org/10.1016/j.artint.2015.08.011)]
- **`EMNLP 2016`** Deep Neural Networks with Massive Learned Knowledge. [[paper](https://doi.org/10.18653/v1/d16-1173)]
- **`ACL 2016`** Harnessing Deep Neural Networks with Logic Rules. [[paper](https://doi.org/10.18653/v1/p16-1228)] [[code](https://github.com/ZhitingHu/logicnn)]
- **`EMNLP 2016`** **KALE**: Jointly Embedding Knowledge Graphs and Logical Rules. [[paper](https://doi.org/10.18653/v1/d16-1019)]
- **`EMNLP 2016`** Lifted Rule Injection for Relation Embeddings. [[paper](https://doi.org/10.18653/v1/d16-1146)]
- **`Computational Linguistics 2016`** Representing Meaning with a Combination of Logical and Distributional Models. [[paper](https://aclanthology.org/J16-4007/)] [[code](https://github.com/ibeltagy/rrr)]
- **`NAACL 2015`** Injecting Logical Background Knowledge into Embeddings for Relation Extraction. [[paper](https://doi.org/10.3115/v1/n15-1118)]
- **`JMLR 2010`** **PR**: Posterior Regularization for Structured Latent Variable Models. [[paper](https://jmlr.org/papers/v11/ganchev10a.html)]
- **`ACL 2007`** **CODL**: Guiding Semi-Supervision with Constraint-Driven Learning. [[paper](https://aclanthology.org/P07-1036/)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-h-7"></a>

### Neuro-Symbolic Reinforcement Learning and Programmatic Policies

- **`ICLR 2025`** **BlendRL**: A Framework for Merging Symbolic and Neural Policy Learning. [[paper](https://arxiv.org/abs/2410.11689)]
- **`PMLR 2025`** Hierarchical Neuro-Symbolic Decision Transformer. [[paper](https://arxiv.org/abs/2503.07148)]
- **`Findings of ACL 2025`** **IDEA**: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction. [[paper](https://arxiv.org/abs/2408.10455)]
- **`ICASSP 2025`** LLM-Augmented Symbolic Reinforcement Learning with Landmark-Based Task Decomposition. [[paper](https://arxiv.org/abs/2410.01929)]
- **`TPAMI 2025`** **Symbolic Visual Reinforcement Learning**: A Scalable Framework With Object-Level Abstraction and Differentiable Expression Search. [[paper](https://arxiv.org/abs/2212.14849)]
- **`arXiv 2025`** **SymDQN**: Symbolic Knowledge and Reasoning in Neural Network-based Reinforcement Learning. [[paper](https://arxiv.org/abs/2504.02654)]
- **`NeurIPS 2023`** Efficient Symbolic Policy Learning with Differentiable Symbolic Expression. [[paper](https://arxiv.org/abs/2311.02104)]
- **`NeurIPS 2023`** **NUDGE**: Interpretable and Explainable Logical Policies via Neurally Guided Symbolic Abstraction. [[paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f42f06a54ce3b709ad78d34c73e4363-Abstract-Conference.html)] [[code](https://github.com/k4ntz/NUDGE)]
- **`AAAI 2023`** Predicate Invention for Bilevel Planning. [[paper](https://doi.org/10.1609/aaai.v37i10.26429)] [[code](https://github.com/Learning-and-Intelligent-Systems/predicators)]
- **`arXiv 2023`** **Deep Explainable Relational Reinforcement Learning**: A Neuro-Symbolic Approach. [[paper](https://arxiv.org/abs/2304.08349)]
- **`CoRL 2022`** Learning Neuro-Symbolic Skills for Bilevel Planning. [[paper](https://proceedings.mlr.press/v205/silver23a.html)] [[code](https://github.com/Learning-and-Intelligent-Systems/predicators)]
- **`JAIR 2022`** **Reward Machines**: Exploiting Reward Function Structure in Reinforcement Learning. [[paper](https://doi.org/10.1613/jair.1.12440)]
- **`NeurIPS 2021`** **LEAPS**: Learning to Synthesize Programs as Interpretable and Generalizable Policies. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d37124c4c79f357cb02c655671a432fa-Abstract.html)] [[code](https://github.com/clvrai/leaps)]
- **`ACL 2021`** **LOA**: Logical Optimal Actions for Text-based Interaction Games. [[paper](https://aclanthology.org/2021.acl-demo.27/)]
- **`ICML 2021`** **LTL2Action**: Generalizing LTL Instructions for Multi-Task RL. [[paper](https://proceedings.mlr.press/v139/vaezipoor21a.html)] [[code](https://github.com/LTL2Action/LTL2Action)]
- **`EMNLP 2021`** Neuro-Symbolic Approaches for Text-Based Policy Learning. [[paper](https://aclanthology.org/2021.emnlp-main.245/)]
- **`EMNLP 2021`** Neuro-Symbolic Reinforcement Learning with First-Order Logic. [[paper](https://doi.org/10.18653/v1/2021.emnlp-main.283)]
- **`LNCS 2021`** Off-Policy Differentiable Logic Reinforcement Learning. [[paper](https://doi.org/10.1007/978-3-030-86520-7_38)]
- **`NeurIPS 2021`** Program Synthesis Guided Reinforcement Learning for Partially Observed Environments. [[paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/f7e2b2b75b04175610e5a00c1e221ebb-Abstract.html)]
- **`arXiv 2021`** Learning Symbolic Rules for Interpretable Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/2103.08228)]
- **`arXiv 2021`** Reinforcement Learning with External Knowledge by using Logical Neural Networks. [[paper](https://arxiv.org/abs/2103.02363)]
- **`ICML 2020`** Generalized Neural Policies for Relational MDPs. [[paper](https://arxiv.org/abs/2002.07375)] [[code](https://github.com/dair-iitd/symnet)]
- **`ICLR 2020`** Program Guided Agent. [[paper](https://iclr.cc/virtual/2020/poster/1662)]
- **`ICLR 2020`** Synthesizing Programmatic Policies that Inductively Generalize. [[paper](https://iclr.cc/virtual/2020/poster/1637)]
- **`NeurIPS 2019`** **PROPEL**: Imitation-Projected Programmatic Reinforcement Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/5a44a53b7d26bb1e54c05222f186dcfb-Abstract.html)]
- **`NeurIPS 2019`** Learning Reward Machines for Partially Observable Reinforcement Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2019/hash/532435c44bec236b471a47a88d63513d-Abstract.html)]
- **`ICML 2019`** **NLRL**: Neural Logic Reinforcement Learning. [[paper](https://proceedings.mlr.press/v97/jiang19a.html)]
- **`AAAI 2019`** **SDRL**: Interpretable and Data-efficient Deep Reinforcement Learning Leveraging Symbolic Planning. [[paper](https://doi.org/10.1609/aaai.v33i01.33012970)]
- **`AAAI 2018`** **Classical Planning in Deep Latent Space**: Bridging the Subsymbolic-Symbolic Boundary. [[paper](https://doi.org/10.1609/aaai.v32i1.12077)] [[code](https://github.com/guicho271828/latplan)]
- **`JAIR 2018`** **From Skills to Symbols**: Learning Symbolic Representations for Abstract High-Level Planning. [[paper](https://doi.org/10.1613/jair.5575)]
- **`ICLR 2018`** **Go for a Walk and Arrive at the Answer**: Reasoning Over Paths in Knowledge Bases using Reinforcement Learning. [[paper](https://iclr.cc/virtual/2018/poster/50)] [[code](https://github.com/shehzaadzd/MINERVA)]
- **`NeurIPS 2018`** **MAPO**: Memory Augmented Policy Optimization for Program Synthesis and Semantic Parsing. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/f4e369c0a468d3aeeda0593ba90b5e55-Abstract.html)] [[code](https://github.com/crazydonkey200/neural-symbolic-machines)]
- **`IJCAI 2018`** **PEORL**: Integrating Symbolic Planning and Hierarchical Reinforcement Learning for Robust Decision-Making. [[paper](https://doi.org/10.24963/ijcai.2018/675)]
- **`ICML 2018`** **PIRL**: Programmatically Interpretable Reinforcement Learning. [[paper](https://proceedings.mlr.press/v80/verma18a.html)]
- **`NeurIPS 2018`** **rlCoP**: Reinforcement Learning of Theorem Proving. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/55acf8539596d25624059980986aaa78-Abstract.html)]
- **`ICML 2018`** Using Reward Machines for High-Level Task Specification and Decomposition in Reinforcement Learning. [[paper](https://proceedings.mlr.press/v80/icarte18a.html)]
- **`NeurIPS 2018`** **VIPER**: Verifiable Reinforcement Learning via Policy Extraction. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/e6d8545daa42d5ced125a4bf747b3688-Abstract.html)] [[code](https://github.com/obastani/viper)]
- **`EMNLP 2017`** **DeepPath**: A Reinforcement Learning Method for Knowledge Graph Reasoning. [[paper](https://doi.org/10.18653/v1/d17-1060)] [[code](https://github.com/xwhan/DeepPath)]
- **`ICML 2017`** Modular Multitask Reinforcement Learning with Policy Sketches. [[paper](https://proceedings.mlr.press/v70/andreas17a.html)]
- **`arXiv 2016`** **DSRL**: Towards Deep Symbolic Reinforcement Learning. [[paper](https://arxiv.org/abs/1609.05518)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r"></a>

---

## <img src="assets/nav/icon-r.png" height="30" align="top" alt=""> Symbolic Representations

> The symbolic objects that foundation models read, write and act on. They differ in what they make explicit: truth and proof, executable procedure, the structure of an environment, or the states, goals and actions of an agent.

<p align="center"><img src="assets/figures/representations.png" width="92%" alt="Symbolic representations"></p>

<a id="sec-r-1"></a>

### Formal Reasoning, Verification and Execution

<a id="sec-r-1-1"></a>

#### Propositional Logic and SAT

- **`NeurIPS 2026`** Verifiable LLM-Guided Focal SMT Solving for Quantified Arrays. [[paper](https://arxiv.org/abs/2610.39435)]
- **`ICML 2025`** Can Transformers Reason Logically? A Study in SAT Solving. [[paper](https://arxiv.org/abs/2410.07432)]
- **`Nature Communications 2025`** Discovering heuristics in a complex SAT solver with large language models. [[paper](https://arxiv.org/abs/2507.22876)]
- **`AAAI 2024`** Large Language Models Are Neurosymbolic Reasoners. [[paper](https://arxiv.org/abs/2401.09334)] [[code](https://github.com/hyintell/llmsymbolic)]
- **`ACL 2024`** **Learn from Failure**: Fine-Tuning LLMs with Trial-and-Error Data for Intuitionistic Propositional Logic Proving. [[paper](https://arxiv.org/abs/2404.07382)]
- **`arXiv 2024`** **AutoSAT**: Automatically Optimize SAT Solvers via Large Language Models. [[paper](https://arxiv.org/abs/2402.10705)] [[code](https://github.com/YiwenAI/AutoSAT)]
- **`IJCAI 2023`** **SimpleLogic**: On the Paradox of Learning to Reason from Data. [[paper](https://arxiv.org/abs/2205.11502)]
- **`arXiv 2018`** **From Gameplay to Symbolic Reasoning**: Learning SAT Solver Heuristics in the Style of Alpha(Go) Zero. [[paper](https://arxiv.org/abs/1802.05340)]
- **`IOS Press 2009`** Handbook of Satisfiability.  📖
- **`STOC 1971`** The Complexity of Theorem-Proving Procedures. [[paper](https://doi.org/10.1145/800157.805047)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-1-2"></a>

#### First-Order Logic

- **`Findings of EACL 2026`** **NL2LOGIC**: AST-Guided Translation of Natural Language into First-Order Logic with Large Language Models. [[paper](https://arxiv.org/abs/2602.13237)]
- **`AAAI 2026`** **Socrates or Smartypants**: Testing Logic Reasoning Capabilities of Large Language Models with Logic Programming-based Test Oracles. [[paper](https://arxiv.org/abs/2504.12312)]
- **`arXiv 2026`** **Fixing FOLIO and MALLS**: Verified Annotations and an LLM-assisted Framework to Focus Human Relabeling. [[paper](https://arxiv.org/abs/2606.02837)]
- **`IJCNLP-AACL 2025`** **Autoformalizing Natural Language to First-Order Logic**: A Case Study in Logical Fallacy Detection. [[paper](https://arxiv.org/abs/2405.02318)]
- **`ICLR 2025`** **Divide and Translate**: Compositional First-Order Logic Translation and Verification for Complex Logical Reasoning. [[paper](https://arxiv.org/abs/2410.08047)] [[code](https://github.com/Hyun-Ryu/clover)]
- **`ACL 2025`** Enhancing Transformers for Generalizable First-Order Logical Entailment. [[paper](https://arxiv.org/abs/2501.00759)]
- **`NAACL 2025`** Few-Shot Natural Language to First-Order Logic Translation via Code Generation. [[paper](https://aclanthology.org/2025.naacl-long.547)]
- **`KBS 2025`** **LoRP**: LLM-based Logical Reasoning via Prolog. [[paper](https://doi.org/10.1016/j.knosys.2025.114140)]
- **`Computational Linguistics 2025`** Neural Semantic Parsing with Extremely Rich Symbolic Meaning Representations. [[paper](https://arxiv.org/abs/2404.12698)]
- **`EMNLP 2025`** Towards Advanced Mathematical Reasoning for LLMs via First-Order Logic Theorem Proving. [[paper](https://arxiv.org/abs/2506.17104)]
- **`arXiv 2025`** Advancing Natural Language Formalization to First Order Logic with Fine-tuned LLMs. [[paper](https://arxiv.org/abs/2509.22338)]
- **`Findings of NAACL 2024`** **LoGiPT**: Language Models can be Deductive Solvers. [[paper](https://aclanthology.org/2024.findings-naacl.254)] [[code](https://github.com/Cyril-JZ/LoGiPT)]
- **`Findings of EMNLP 2024`** Learning Semantic Structure through First-Order-Logic Translation. [[paper](https://arxiv.org/abs/2410.03203)]
- **`arXiv 2024`** **Strategies for Improving NL-to-FOL Translation with LLMs**: Data Generation, Incremental Fine-Tuning, and Verification. [[paper](https://arxiv.org/abs/2409.16461)] [[code](https://github.com/RamyaKeerthy/Translation-NL2FOL)]
- **`arXiv 2023`** **LoGiPT**: Language Models can be Logical Solvers. [[paper](https://arxiv.org/abs/2311.06158)]
- **`CSTFRS Workshop 2021`** Analytical, Symbolic and First-Order Reasoning within Neural Architectures. [[paper](https://aclanthology.org/2021.cstfrs-1.7/)]
- **`ACL Workshop 2013`** Abstract Meaning Representation for Sembanking. [[paper](https://aclanthology.org/W13-2322/)]
- **`Springer 1987`** Foundations of Logic Programming. [[paper](https://doi.org/10.1007/978-3-642-83189-8)] 📖
- **`IFIP Congress 1974`** Predicate Logic as Programming Language.  📖
- **`Journal of the ACM 1965`** A Machine-Oriented Logic Based on the Resolution Principle. [[paper](https://doi.org/10.1145/321250.321253)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-1-3"></a>

#### Higher-Order and Typed Logics

- **`PACMPL 2026`** A Minimalist Proof Language for Neural Theorem Proving over Isabelle/HOL. [[paper](https://arxiv.org/abs/2507.18885)]
- **`ICLR 2026`** **Aria**: An Agent For Retrieval and Iterative Auto-Formalization via Dependency Graph. [[paper](https://arxiv.org/abs/2510.04520)]
- **`ICLR 2026`** **LoC-Decomp**: LLM Autoformalization via Logical Concept Decomposition and Iterative Feedback Correction. [[paper](https://openreview.net/forum?id=0KFQ4F9YEH)]
- **`ICLR 2026`** **Mathesis**: Towards Formal Theorem Proving from Natural Languages. [[paper](https://arxiv.org/abs/2506.07047)] [[code](https://github.com/Huawei-AI4Math/Mathesis)]
- **`ICLR 2026`** **ProofFlow**: A Dependency Graph Approach to Faithful Proof Autoformalization. [[paper](https://arxiv.org/abs/2510.15981)]
- **`ICLR 2026`** **ReForm**: Reflective Autoformalization with Prospective Bounded Sequence Optimization. [[paper](https://arxiv.org/abs/2510.24592)] [[code](https://github.com/Chen-GX/ReForm)]
- **`AAAI 2026`** **StepFun-Formalizer**: Unlocking the Autoformalization Potential of LLMs through Knowledge-Reasoning Fusion. [[paper](https://arxiv.org/abs/2508.04440)] [[code](https://github.com/stepfun-ai/StepFun-Formalizer)]
- **`NeurIPS 2025`** **ATLAS**: Autoformalizing Theorems through Lifting, Augmentation, and Synthesis of Data. [[paper](https://arxiv.org/abs/2502.05567)]
- **`EMNLP 2025`** **Autoformalization in the Wild**: Assessing LLMs on Real-World Mathematical Definitions. [[paper](https://arxiv.org/abs/2502.12065)]
- **`ACL 2025`** From Informal to Formal - Incorporating and Evaluating LLMs on Natural Language Requirements to Verifiable Formal Proofs. [[paper](https://arxiv.org/abs/2501.16207)] [[code](https://github.com/FM-universe/fm-universe)] [[project](https://huggingface.co/fm-universe)]
- **`ICML 2025`** **PDE-Controller**: LLMs for Autoformalization and Reasoning of PDEs. [[paper](https://arxiv.org/abs/2502.00963)] [[code](https://github.com/delta-lab-ai/pde-controller)] [[project](https://pde-controller.github.io/)]
- **`ICLR 2025`** **Rethinking and Improving Autoformalization**: Towards a Faithful Metric and a Dependency Retrieval-based Approach. [[paper](https://openreview.net/forum?id=hUb2At2DsQ)]
- **`NeurIPS 2024`** Autoformalize Mathematical Statements by Symbolic Equivalence and Semantic Consistency. [[paper](https://arxiv.org/abs/2410.20936)] [[code](https://github.com/Miracle-Messi/Isa-AutoFormal)]
- **`ICML 2024`** **LeanEuclid**: Autoformalizing Euclidean Geometry. [[paper](https://arxiv.org/abs/2405.17216)] [[code](https://github.com/loganrjmurphy/LeanEuclid)]
- **`EMNLP 2024`** **TheoremLlama**: Transforming General-Purpose LLMs into Lean4 Experts. [[paper](https://arxiv.org/abs/2407.03203)] [[code](https://github.com/RickySkywalker/TheoremLlama)]
- **`arXiv 2024`** Consistent Autoformalization for Constructing Mathematical Libraries. [[paper](https://arxiv.org/abs/2410.04194)]
- **`arXiv 2023`** **MMA**: Multilingual Mathematical Autoformalization. [[paper](https://arxiv.org/abs/2311.03755)] [[code](https://github.com/albertqjiang/mma)]
- **`arXiv 2022`** Autoformalization with Large Language Models. [[paper](https://arxiv.org/abs/2205.12615)]
- **`CADE 2021`** The Lean 4 Theorem Prover and Programming Language. [[paper](https://doi.org/10.1007/978-3-030-79876-5_37)] [[code](https://github.com/leanprover/lean4)] [[project](https://lean-lang.org)] 📖
- **`Springer LNCS 828 1994`** **Isabelle**: A Generic Theorem Prover. [[paper](https://doi.org/10.1007/BFb0030541)] [[project](https://isabelle.in.tum.de)] 📖
- **`Journal of Symbolic Logic 1940`** A Formulation of the Simple Theory of Types. [[paper](https://doi.org/10.2307/2266170)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-1-4"></a>

#### Programs

- **`ICLR 2025`** **SGP-Bench**: Can Large Language Models Understand Symbolic Graphics Programs?. [[paper](https://arxiv.org/abs/2408.08313)]
- **`ICML 2025`** **CodeI/O**: Condensing Reasoning Patterns via Code Input-Output Prediction. [[paper](https://arxiv.org/abs/2502.07316)] [[code](https://github.com/hkust-nlp/CodeIO)] [[project](https://codei-o.github.io/)]
- **`ICLR 2025`** **CodePlan**: Unlocking Reasoning Potential in Large Langauge Models by Scaling Code-form Planning. [[paper](https://arxiv.org/abs/2409.12452)] [[code](https://github.com/thu-coai/codeplan)]
- **`ICML 2025`** **CRANE**: Reasoning with constrained LLM generation. [[paper](https://arxiv.org/abs/2502.09061)] [[code](https://github.com/uiuc-focal-lab/CRANE)]
- **`NeurIPS 2025`** **Once Upon an Input**: Reasoning via Per-Instance Program Synthesis. [[paper](https://arxiv.org/abs/2510.22849)] [[code](https://github.com/adaminsky/pips)]
- **`TMLR 2025`** **SynCode**: LLM Generation with Grammar Augmentation. [[paper](https://arxiv.org/abs/2403.01632)]
- **`ICLR 2025`** Syntactic and Semantic Control of Large Language Models via Sequential Monte Carlo. [[paper](https://arxiv.org/abs/2504.13139)]
- **`NeurIPS 2024`** **Ctrl-G**: Adaptable Logical Control for Large Language Models. [[paper](https://arxiv.org/abs/2406.13892)] [[code](https://github.com/joshuacnf/Ctrl-G)]
- **`ICML 2024`** **Guiding LLMs The Right Way**: Fast, Non-Invasive Constrained Generation. [[paper](https://arxiv.org/abs/2403.06988)]
- **`NeurIPS 2024`** **COGEX**: Learning to Reason via Program Generation, Emulation, and Search. [[paper](https://arxiv.org/abs/2405.16337)] [[code](https://github.com/nweir127/cogex)]
- **`Findings of NAACL 2024`** **NLEP**: Natural Language Embedded Programs for Hybrid Language Symbolic Reasoning. [[paper](https://arxiv.org/abs/2309.10814)] [[code](https://github.com/luohongyin/langcode)]
- **`arXiv 2024`** **Language Models as Compilers**: Simulating Pseudocode Execution Improves Algorithmic Reasoning in Language Models. [[paper](https://arxiv.org/abs/2404.02575)]
- **`NeurIPS 2023`** Grammar Prompting for Domain-Specific Language Generation with Large Language Models. [[paper](https://arxiv.org/abs/2305.19234)] [[code](https://github.com/berlino/grammar-prompting)]
- **`PACMPL 2023`** **Prompting Is Programming**: A Query Language for Large Language Models. [[paper](https://arxiv.org/abs/2212.06094)] [[code](https://github.com/eth-sri/lmql)]
- **`arXiv 2023`** **Code Prompting**: a Neural Symbolic Method for Complex Reasoning in Large Language Models. [[paper](https://arxiv.org/abs/2305.18507)]
- **`arXiv 2023`** **DSPy**: Compiling Declarative Language Model Calls into Self-Improving Pipelines. [[paper](https://arxiv.org/abs/2310.03714)]
- **`arXiv 2023`** Prompting with Pseudo-Code Instructions. [[paper](https://arxiv.org/abs/2305.11790)] [[code](https://github.com/mayank31398/pseudo-code-instructions)]
- **`arXiv 2023`** **LLaMPPL**: Sequential Monte Carlo Steering of Large Language Models using Probabilistic Programs. [[paper](https://arxiv.org/abs/2306.03081)]
- **`EMNLP 2022`** **CoCoGen**: Language Models of Code are Few-Shot Commonsense Learners. [[paper](https://arxiv.org/abs/2210.07128)]
- **`Addison-Wesley 2006`** **Compilers**: Principles, Techniques, and Tools.  📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-2"></a>

### Structured Environment Grounding

<a id="sec-r-2-1"></a>

#### Knowledge Graphs

- **`ICML 2026`** **Backjump-on-Graph**: Empowering Large Language Models with Reinforced Retrospective Exploration for Agentic Knowledge Graph Reasoning. [[paper](https://openreview.net/forum?id=krRRnq3E1w)]
- **`ICLR 2026`** **CLAUSE**: Agentic Neuro-Symbolic Knowledge Graph Reasoning via Dynamic Learnable Context Engineering. [[paper](https://arxiv.org/abs/2509.21035)]
- **`NeurIPS 2026`** **OntoPlan**: An Ontology-Grounded Scene Representation and Agentic Framework for Scalable Robot Task Planning. [[paper](https://arxiv.org/abs/2610.07649)]
- **`Findings of ACL 2026`** **SR-RAG**: Verifiable Multi-Hop Reasoning via On-the-fly Symbolic Graph Construction. [[paper](https://aclanthology.org/2026.findings-acl.1922)]
- **`PAKDD 2025`** **ChatRule**: Mining Logical Rules with Large Language Models for Knowledge Graph Reasoning. [[paper](https://arxiv.org/abs/2309.01538)]
- **`Findings of EMNLP 2025`** Fact Verification on Knowledge Graph via Programmatic Graph Reasoning. [[paper](https://aclanthology.org/2025.findings-emnlp.293)]
- **`AAAI 2025`** **Fast Think-on-Graph**: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph. [[paper](https://arxiv.org/abs/2501.14300)]
- **`Findings of ACL 2025`** **FiDeLiS**: Faithful Reasoning in Large Language Model for Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2405.13873)]
- **`NeurIPS 2025`** **GFM-RAG**: Graph Foundation Model for Retrieval Augmented Generation. [[paper](https://arxiv.org/abs/2502.01113)] [[code](https://github.com/RManLuo/gfm-rag)]
- **`ICML 2025`** **GIVE**: Structured Reasoning of Large Language Models with Knowledge Graph Inspired Veracity Extrapolation. [[paper](https://arxiv.org/abs/2410.08475)]
- **`ICML 2025`** **Graph-constrained Reasoning**: Faithful Reasoning on Knowledge Graphs with Large Language Models. [[paper](https://arxiv.org/abs/2410.13080)] [[code](https://github.com/RManLuo/graph-constrained-reasoning)]
- **`AAAI 2025`** **LACT**: Improving Complex Reasoning over Knowledge Graph with Logic-Aware Curriculum Tuning. [[paper](https://arxiv.org/abs/2405.01649)]
- **`ACL 2025`** **KG-Agent**: An Efficient Autonomous Agent Framework for Complex Reasoning over Knowledge Graph. [[paper](https://arxiv.org/abs/2402.11163)]
- **`Findings of EMNLP 2025`** **LightRAG**: Simple and Fast Retrieval-Augmented Generation. [[paper](https://arxiv.org/abs/2410.05779)] [[code](https://github.com/hkuds/lightrag)]
- **`IP&M 2025`** Neurosymbolic Graph Enrichment for Grounded World Models. [[paper](https://arxiv.org/abs/2411.12671)]
- **`ACL 2025`** **ORT**: Ontology-Guided Reverse Thinking Makes Large Language Models Stronger on Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2502.11491)]
- **`WWW 2025`** **Paths-over-Graph**: Knowledge Graph Empowered Large Language Model Reasoning. [[paper](https://arxiv.org/abs/2410.14211)] [[code](https://github.com/SteveTANTAN/PoG)]
- **`COLING 2025`** **Reasoning with Trees**: Faithful Question Answering over Knowledge Graph. [[paper](https://aclanthology.org/2025.coling-main.211)]
- **`WWW 2025`** **SymAgent**: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs. [[paper](https://arxiv.org/abs/2502.03283)]
- **`ICLR 2025`** **Think-on-Graph 2.0**: Deep and Faithful Large Language Model Reasoning with Knowledge-guided Retrieval Augmented Generation. [[paper](https://arxiv.org/abs/2407.10805)]
- **`Findings of ACL 2024`** **Call Me When Necessary**: LLMs can Efficiently and Faithfully Reason over Structured Environments. [[paper](https://arxiv.org/abs/2403.08593)]
- **`ICLR 2024`** **Chain-of-Knowledge**: Grounding Large Language Models via Dynamic Knowledge Adapting over Heterogeneous Sources. [[paper](https://arxiv.org/abs/2305.13269)]
- **`ICML 2024`** **Coarse-to-Fine Highlighting**: Reducing Knowledge Hallucination in Large Language Models. [[paper](https://arxiv.org/abs/2410.15116)] [[code](https://github.com/shiliu-egg/ICML2024_COFT)]
- **`AAAI 2024`** Code-Style In-Context Learning for Knowledge-Based Question Answering. [[paper](https://arxiv.org/abs/2309.04695)]
- **`ACM Trans. Asian Low Resour. Lang. Inf. Process. 2024`** **CodeKGC**: Code Language Model for Generative Knowledge Graph Construction. [[paper](https://arxiv.org/abs/2304.09048)]
- **`NeurIPS 2024`** Entity Alignment with Noisy Annotations from Large Language Models. [[paper](https://arxiv.org/abs/2405.16806)] [[code](https://github.com/chensyCN/llm4ea_official)]
- **`NeurIPS 2024`** **G-Retriever**: Retrieval-Augmented Generation for Textual Graph Understanding and Question Answering. [[paper](https://arxiv.org/abs/2402.07630)] [[code](https://github.com/xiaoxinhe/g-retriever)]
- **`Findings of ACL 2024`** **Graph Chain-of-Thought**: Augmenting Large Language Models by Reasoning on Graphs. [[paper](https://arxiv.org/abs/2404.07103)] [[code](https://github.com/petergriffinjin/graph-cot)]
- **`KiL@KDD 2024`** **GraphEval**: A Knowledge-Graph Based LLM Hallucination Evaluation Framework. [[paper](https://arxiv.org/abs/2407.10793)]
- **`ACL 2024`** **InstructProtein**: Aligning Human and Protein Language via Knowledge Instruction. [[paper](https://arxiv.org/abs/2310.03269)]
- **`Findings of ACL 2024`** **Knowledge Crosswords**: Geometric Knowledge Reasoning with Large Language Models. [[paper](https://arxiv.org/abs/2310.01290)]
- **`AAAI 2024`** **KGP**: Knowledge Graph Prompting for Multi-Document Question Answering. [[paper](https://arxiv.org/abs/2308.11730)]
- **`ACL 2024`** **MindMap**: Knowledge Graph Prompting Sparks Graph of Thoughts in Large Language Models. [[paper](https://arxiv.org/abs/2308.09729)] [[code](https://github.com/wyl-willing/MindMap)]
- **`AAAI 2024`** **KGR**: Mitigating Large Language Model Hallucinations via Autonomous Knowledge Graph-based Retrofitting. [[paper](https://arxiv.org/abs/2311.13314)]
- **`NeurIPS 2024`** **Plan-on-Graph**: Self-Correcting Adaptive Planning of Large Language Model on Knowledge Graphs. [[paper](https://arxiv.org/abs/2410.23875)]
- **`ICLR 2024`** **Reasoning on Graphs**: Faithful and Interpretable Large Language Model Reasoning. [[paper](https://arxiv.org/abs/2310.01061)] [[code](https://github.com/RManLuo/reasoning-on-graphs)]
- **`ICLR 2024`** **Think-on-Graph**: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph. [[paper](https://arxiv.org/abs/2307.07697)]
- **`ACL 2024`** Unlocking the Power of Large Language Models for Entity Alignment. [[paper](https://arxiv.org/abs/2402.15048)]
- **`arXiv 2024`** **GNN-RAG**: Graph Neural Retrieval for Large Language Model Reasoning. [[paper](https://arxiv.org/abs/2405.20139)] [[code](https://github.com/cmavro/gnn-rag)]
- **`arXiv 2024`** Graph-Based Retriever Captures the Long Tail of Biomedical Knowledge. [[paper](https://arxiv.org/abs/2402.12352)]
- **`arXiv 2024`** **keqing**: knowledge-based question answering is a nature chain-of-thought mentor of LLM. [[paper](https://arxiv.org/abs/2401.00426)]
- **`arXiv 2024`** Mitigating Hallucinations in Large Language Models via Self-Refinement-Enhanced Knowledge Retrieval. [[paper](https://arxiv.org/abs/2405.06545)]
- **`arXiv 2024`** Stepwise Self-Consistent Mathematical Reasoning with Large Language Models. [[paper](https://arxiv.org/abs/2402.17786)]
- **`Findings of EMNLP 2023`** **KG-GPT**: A General Framework for Reasoning on Knowledge Graphs Using Large Language Models. [[paper](https://arxiv.org/abs/2310.11220)]
- **`arXiv 2023`** **LARK**: Complex Logical Reasoning over Knowledge Graphs using Large Language Models. [[paper](https://arxiv.org/abs/2305.01157)] [[code](https://github.com/akirato/llm-kg-reasoning)]
- **`arXiv 2023`** **Graph Agent**: Explicit Reasoning Agent for Graphs. [[paper](https://arxiv.org/abs/2310.16421)]
- **`ACL 2019`** **ERNIE**: Enhanced Language Representation with Informative Entities. [[paper](https://aclanthology.org/P19-1139)] 📖
- **`arXiv 2019`** **KG-BERT**: BERT for Knowledge Graph Completion. [[paper](https://arxiv.org/abs/1909.03193)] [[code](https://github.com/yao8839836/kg-bert)] 📖
- **`Proceedings of the IEEE 2016`** A Review of Relational Machine Learning for Knowledge Graphs. [[paper](https://arxiv.org/abs/1503.00759)] 📖
- **`WWW 2007`** **YAGO**: A Core of Semantic Knowledge. [[paper](https://doi.org/10.1145/1242572.1242667)] [[project](https://yago-knowledge.org)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-2-2"></a>

#### Scene Graphs

- **`ICLR 2026`** **MomaGraph**: State-Aware Unified Scene Graphs with Vision-Language Model for Embodied Task Planning. [[paper](https://arxiv.org/abs/2512.16909)]
- **`ICLR 2025`** **LASER**: A Neuro-Symbolic Framework for Learning Spatio-Temporal Scene Graphs with Weak Supervision. [[paper](https://arxiv.org/abs/2304.07647)]
- **`ACL 2025`** **LLM Meets Scene Graph**: Can Large Language Models Understand and Generate Scene Graphs? A Benchmark and Empirical Study. [[paper](https://arxiv.org/abs/2505.19510)]
- **`CVPR 2025`** Open-Vocabulary Functional 3D Scene Graphs for Real-World Indoor Spaces. [[paper](https://arxiv.org/abs/2503.19199)] [[code](https://github.com/ZhangCYG/OpenFunGraph)] [[project](https://openfungraph.github.io/)]
- **`CVPR 2025`** **USG**: Universal Scene Graph Generation. [[paper](https://arxiv.org/abs/2503.15005)] 📖
- **`ICRA 2024`** **ConceptGraphs**: Open-Vocabulary 3D Scene Graphs for Perception and Planning. [[paper](https://arxiv.org/abs/2309.16650)]
- **`ICLR 2024`** **Davidsonian Scene Graph**: Improving Reliability in Fine-grained Evaluation for Text-to-Image Generation. [[paper](https://arxiv.org/abs/2310.18235)]
- **`CVPR 2024`** **Dysen-VDM**: Empowering Dynamics-Aware Text-to-Video Diffusion with LLMs. [[paper](https://arxiv.org/abs/2308.13812)]
- **`CVPR 2024`** **From Pixels to Graphs**: Open-Vocabulary Scene Graph Generation with Vision-Language Models. [[paper](https://arxiv.org/abs/2404.00906)]
- **`RSS 2024`** **HOV-SG**: Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation. [[paper](https://arxiv.org/abs/2403.17846)]
- **`CVPR 2024`** **LLM4SGG**: Large Language Models for Weakly Supervised Scene Graph Generation. [[paper](https://arxiv.org/abs/2310.10404)]
- **`CVPR 2024`** **Open3DSG**: Open-Vocabulary 3D Scene Graphs from Point Clouds with Queryable Objects and Open-Set Relationships. [[paper](https://arxiv.org/abs/2402.12259)]
- **`ECCV 2024`** **OpenPSG**: Open-set Panoptic Scene Graph Generation via Large Multimodal Models. [[paper](https://arxiv.org/abs/2407.11213)] [[code](https://github.com/franciszzj/openpsg)]
- **`ICRA 2024`** Optimal Scene Graph Planning with Large Language Model Guidance. [[paper](https://arxiv.org/abs/2309.09182)]
- **`ICAPS 2024`** **SayNav**: Grounding Large Language Models for Dynamic Planning to Navigation in New Environments. [[paper](https://arxiv.org/abs/2309.04077)]
- **`NeurIPS 2024`** **SDSGG**: Scene Graph Generation with Role-Playing Large Language Models. [[paper](https://arxiv.org/abs/2410.15364)]
- **`NeurIPS 2024`** **SG-Nav**: Online 3D Scene Graph Prompting for LLM-based Zero-shot Object Navigation. [[paper](https://arxiv.org/abs/2410.08189)]
- **`arXiv 2024`** **MoMa-LLM**: Language-Grounded Dynamic Scene Graphs for Interactive Object Search With Mobile Manipulation. [[paper](https://arxiv.org/abs/2403.08605)] [[code](https://github.com/robot-learning-freiburg/MoMa-LLM)]
- **`CoRL 2023`** **SayPlan**: Grounding Large Language Models using 3D Scene Graphs for Scalable Task Planning. [[paper](https://arxiv.org/abs/2307.06135)] 📖
- **`ACL 2023`** **Scene Graph as Pivoting**: Inference-time Image-free Unsupervised Multimodal Machine Translation with Visual Scene Hallucination. [[paper](https://arxiv.org/abs/2305.12256)] [[code](https://github.com/scofield7419/ummt-vsh)]
- **`CVPR 2017`** **CLEVR**: A Diagnostic Dataset for Compositional Language and Elementary Visual Reasoning. [[paper](https://doi.org/10.1109/cvpr.2017.215)] [[code](https://github.com/facebookresearch/clevr-dataset-gen)] [[project](https://cs.stanford.edu/people/jcjohns/clevr/)] 📖
- **`CVPR 2016`** **DenseCap**: Fully Convolutional Localization Networks for Dense Captioning. [[paper](https://arxiv.org/abs/1511.07571)] [[code](https://github.com/jcjohnson/densecap)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-2-3"></a>

#### Spatio-Temporal Representations

- **`CVPR 2026`** **Keep it SymPL**: Symbolic Projective Layout for Allocentric Spatial Reasoning in Vision-Language Models. [[paper](https://arxiv.org/abs/2602.19117)]
- **`NeurIPS 2026`** **Natural Synthesis**: Outperforming Reactive Synthesis Tools with Large Reasoning Models. [[paper](https://arxiv.org/abs/2605.15131)]
- **`Findings of ACL 2025`** Enhancing Transformation from Natural Language to Signal Temporal Logic Using LLMs with Diverse External Knowledge. [[paper](https://arxiv.org/abs/2505.20658)]
- **`ICML 2025`** Grammar-Forced Translation of Natural Language to Temporal Logic using LLMs. [[paper](https://arxiv.org/abs/2512.16814)]
- **`Findings of NAACL 2025`** Neuro-symbolic Training for Reasoning over Spatial Language. [[paper](https://arxiv.org/abs/2406.13828)] [[code](https://github.com/HLR/SpaRTUNQChain)]
- **`arXiv 2025`** **ConformalNL2LTL**: Translating Natural Language Instructions into Temporal Logic Formulas with Conformal Correctness Guarantees. [[paper](https://arxiv.org/abs/2504.21022)]
- **`ACL 2024`** **TG-LLM**: Large Language Models Can Learn Temporal Reasoning. [[paper](https://arxiv.org/abs/2401.06853)] [[code](https://github.com/xiongsiheng/tg-llm)]
- **`TMLR 2024`** **LLM-grounded Diffusion**: Enhancing Prompt Understanding of Text-to-Image Diffusion Models with Large Language Models. [[paper](https://arxiv.org/abs/2305.13655)] [[code](https://github.com/TonyLianLong/LLM-groundedDiffusion)]
- **`Findings of EMNLP 2024`** **Narrative-of-Thought**: Improving Temporal Reasoning of Large Language Models via Recounted Narratives. [[paper](https://arxiv.org/abs/2410.05558)] [[code](https://github.com/launchnlp/not)]
- **`ICRA 2024`** **Plug in the Safety Chip**: Enforcing Constraints for LLM-driven Robot Agents. [[paper](https://arxiv.org/abs/2309.09919)]
- **`ECCV 2024`** **NSVS-TL**: Towards Neuro-Symbolic Video Understanding. [[paper](https://arxiv.org/abs/2403.11021)]
- **`FMCAD 2024`** Translating Natural Language to Temporal Logics with Large Language Models and Model Checkers. [[paper](https://doi.org/10.34727/2024/isbn.978-3-85448-065-5_17)]
- **`arXiv 2024`** **Nl2Hltl2Plan**: Scaling Up Natural Language Understanding for Multi-Robots Through Hierarchical Temporal Logic Task Representation. [[paper](https://arxiv.org/abs/2408.08188)]
- **`arXiv 2024`** **SELP**: Generating Safe and Efficient Task Plans for Robot Agents with Large Language Models. [[paper](https://arxiv.org/abs/2409.19471)] [[code](https://github.com/lt-asset/selp)]
- **`CoRL 2023`** **Lang2LTL**: Grounding Complex Natural Language Commands for Temporal Tasks in Unseen Environments. [[paper](https://arxiv.org/abs/2302.11649)]
- **`NeurIPS 2023`** **LayoutGPT**: Compositional Visual Planning and Generation with Large Language Models. [[paper](https://arxiv.org/abs/2305.15393)] [[code](https://github.com/weixi-feng/layoutgpt)] [[project](https://layoutgpt.github.io)]
- **`AAAI 2023`** NL2LTL - a Python Package for Converting Natural Language (NL) Instructions to Linear Temporal Logic (LTL) Formulas. [[paper](https://doi.org/10.1609/aaai.v37i13.27068)]
- **`CAV 2023`** **nl2spec**: Interactively Translating Unstructured Natural Language to Temporal Logics with Large Language Models. [[paper](https://arxiv.org/abs/2303.04864)]
- **`arXiv 2023`** **CoS**: Chain-of-Symbol Prompting Elicits Planning in Large Langauge Models. [[paper](https://arxiv.org/abs/2305.10276)] [[code](https://github.com/hanxuhu/chain-of-symbol-planning)]
- **`arXiv 2023`** Conformal Temporal Logic Planning using Large Language Models. [[paper](https://arxiv.org/abs/2309.10092)]
- **`arXiv 2023`** Data-Efficient Learning of Natural Language to Linear Temporal Logic Translators for Robot Task Specification. [[paper](https://arxiv.org/abs/2303.08006)] [[code](https://github.com/Cranial-XIX/llm-pddl)]
- **`arXiv 2023`** Unlocking Temporal Question Answering for Large Language Models with Tailor-Made Reasoning Logic. [[paper](https://arxiv.org/abs/2305.15014)]
- **`arXiv 2023`** **VPGen**: Visual Programming for Text-to-Image Generation and Evaluation. [[paper](https://arxiv.org/abs/2305.15328)]
- **`Artificial Intelligence 2000`** **SSH**: The Spatial Semantic Hierarchy. [[paper](https://doi.org/10.1016/S0004-3702(00)00017-5)] 📖
- **`KR 1992`** **RCC**: A Spatial Logic Based on Regions and Connection.  📖
- **`IEEE Transactions on Computers 1983`** **Spatial Planning**: A Configuration Space Approach. [[paper](https://doi.org/10.1109/TC.1983.1676196)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-2-4"></a>

#### Causal and Event Representations

- **`KDD 2025`** Causal Discovery through Synergizing Large Language Model and Data-Driven Reasoning. [[paper](https://doi.org/10.1145/3711896.3736874)]
- **`ICLR 2025`** **Causal Order**: The Key to Leveraging Imperfect Experts in Causal Inference. [[paper](https://arxiv.org/abs/2310.15117)]
- **`ACL 2025`** **CausalGraphBench**: a Benchmark for Evaluating Language Models capabilities of Causal Graph discovery. [[paper](https://aclanthology.org/2025.acl-srw.16)]
- **`Findings of ACL 2025`** **CausalRAG**: Integrating Causal Graphs into Retrieval-Augmented Generation. [[paper](https://arxiv.org/abs/2503.19878)]
- **`IEEE TAI 2025`** Integrating Large Language Model for Improved Causal Discovery. [[paper](https://arxiv.org/abs/2306.16902)]
- **`TKDE 2025`** LLM-Driven Causal Discovery via Harmonized Prior. [[paper](https://doi.org/10.1109/TKDE.2025.3528461)]
- **`arXiv 2025`** **Causal-Copilot**: An Autonomous Causal Analysis Agent. [[paper](https://arxiv.org/abs/2504.13263)] [[code](https://github.com/Lancelot39/Causal-Copilot)] [[project](https://causalcopilot.com/)]
- **`ICLR 2024`** **Causal Modelling Agents**: Causal Graph Discovery through Synergising Metadata- and Data-driven Reasoning. [[paper](https://openreview.net/forum?id=PxEWdMWSoT)]
- **`arXiv 2024`** **ALCM**: Autonomous LLM-Augmented Causal Discovery Framework. [[paper](https://arxiv.org/abs/2405.01744)]
- **`arXiv 2024`** **COAT**: Discovering and Reasoning of Causality in the Hidden World with Large Language Models. [[paper](https://arxiv.org/abs/2402.03941)]
- **`arXiv 2024`** Efficient Causal Graph Discovery Using Large Language Models. [[paper](https://arxiv.org/abs/2402.01207)] [[code](https://github.com/superkaiba/causal-llm-bfs)]
- **`ACL 2023`** **Code4Struct**: Code Generation for Few-Shot Event Structure Prediction. [[paper](https://arxiv.org/abs/2210.12810)] [[code](https://github.com/xingyaoww/code4struct)]
- **`ACL 2023`** Open-Domain Hierarchical Event Schema Induction by Incremental Prompting and Verification. [[paper](https://arxiv.org/abs/2307.01972)]
- **`arXiv 2023`** Can large language models build causal graphs?. [[paper](https://arxiv.org/abs/2303.05279)]
- **`arXiv 2023`** Causal Discovery with Language Models as Imperfect Experts. [[paper](https://arxiv.org/abs/2307.02390)]
- **`arXiv 2023`** Causal Structure Learning Supervised by Large Language Model. [[paper](https://arxiv.org/abs/2311.11689)]
- **`Cambridge University Press 2009`** **Causality**: Models, Reasoning, and Inference. [[paper](https://doi.org/10.1017/CBO9780511803161)] 📖
- **`New Generation Computing 1986`** **Event Calculus**: A Logic-Based Calculus of Events. [[paper](https://doi.org/10.1007/BF03037383)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-2-5"></a>

#### Executable Physical Representations

- **`ICLR 2026`** **MultiMat**: Multimodal Program Synthesis for Procedural Materials using Large Multimodal Models. [[paper](https://arxiv.org/abs/2509.22151)]
- **`arXiv 2026`** Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning. [[paper](https://arxiv.org/abs/2601.11109)]
- **`3DV 2025`** **3D-GPT**: Procedural 3D Modeling with Large Language Models. [[paper](https://arxiv.org/abs/2310.12945)] [[code](https://github.com/Chuny1/3DGPT)]
- **`ICLR 2025`** **Articulate-Anything**: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model. [[paper](https://arxiv.org/abs/2410.13882)] [[code](https://github.com/vlongle/articulate-anything)] [[project](https://articulate-anything.github.io/)]
- **`ICCV 2025`** **CAD-Recode**: Reverse Engineering CAD Code From Point Clouds. [[paper](https://arxiv.org/abs/2412.14042)] [[code](https://github.com/filaPro/cad-recode)]
- **`ICLR 2025`** **CADCodeVerify**: Generating CAD Code with Vision-Language Models for 3D Designs. [[paper](https://arxiv.org/abs/2410.05340)]
- **`CVPR 2025`** **PhysVLM**: Enabling Visual Language Models to Understand Robotic Physical Reachability. [[paper](https://arxiv.org/abs/2503.08481)] 📖
- **`arXiv 2025`** **BlenderGym**: Benchmarking Foundational Model Systems for Graphics Editing. [[paper](https://arxiv.org/abs/2504.01786)] [[code](https://github.com/richard-guyunqi/BlenderGym-Open)]
- **`arXiv 2025`** **LL3M**: Large Language 3D Modelers. [[paper](https://arxiv.org/abs/2508.08228)] [[code](https://github.com/threedle/ll3m)] [[project](https://threedle.github.io/ll3m)]
- **`CVPR 2024`** **ChatScene**: Knowledge-Enabled Safety-Critical Scenario Generation for Autonomous Vehicles. [[paper](https://arxiv.org/abs/2405.14062)]
- **`CoRL 2024`** **GenSim2**: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs. [[paper](https://arxiv.org/abs/2410.03645)] [[code](https://github.com/GenSim2/GenSim2)]
- **`ICLR 2024`** **GenSim**: Generating Robotic Simulation Tasks via Large Language Models. [[paper](https://arxiv.org/abs/2310.01361)] [[code](https://github.com/liruiw/gensim)]
- **`CVPR 2024`** **Holodeck**: Language Guided Generation of 3D Embodied AI Environments. [[paper](https://arxiv.org/abs/2312.09067)] [[code](https://github.com/allenai/Holodeck)]
- **`ICML 2024`** **RoboGen**: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation. [[paper](https://arxiv.org/abs/2311.01455)]
- **`ICML 2024`** **SceneCraft**: An LLM Agent for Synthesizing 3D Scene as Blender Code. [[paper](https://arxiv.org/abs/2403.01248)]
- **`CVPR Workshops 2024`** **GPT4Motion**: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning. [[paper](https://arxiv.org/abs/2311.12631)] [[code](https://github.com/jiaxilv/GPT4Motion)]
- **`arXiv 2022`** **Mind's Eye**: Grounded Language Model Reasoning through Simulation. [[paper](https://arxiv.org/abs/2210.05359)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-3"></a>

### States, Goals and Actions

<a id="sec-r-3-1"></a>

#### PDDL and Action Models

- **`Conference on Algebraic Informatics 2026`** Generating Domain Models for Automated Planning from Natural Language Descriptions. [[paper](https://doi.org/10.1109/CAI68641.2026.11536232)]
- **`ICLR 2026`** **One Demo Is All It Takes**: Planning Domain Derivation with LLMs from A Single Demonstration. [[paper](https://arxiv.org/abs/2505.18382)]
- **`ICAPS 2026`** **Planning in the LLM Era**: Building for Reliability and Efficiency. [[paper](https://arxiv.org/abs/2605.21902)]
- **`ICLR 2026`** **Simulation to Rules**: A Dual-VLM Framework for Formal Visual Planning. [[paper](https://arxiv.org/abs/2510.03182)]
- **`KDD 2025`** **AgentGen**: Enhancing Planning Abilities for Large Language Model based Agent via Environment and Task Generation. [[paper](https://arxiv.org/abs/2408.00764)] [[code](https://github.com/Aaron617/AgentGen)]
- **`ICLR 2025`** **From An LLM Swarm To A PDDL-Empowered HIVE**: Planning Self-Executed Instructions In A Multi-Modal Jungle. [[paper](https://arxiv.org/abs/2412.12839)]
- **`ICRA 2025`** Here's your PDDL Problem File! On Using VLMs for Generating Symbolic PDDL Problem Files. [[paper](https://doi.org/10.1109/ICRA55743.2025.11127832)]
- **`ICML 2025`** Make Planning Research Rigorous Again!. [[paper](https://arxiv.org/abs/2505.21674)]
- **`ACL 2025`** On the Limit of Language Models as Planning Formalizers. [[paper](https://arxiv.org/abs/2412.09879)]
- **`NeurIPS 2025`** **UniDomain**: Pretraining a Unified PDDL Domain from Real-World Demonstrations for Generalizable Robot Task Planning. [[paper](https://arxiv.org/abs/2507.21545)]
- **`arXiv 2025`** Improved Generalized Planning with LLMs through Strategy Refinement and Reflection. [[paper](https://arxiv.org/abs/2508.13876)]
- **`arXiv 2025`** **Language Models For Generalised PDDL Planning**: Synthesising Sound and Programmatic Policies. [[paper](https://arxiv.org/abs/2508.18507)] [[code](https://github.com/DillonZChen/lmplan)]
- **`arXiv 2025`** **Teaching LLMs to Plan**: Logical Chain-of-Thought Instruction Tuning for Symbolic Planning. [[paper](https://arxiv.org/abs/2509.13351)]
- **`AAAI 2024`** Can LLMs Fix Issues with Reasoning Models? Towards More Likely Models for AI Planning. [[paper](https://arxiv.org/abs/2311.13720)]
- **`AAAI 2024`** Generalized Planning in PDDL Domains with Pretrained Large Language Models. [[paper](https://arxiv.org/abs/2305.11014)] [[code](https://github.com/tomsilver/llm-genplan)]
- **`RSS 2024`** **InterPreT**: Interactive Predicate Learning from Language Feedback for Generalizable Task Planning. [[paper](https://arxiv.org/abs/2405.19758)]
- **`ICRA 2024`** **ISR-LLM**: Iterative Self-Refined Large Language Model for Long-Horizon Sequential Task Planning. [[paper](https://arxiv.org/abs/2308.13724)] [[code](https://github.com/ma-labo/ISR-LLM)]
- **`NeurIPS 2024`** Leveraging Environment Interaction for Automated PDDL Translation and Planning with Large Language Models. [[paper](https://arxiv.org/abs/2407.12979)] [[code](https://github.com/BorealisAI/llm-pddl-planning)]
- **`*SEM 2024`** **PDDLEGO**: Iterative Planning in Textual Environments. [[paper](https://arxiv.org/abs/2405.19793)] [[code](https://github.com/zharry29/nl-to-pddl)]
- **`ICRA 2024`** **ViLaIn**: Vision-Language Interpreter for Robot Task Planning. [[paper](https://arxiv.org/abs/2311.00967)] [[code](https://github.com/omron-sinicx/ViLaIn)]
- **`arXiv 2024`** **NL2Plan**: Robust LLM-Driven Planning from Minimal Text Descriptions. [[paper](https://arxiv.org/abs/2405.04215)] [[code](https://github.com/mrlab-ai/NL2Plan)]
- **`arXiv 2024`** **PROC2PDDL**: Open-Domain Planning Representations from Texts. [[paper](https://arxiv.org/abs/2403.00092)] [[code](https://github.com/zharry29/proc2pddl)]
- **`Autonomous Robots 2023`** Integrating action knowledge and LLMs for task planning and situation handling in open worlds. [[paper](https://arxiv.org/abs/2305.17590)] [[code](https://github.com/yding25/GPT-Planner)]
- **`AAAI 2023`** **There and Back Again**: Extracting Formal Domains for Controllable Neurosymbolic Story Authoring. [[paper](https://doi.org/10.1609/aiide.v19i1.27502)] [[code](https://github.com/alex-calderwood/there-and-back)]
- **`arXiv 2023`** Learning adaptive planning representations with natural language guidance. [[paper](https://arxiv.org/abs/2312.08566)]
- **`arXiv 2023`** **The Neuro-Symbolic Inverse Planning Engine (NIPE)**: Modeling Probabilistic Social Inferences from Linguistic Inputs. [[paper](https://arxiv.org/abs/2306.14325)]
- **`arXiv 2023`** Translating Natural Language to Planning Goals with Large-Language Models. [[paper](https://arxiv.org/abs/2302.05128)] [[code](https://github.com/clear-nus/gpt-pddl)]
- **`ICAPS 2012`** **OPTIC**: Temporal Planning with Preferences and Time-Dependent Continuous Costs. [[paper](https://doi.org/10.1609/icaps.v22i1.13509)] 📖
- **`JAIR 2006`** The Fast Downward Planning System. [[paper](https://doi.org/10.1613/jair.1705)] [[code](https://github.com/aibasel/downward)] [[project](https://www.fast-downward.org)] 📖
- **`JAIR 2001`** **The FF Planning System**: Fast Plan Generation Through Heuristic Search. [[paper](https://doi.org/10.1613/jair.855)] 📖
- **`Yale CVC Technical Report 1998`** PDDL – The Planning Domain Definition Language.  📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-3-2"></a>

#### Constraint Satisfaction and Optimization

- **`KDD 2026`** **AlphaOPT**: Formulating Optimization Programs with Self-Improving LLM Experience Library. [[paper](https://arxiv.org/abs/2510.18428)] [[code](https://github.com/Minw913/AlphaOPT)]
- **`ICML 2026`** **CALM Before the STORM**: Unlocking Native Reasoning for Optimization Modeling. [[paper](https://arxiv.org/abs/2510.04204)]
- **`ICML 2026`** Draft-and-Audit Reinforcement Learning for Optimization Modeling. [[paper](https://openreview.net/forum?id=3rzJANFrMp)]
- **`NeurIPS 2026`** **FLARE**: Verifying MILP Reformulations with LLM-Based Theorem Proving. [[paper](https://arxiv.org/abs/2608.25220)]
- **`ICML 2026`** **NEMO**: Execution-Aware Optimization Modeling via Autonomous Coding Agents. [[paper](https://arxiv.org/abs/2601.21372)]
- **`NeurIPS 2026`** **ReLoop**: Structured Modeling and Behavioral Verification for Reliable LLM-Based Optimization. [[paper](https://arxiv.org/abs/2602.15983)] [[code](https://github.com/junbolian/ReLoop)]
- **`ICLR 2026`** **StepORLM**: A Self-Evolving Framework With Generative Process Supervision For Operations Research Language Models. [[paper](https://arxiv.org/abs/2509.22558)]
- **`ICML 2025`** Autoformulation of Mathematical Optimization Models Using LLMs. [[paper](https://arxiv.org/abs/2411.01679)]
- **`EMNLP 2025`** **ConstraintLLM**: A Neuro-Symbolic Framework for Industrial-Level Constraint Programming. [[paper](https://aclanthology.org/2025.emnlp-main.809/)] [[code](https://github.com/william4s/ConstraintLLM)]
- **`ICML 2025`** Large Language Model-driven Large Neighborhood Search for Large-Scale MILP Problems. [[paper](https://openreview.net/forum?id=teUg2pMrF0)]
- **`ICLR 2025`** **LLMOPT**: Learning to Define and Solve General Optimization Problems from Scratch. [[paper](https://arxiv.org/abs/2410.13213)] [[code](https://github.com/caigaojiang/llmopt)]
- **`NeurIPS 2025`** **OptiTree**: Hierarchical Thoughts Generation with Tree Search for LLM Optimization Modeling. [[paper](https://arxiv.org/abs/2510.22192)]
- **`ICML 2025`** **OptMATH**: A Scalable Bidirectional Data Synthesis Framework for Optimization Modeling. [[paper](https://arxiv.org/abs/2502.11102)]
- **`ACL 2025`** **Personal Travel Solver**: A Preference-Driven LLM-Solver System for Travel Planning. [[paper](https://aclanthology.org/2025.acl-long.1339)]
- **`ICLR 2025`** **Planning Anything with Rigor**: General-Purpose Zero-Shot Planning with LLM-based Formalized Programming. [[paper](https://arxiv.org/abs/2410.12112)] [[code](https://github.com/yih301/LLMFP)] [[project](https://sites.google.com/view/llmfp)]
- **`NeurIPS 2025`** **Solver-Informed RL**: Grounding Large Language Models for Authentic Optimization Modeling. [[paper](https://arxiv.org/abs/2505.11792)] [[code](https://github.com/Cardinal-Operations/SIRL)]
- **`CP 2024`** Constraint Modelling with LLMs Using In-Context Learning. [[paper](https://doi.org/10.4230/LIPIcs.CP.2024.20)]
- **`arXiv 2024`** Automata-based constraints for language model decoding. [[paper](https://arxiv.org/abs/2407.08103)]
- **`arXiv 2024`** **CaStL**: Constraints as Specifications Through Llm Translation for Long-Horizon Task and Motion Planning. [[paper](https://arxiv.org/abs/2410.22225)]
- **`KR 2023`** Leveraging Large Language Models to Generate Answer Set Programs. [[paper](https://arxiv.org/abs/2307.07699)] [[code](https://github.com/azreasoners/gpt-asp-rules)]
- **`NeurIPS 2023`** Neuro-symbolic Learning Yielding Logical Constraints. [[paper](https://arxiv.org/abs/2410.20957)] [[code](https://github.com/Lizn-zn/Nesy-Programming)]
- **`NeurIPS 2021`** **Beta-CROWN**: Efficient Bound Propagation with Per-neuron Split Constraints for Neural Network Robustness Verification. [[paper](https://arxiv.org/abs/2103.06624)]
- **`KBS 2021`** **Regularizing deep networks with prior knowledge**: A constraint-based approach. [[paper](https://doi.org/10.1016/J.KNOSYS.2021.106989)]
- **`arXiv 2019`** **PDP**: A General Neural Framework for Learning Constraint Satisfaction Solvers. [[paper](https://arxiv.org/abs/1903.01969)]
- **`Elsevier 2006`** Handbook of Constraint Programming. [[paper](https://doi.org/10.1016/S1574-6526(06)X8001-X)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-r-3-3"></a>

#### Symbolic State and Belief

- **`AAAI 2026`** **ProRAC**: A Neuro-symbolic Method for Reasoning about Actions with LLM-based Progression. [[paper](https://arxiv.org/abs/2511.15069)]
- **`PVLDB 2025`** **SagaLLM**: Context Management, Validation, and Transaction Guarantees for Multi-Agent LLM Planning. [[paper](https://arxiv.org/abs/2503.11951)]
- **`COLM 2024`** **StateFlow**: Enhancing LLM Task-Solving through State-Driven Workflows. [[paper](https://arxiv.org/abs/2403.11322)]
- **`ICRA 2024`** **Statler**: State-Maintaining Language Models for Embodied Reasoning. [[paper](https://arxiv.org/abs/2306.17840)] [[code](https://github.com/ripl/statler)]
- **`arXiv 2024`** **StateAct**: Enhancing LLM Base Agents via Self-prompting and State-tracking. [[paper](https://arxiv.org/abs/2410.02810)] [[code](https://github.com/ai-nikolai/stateact)]
- **`NeurIPS 2023`** **LLM-MCTS**: Large Language Models as Commonsense Knowledge for Large-Scale Task Planning. [[paper](https://arxiv.org/abs/2305.14078)]
- **`ACL 2023`** **Minding Language Models’ (Lack of) Theory of Mind**: A Plug-and-Play Multi-Character Belief Tracker. [[paper](https://arxiv.org/abs/2306.00924)]
- **`EMNLP 2023`** Theory of Mind for Multi-Agent Collaboration via Large Language Models. [[paper](https://arxiv.org/abs/2310.10701)] [[code](https://github.com/romanlee6/multi_LLM_comm)]
- **`arXiv 2023`** **LLM-State**: Open World State Representation for Long-horizon Task Planning with Large Language Model. [[paper](https://arxiv.org/abs/2311.17406)]
- **`CoRL 2022`** **Do As I Can, Not As I Say**: Grounding Language in Robotic Affordances. [[paper](https://arxiv.org/abs/2204.01691)] [[project](https://say-can.github.io/)] 📖
- **`ICML 2022`** **Language Models as Zero-Shot Planners**: Extracting Actionable Knowledge for Embodied Agents. [[paper](https://arxiv.org/abs/2201.07207)] [[code](https://github.com/huangwl18/language-planner)] [[project](https://huangwl18.github.io/language-planner)] 📖
- **`Annual Review of Control, Robotics, and Autonomous Systems 2021`** **TAMP survey**: Integrated Task and Motion Planning. [[paper](https://arxiv.org/abs/2010.01083)] 📖
- **`NeurIPS 2018`** **Neural-Symbolic VQA**: Disentangling Reasoning from Vision and Language Understanding. [[paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/5e388103a391daabe3de1d76a6739ccd-Abstract.html)] [[code](https://github.com/kexinyi/ns-vqa)] 📖
- **`Wiley 2007`** Programming Multi-Agent Systems in AgentSpeak Using Jason. [[paper](https://doi.org/10.1002/9780470061848)] [[code](https://github.com/jason-lang/jason)] 📖
- **`MIT Press 2005`** Probabilistic Robotics.  📖
- **`MAAMAW 1996`** **AgentSpeak(L)**: BDI agents speak out in a logical computable language. [[paper](https://doi.org/10.1007/BFb0031845)] 📖
- **`IJCAI 1989`** Decision-Making in an Embedded Reasoning System. [[paper](https://www.ijcai.org/proceedings/1989/156)] 📖
- **`Proceedings of the IEEE 1986`** **PRS**: Procedural knowledge. [[paper](https://doi.org/10.1109/PROC.1986.13639)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a"></a>

---

## <img src="assets/nav/icon-a.png" height="30" align="top" alt=""> Integration Patterns

> Five ways to combine a foundation model with symbolic computation, ordered by where that computation happens: inside the model's own trace, in an external engine, in a search loop, in a persistent store, or in training.

<p align="center"><img src="assets/figures/patterns.png" width="92%" alt="Five integration patterns"></p>

<a id="sec-a-1"></a>

### Pattern 1 · Neural-Simulated Symbolic Reasoning

*The model writes and follows symbolic structure in its own output, such as logical forms or structured steps, without handing execution to an external engine.*

<a id="sec-a-1-1"></a>

#### From Natural Language to Explicit Symbolic Traces

- **`NeurIPS 2026`** **Code as Explanations**: Executable and Verifiable LLM Explanations. [[paper](https://arxiv.org/abs/2611.14704)]
- **`Findings of ACL 2026`** **From Query to Logic**: Ontology-Driven Multi-Hop Reasoning in LLMs. [[paper](https://arxiv.org/abs/2508.01424)]
- **`ICLR 2026`** **MoT**: Learning to Reason via Mixture-of-Thought for Logical Reasoning. [[paper](https://arxiv.org/abs/2505.15817)] [[code](https://github.com/zhengkid/Truth_Table_Logical_Reasoning)]
- **`AAAI 2026`** **LogicFlow**: Integrating Symbolic Deduction and Gradient-Based Reasoning in Large Language Models. [[paper](https://openreview.net/forum?id=5XzVX6MXCp)]
- **`ACL 2025`** **Chain-of-Reasoning**: Towards Unified Mathematical Reasoning in Large Language Models via a Multi-Paradigm Perspective. [[paper](https://arxiv.org/abs/2501.11110)]
- **`ACL 2025`** **SWAP**: Deliberate Reasoning in Language Models as Structure-Aware Planning with an Accurate World Model. [[paper](https://arxiv.org/abs/2410.03136)] [[code](https://github.com/xiongsiheng/SWAP)]
- **`EMNLP 2025`** Do Large Language Models Excel in Complex Logical Reasoning with Formal Language?. [[paper](https://arxiv.org/abs/2505.16998)] [[code](https://github.com/jiangjin1999/formaleval)]
- **`ACL 2025`** **QuaSAR**: Improving Chain-of-Thought Reasoning via Quasi-Symbolic Abstractions. [[paper](https://arxiv.org/abs/2502.12616)]
- **`EMNLP 2025`** Improving Rule-based Reasoning in LLMs using Neurosymbolic Representations. [[paper](https://arxiv.org/abs/2502.01657)]
- **`NAACL 2025`** **Logic-of-Thought**: Injecting Logic into Contexts for Full Reasoning in Large Language Models. [[paper](https://arxiv.org/abs/2409.17539)] 📖
- **`Findings of NAACL 2025`** **CaRing**: Neuro-Symbolic Integration Brings Causal and Reliable Reasoning Proofs. [[paper](https://arxiv.org/abs/2311.09802)] [[code](https://github.com/DAMO-NLP-SG/CaRing)]
- **`TOSEM 2025`** **SCoT**: Structured Chain-of-Thought Prompting for Code Generation. [[paper](https://arxiv.org/abs/2305.06599)] 📖
- **`ICLR 2025`** To CoT or not to CoT? Chain-of-thought helps mainly on math and symbolic reasoning. [[paper](https://arxiv.org/abs/2409.12183)] [[code](https://github.com/Zayne-sprague/To-CoT-or-not-to-CoT)] 📖
- **`arXiv 2025`** **Typed Chain-of-Thought**: A Curry-Howard Framework for Verifying LLM Reasoning. [[paper](https://arxiv.org/abs/2510.01069)]
- **`Findings of ACL 2024`** **Chain of Logic**: Rule-Based Reasoning with Large Language Models. [[paper](https://aclanthology.org/2024.findings-acl.159/)] 📖
- **`COLM 2024`** Chain-of-Symbol Prompting For Spatial Reasoning in Large Language Models. [[paper](https://doi.org/10.52202/087200-0026)] [[code](https://github.com/hanxuhu/chain-of-symbol-planning)]
- **`IJCNN 2024`** **ChatLogic**: Integrating Logic Programming with Large Language Models for Multi-Step Reasoning. [[paper](https://arxiv.org/abs/2407.10162)] [[code](https://github.com/Strong-AI-Lab/ChatLogic)] 📖
- **`ACL 2024`** **SymbCoT**: Faithful Logical Reasoning via Symbolic Chain-of-Thought. [[paper](https://arxiv.org/abs/2405.18357)] [[code](https://github.com/Aiden0526/SymbCoT)] 📖
- **`ACL 2024`** **Symbol-LLM**: Towards Foundational Symbol-centric Interface For Large Language Models. [[paper](https://arxiv.org/abs/2311.09278)] [[code](https://github.com/xufangzhi/Symbol-LLM)]
- **`NeSy 2024`** **TIC**: Translate-Infer-Compile for Accurate "Text to Plan" Using LLMs and Logical Representations. [[paper](https://arxiv.org/abs/2402.06608)]
- **`arXiv 2024`** Can Language Models Pretend Solvers? Logic Code Simulation with LLMs. [[paper](https://arxiv.org/abs/2403.16097)]
- **`arXiv 2024`** **FLARE**: Faithful Logic-Aided Reasoning and Exploration. [[paper](https://arxiv.org/abs/2410.11900)]
- **`arXiv 2024`** **Formal-LLM**: Integrating Formal Language and Natural Language for Controllable LLM-based Agents. [[paper](https://arxiv.org/abs/2402.00798)] [[code](https://github.com/agiresearch/Formal-LLM)] 📖
- **`arXiv 2024`** Leveraging LLMs for Hypothetical Deduction in Logical Inference: A Neuro-Symbolic Approach. [[paper](https://arxiv.org/abs/2410.21779)]
- **`arXiv 2024`** **Thought-Like-Pro**: Enhancing Reasoning of Large Language Models through Self-Bootstrapped Prolog-based Chain-of-Thought. [[paper](https://arxiv.org/abs/2407.14562)]
- **`Findings of ACL 2023`** Challenging BIG-Bench Tasks and Whether Chain-of-Thought Can Solve Them. [[paper](https://arxiv.org/abs/2210.09261)] 📖
- **`NeurIPS 2023`** **Natural Program**: Deductive Verification of Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2306.03872)] [[code](https://github.com/lz1oceani/verify_cot)]
- **`IJCNLP-AACL 2023`** Faithful Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2301.13379)] [[code](https://github.com/veronica320/faithful-cot)] 📖
- **`ACL 2023`** **LAMBADA**: Backward Chaining for Automated Reasoning in Natural Language. [[paper](https://arxiv.org/abs/2212.13894)]
- **`Findings of EMNLP 2023`** **LogiCoT**: Logical Chain-of-Thought Instruction-Tuning Data Collection with GPT-4. [[paper](https://arxiv.org/abs/2305.12147)] [[code](https://github.com/csitfun/logicot)]
- **`ACL 2023`** **MathPrompter**: Mathematical Reasoning using Large Language Models. [[paper](https://arxiv.org/abs/2303.05398)] 📖
- **`NeurIPS 2022`** **CoT**: Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. [[paper](https://arxiv.org/abs/2201.11903)] 📖
- **`arXiv 2022`** **Selection-Inference**: Exploiting Large Language Models for Interpretable Logical Reasoning. [[paper](https://arxiv.org/abs/2205.09712)]
- **`arXiv 2021`** **Show Your Work**: Scratchpads for Intermediate Computation with Language Models. [[paper](https://arxiv.org/abs/2112.00114)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-1-2"></a>

#### Grounded Traces in Multimodal Reasoning

- **`ICLR 2026`** **AutoGPS**: Automated Geometry Problem Solving via Multimodal Formalization and Deductive Reasoning. [[paper](https://arxiv.org/abs/2505.23381)]
- **`AAAI 2026`** **Concept-RuleNet**: Grounded Multi-Agent Neurosymbolic Reasoning in Vision Language Models. [[paper](https://arxiv.org/abs/2511.11751)]
- **`ICLR 2026`** **DeepEyes**: Incentivizing "Thinking with Images" via Reinforcement Learning. [[paper](https://arxiv.org/abs/2505.14362)]
- **`AAAI 2026`** **From Symbolic Perception to Logical Deduction**: A Framework for Guiding Language Models in Geometric Reasoning. [[paper](https://arxiv.org/abs/2609.10335)]
- **`CVPR 2026`** **GCoT**: Grounded Chain-of-Thought for Multimodal Large Language Models. [[paper](https://arxiv.org/abs/2503.12799)] [[code](https://github.com/DoubtedSteam/MM-GCoT)] 📖
- **`CVPR 2026`** **Hilbert-Geo**: Solving Solid Geometric Problems by Neural-Symbolic Reasoning. [[paper](https://arxiv.org/abs/2605.16385)]
- **`ICML 2026`** **Open-o3 Video**: Grounded Video Reasoning with Explicit Spatio-Temporal Evidence. [[paper](https://arxiv.org/abs/2510.20579)] [[code](https://github.com/marinero4972/Open-o3-Video)] [[project](https://marinero4972.github.io/projects/Open-o3-Video/)]
- **`ICML 2026`** **Scene Graph Thinking**: Reinforcing Structured Visual Reasoning for Multimodal Large Language Models. [[paper](https://arxiv.org/abs/2607.05716)]
- **`ICLR 2026`** **SceneCOT**: Eliciting Grounded Chain-of-Thought Reasoning in 3D Scenes. [[paper](https://arxiv.org/abs/2510.16714)]
- **`Findings of ACL 2026`** **ToolGate**: Contract-Grounded and Verified Tool Execution for LLMs. [[paper](https://arxiv.org/abs/2601.04688)]
- **`ICLR 2026`** **Traceable Evidence Enhanced Visual Grounded Reasoning**: Evaluation and Method. [[paper](https://openreview.net/forum?id=zwMpimSZEq)]
- **`ICLR 2026`** **VGR**: Visual Grounded Reasoning. [[paper](https://arxiv.org/abs/2506.11991)] [[project](https://huggingface.co/BytedanceDouyinContent/VGR)]
- **`arXiv 2026`** **Beyond Symbolic Solving**: Multi Chain-of-Thought Voting for Geometric Reasoning in Large Language Models. [[paper](https://arxiv.org/abs/2604.00890)]
- **`arXiv 2026`** **Neuro-Symbolic Drive**: Rule-Grounded Faithful Reasoning for Driving VLAs. [[paper](https://arxiv.org/abs/2606.23938)]
- **`CVPR 2025`** **Argus**: Vision-Centric Reasoning with Grounded Chain-of-Thought. [[paper](https://arxiv.org/abs/2505.23766)]
- **`ICLR 2025`** **CogCoM**: A Visual Language Model with Chain-of-Manipulations Reasoning. [[paper](https://arxiv.org/abs/2402.04236)] [[code](https://github.com/thudm/cogcom)]
- **`ACM MM 2025`** Enhancing the Geometric Problem-Solving Ability of Multimodal LLMs via Symbolic-Neural Integration. [[paper](https://arxiv.org/abs/2504.12773)] [[code](https://github.com/ycpnotfound/geogen)]
- **`IJCAI 2025`** **FGeo-HyperGNet**: Geometric Problem Solving Integrating FormalGeo Symbolic System and Hypergraph Neural Network. [[paper](https://arxiv.org/abs/2402.11461)]
- **`AAAI 2025`** **GNS**: Solving Plane Geometry Problems by Neural-Symbolic Reasoning with Multi-Modal LLMs. [[paper](https://doi.org/10.1609/aaai.v39i23.34679)]
- **`NeurIPS 2025`** **GRIT**: Teaching MLLMs to Think with Images. [[paper](https://arxiv.org/abs/2505.15879)] [[code](https://github.com/eric-ai-lab/GRIT)] [[project](https://grounded-reasoning.github.io)]
- **`NeurIPS 2025`** **ViGoRL**: Grounded Reinforcement Learning for Visual Reasoning. [[paper](https://arxiv.org/abs/2505.23678)] [[code](https://github.com/Gabesarch/grounded-rl)] [[project](https://visually-grounded-rl.github.io/)]
- **`ICLR 2025`** Interleaved Scene Graphs for Interleaved Text-and-Image Generation Assessment. [[paper](https://arxiv.org/abs/2411.17188)] [[code](https://github.com/Dongping-Chen/ISG)]
- **`ICCV 2025`** **Pi-GPS**: Enhancing Geometry Problem Solving by Unleashing the Power of Diagrammatic Information. [[paper](https://arxiv.org/abs/2503.05543)]
- **`AAAI 2025`** **Planning in the Dark**: LLM-Symbolic Planning Pipeline without Experts. [[paper](https://arxiv.org/abs/2409.15915)] [[code](https://github.com/Sino-Huang/Official-LLM-Symbolic-Planning-without-Experts)]
- **`NeurIPS 2025`** **Point-RFT**: Improving Multimodal Reasoning with Visually Grounded Reinforcement Finetuning. [[paper](https://arxiv.org/abs/2505.19702)]
- **`NeurIPS 2025`** Reinforcing Spatial Reasoning in Vision-Language Models with Interwoven Thinking and Visual Drawing. [[paper](https://arxiv.org/abs/2506.09965)] [[code](https://github.com/antresearchnlp/vilasr)]
- **`EMNLP 2025`** Theorem-Validated Reverse Chain-of-Thought Problem Generation for Geometric Reasoning. [[paper](https://arxiv.org/abs/2410.17885)]
- **`NeurIPS 2025`** **VLM-R3**: Region Recognition, Reasoning, and Refinement for Enhanced Multimodal Chain-of-Thought. [[paper](https://arxiv.org/abs/2505.16192)]
- **`NAACL 2025`** **VoCoT**: Unleashing Visually Grounded Multi-Step Reasoning in Large Multi-Modal Models. [[paper](https://aclanthology.org/2025.naacl-long.192/)] [[code](https://github.com/RupertLuo/VoCoT)] 📖
- **`arXiv 2025`** **FLORA**: Formal Language Model Enables Robust Training-free Zero-shot Object Referring Analysis. [[paper](https://arxiv.org/abs/2501.09887)]
- **`arXiv 2025`** Learning Hierarchical Domain Models Through Environment-Grounded Interaction. [[paper](https://arxiv.org/abs/2505.13497)]
- **`CVPR 2024`** **CCoT**: Compositional Chain-of-Thought Prompting for Large Multimodal Models. [[paper](https://arxiv.org/abs/2311.17076)] [[code](https://github.com/chancharikmitra/CCoT)] 📖
- **`AAAI 2024`** **KAM-CoT**: Knowledge Augmented Multimodal Chain-of-Thoughts Reasoning. [[paper](https://arxiv.org/abs/2401.12863)]
- **`ICLR 2024`** **Look, Remember and Reason**: Grounded Reasoning in Videos with Language Models. [[paper](https://arxiv.org/abs/2306.17778)]
- **`TMLR 2024`** **Multimodal-CoT**: Multimodal Chain-of-Thought Reasoning in Language Models. [[paper](https://arxiv.org/abs/2302.00923)] [[code](https://github.com/amazon-science/mm-cot)] 📖
- **`CoRL 2024`** **ECoT**: Robotic Control via Embodied Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2407.08693)]
- **`ICML 2024`** **Video-of-Thought**: Step-by-Step Video Reasoning from Perception to Cognition. [[paper](https://arxiv.org/abs/2501.03230)]
- **`NeurIPS 2024`** **Visual CoT**: Advancing Multi-Modal Language Models with a Comprehensive Dataset and Benchmark for Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2403.16999)]
- **`NeurIPS 2024`** **Visual Sketchpad**: Sketching as a Visual Chain of Thought for Multimodal Language Models. [[paper](https://arxiv.org/abs/2406.09403)]
- **`EMNLP 2024`** **Whiteboard-of-Thought**: Thinking Step-by-Step Across Modalities. [[paper](https://arxiv.org/abs/2406.14562)]
- **`NeSy 2024`** The Role of Foundation Models in Neuro-Symbolic Learning and Reasoning. [[paper](https://arxiv.org/abs/2402.01889)]
- **`arXiv 2024`** **Sora Detector**: A Unified Hallucination Detection for Large Text-to-Video Models. [[paper](https://arxiv.org/abs/2405.04180)]
- **`arXiv 2024`** **TV-TREES**: Multimodal Entailment Trees for Neuro-Symbolic Video Reasoning. [[paper](https://arxiv.org/abs/2402.19467)]
- **`NeurIPS 2023`** **DDCoT**: Duty-Distinct Chain-of-Thought Prompting for Multimodal Reasoning in Language Models. [[paper](https://arxiv.org/abs/2310.16436)]
- **`NeurIPS 2023`** **Symbol-LLM**: Leverage Language Models for Symbolic System in Visual Human Activity Reasoning. [[paper](https://arxiv.org/abs/2311.17365)]
- **`NeurIPS 2023`** What's Left? Concept Grounding with Logic-Enhanced Foundation Models. [[paper](https://arxiv.org/abs/2310.16035)] [[code](https://github.com/joyhsu0504/LEFT)]
- **`arXiv 2023`** Rapid Image Labeling via Neuro-Symbolic Learning. [[paper](https://arxiv.org/abs/2306.10490)] [[code](https://github.com/Neural-Symbolic-Image-Labeling/Rapid)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-2"></a>

### Pattern 2 · Tool-Executed Symbolic Reasoning

*The model translates the problem into an artefact (a formula, program, query or plan specification) and an external engine computes or checks the result.*

<a id="sec-a-2-1"></a>

#### Logic and Constraint Solvers

- **`CAV 2026`** A Neurosymbolic Approach to Natural Language Formalization and Verification. [[paper](https://arxiv.org/abs/2511.09008)]
- **`NeurIPS 2026`** **Agents as Neuro-Symbolic Reasoners**: Path Feasibility Reasoning for Precise Static Bug Detection. [[paper](https://openreview.net/forum?id=Mbv63Mz4IY)]
- **`WWW 2026`** Are LLMs Stable Formal Logic Translators in Logical Reasoning Across Linguistically Diversified Texts?. [[paper](https://arxiv.org/abs/2506.04575)]
- **`AAAI 2026`** **Beyond Translation**: A Decomposed Collaborative Reasoning Framework Harnessing LLMs and Symbolic Solvers. [[paper](https://openreview.net/forum?id=aHjxW3sSdd)]
- **`AAAI 2026`** **Delta1 with LLM**: symbolic and neural integration for credible and explainable reasoning. [[paper](https://arxiv.org/abs/2603.12953)]
- **`KDD 2026`** **DiLA**: Enhancing LLM Tool Learning with Differential Logic Layer. [[paper](https://arxiv.org/abs/2402.11903)]
- **`Neural Networks 2026`** Dspy-based Neural-Symbolic Pipeline to Enhance Spatial Reasoning in LLMs. [[paper](https://arxiv.org/abs/2411.18564)]
- **`Findings of ACL 2026`** **Logic Jailbreak**: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression. [[paper](https://arxiv.org/abs/2505.13527)]
- **`ICML 2026`** **LogicSAGE**: Neuro-Symbolic Reasoning with Socratic-Guided Enhancement. [[paper](https://openreview.net/forum?id=GxSB5ZYfM4)] 📖
- **`COLM 2026`** **Neuro-symbolic PRM**: Enhancing Scientific Reasoning via Structured Traces and Symbolic Verification. [[paper](https://arxiv.org/abs/2608.26329)]
- **`JAIR 2026`** **Scaling Neuro-symbolic Problem Solving**: Solver-Free Learning of Constraints and Objectives. [[paper](https://arxiv.org/abs/2508.20978)]
- **`Neurosymbolic AI Journal 2026`** Sound and Complete Neurosymbolic Reasoning with LLM-Grounded Interpretations. [[paper](https://arxiv.org/abs/2507.09751)]
- **`KR 2026`** **VADAOrchestra**: Neurosymbolic Orchestration of Adaptive Reasoning Workflows. [[paper](https://arxiv.org/abs/2606.22485)]
- **`Findings of EMNLP 2026`** **VERGE**: Formal Refinement and Guidance Engine for Verifiable LLM Reasoning. [[paper](https://arxiv.org/abs/2601.20055)]
- **`arXiv 2026`** **Decodable but Not Faithful**: Coupling Natural-Language Rationales to Programmatic Verifiers. [[paper](https://arxiv.org/abs/2606.21678)]
- **`arXiv 2026`** **PrologMCP**: A Standardized Prolog Tool Interface for LLM Agents. [[paper](https://arxiv.org/abs/2606.14935)]
- **`arXiv 2026`** **Training the Orchestrator**: A Supervised Approach to End-to-End PDDL Planning with LLM Agents. [[paper](https://arxiv.org/abs/2606.21740)]
- **`TACL 2025`** **FoVer**: First-Order Logic Verification for Natural Language Reasoning. [[paper](https://aclanthology.org/2025.tacl-1.61)]
- **`IJCAI 2025`** Instantiation-based Formalization of Logical Reasoning Tasks using Language Models and Logical Solvers. [[paper](https://arxiv.org/abs/2501.16961)]
- **`SEMANTiCS 2025`** **Intermediate Languages Matter**: Formal Languages and LLMs affect Neurosymbolic Reasoning. [[paper](https://arxiv.org/abs/2509.04083)]
- **`RE 2025`** LLM-based Satisfiability Checking of String Requirements by Consistent Data and Checker Generation. [[paper](https://arxiv.org/abs/2506.16639)]
- **`NeurIPS 2025`** **Logic.py**: Bridging the Gap between LLMs and Constraint Solvers. [[paper](https://arxiv.org/abs/2502.15776)]
- **`AIware 2025`** **Loop Invariant Generation**: A Hybrid Framework of Reasoning optimised LLMs and SMT Solvers. [[paper](https://arxiv.org/abs/2508.00419)]
- **`ICLP 2025`** Question Answering with LLMs and Learning from Answer Sets. [[paper](https://arxiv.org/abs/2509.16590)]
- **`NAACL 2025`** **SymBa**: Symbolic Backward Chaining for Structured Natural Language Reasoning. [[paper](https://arxiv.org/abs/2402.12806)] [[code](https://github.com/lbox-kr/symba)]
- **`Science of Computer Programming 2025`** **Trusta**: Reasoning about Assurance Cases with Formal Methods and Large Language Models. [[paper](https://arxiv.org/abs/2309.12941)]
- **`NeSy 2025`** Towards a Neurosymbolic Reasoning System Grounded in Schematic Representations. [[paper](https://arxiv.org/abs/2509.03644)]
- **`arXiv 2025`** A Reality Check of Language Models as Formalizers on Constraint Satisfaction Problems. [[paper](https://arxiv.org/abs/2505.13252)]
- **`arXiv 2025`** **Beyond Prompt Engineering**: Neuro-Symbolic-Causal Architecture for Robust Multi-Objective AI Agents. [[paper](https://arxiv.org/abs/2510.23682)]
- **`arXiv 2025`** **Agent-C**: Enforcing Temporal Constraints for LLM Agents. [[paper](https://arxiv.org/abs/2512.23738)]
- **`arXiv 2025`** Enhancing Large Language Models through Neuro-Symbolic Integration and Ontological Reasoning. [[paper](https://arxiv.org/abs/2504.07640)]
- **`arXiv 2025`** **Logic-of-Thought**: Empowering Large Language Models with Logic Programs for Solving Puzzles in Natural Language. [[paper](https://arxiv.org/abs/2505.16114)] [[code](https://github.com/naiqili/Logic-of-Thought)]
- **`arXiv 2025`** **MCP-Solver**: Integrating Language Models with Constraint Programming Systems. [[paper](https://arxiv.org/abs/2501.00539)]
- **`arXiv 2025`** **VERUS-LM**: a Versatile Framework for Combining LLMs with Symbolic Reasoning. [[paper](https://arxiv.org/abs/2501.14540)] [[code](https://gitlab.com/EAVISE/bca)]
- **`arXiv 2025`** Worst-Case Symbolic Constraints Analysis and Generalisation with Large Language Models. [[paper](https://arxiv.org/abs/2506.08171)]
- **`Frontiers in Neurorobotics 2024`** A framework for neurosymbolic robot action planning using large language models. [[paper](https://arxiv.org/abs/2303.00438)] [[code](https://github.com/alessiocpt/teriyaki)]
- **`NAACL 2024`** **Arithmetic Reasoning with LLM**: Prolog Generation & Permutation. [[paper](https://arxiv.org/abs/2405.17893)]
- **`TMLR 2024`** **LogicGuide**: Certified Deductive Reasoning with Language Models. [[paper](https://arxiv.org/abs/2306.04031)] [[code](https://github.com/gpoesia/certified-reasoning)]
- **`AAAI 2024`** Frugal LMs Trained to Invoke Symbolic Solvers Achieve Parameter-Efficient Arithmetic Reasoning. [[paper](https://arxiv.org/abs/2312.05571)] [[code](https://github.com/joykirat18/SYRELM)]
- **`Findings of ACL 2024`** **LANS**: A Layout-Aware Neural Solver for Plane Geometry Problem. [[paper](https://aclanthology.org/2024.findings-acl.153/)]
- **`NeurIPS 2024`** **LLMDFA**: Analyzing Dataflow in Code with Large Language Models. [[paper](https://arxiv.org/abs/2402.10754)] [[code](https://github.com/chengpeng-wang/llmdfa)]
- **`IJCAI 2024`** **NELLIE**: A Neuro-Symbolic Inference Engine for Grounded, Compositional, and Explainable Reasoning. [[paper](https://arxiv.org/abs/2209.07662)]
- **`ICML 2024`** **StackSight**: Unveiling WebAssembly through Large Language Models and Neurosymbolic Chain-of-Thought Decompilation. [[paper](https://openreview.net/forum?id=gn5AsHIIwb)]
- **`EMNLP 2024`** **LLM-TRes**: Verifiable, Debuggable, and Repairable Commonsense Logical Reasoning via LLM-based Theory Resolution. [[paper](https://aclanthology.org/2024.emnlp-main.379)]
- **`arXiv 2024`** A Neurosymbolic Fast and Slow Architecture for Graph Coloring. [[paper](https://arxiv.org/abs/2412.01752)]
- **`arXiv 2024`** Autoformalization of Game Descriptions using Large Language Models. [[paper](https://arxiv.org/abs/2409.12300)]
- **`arXiv 2024`** Automated Theorem Provers Help Improve Large Language Model Reasoning. [[paper](https://arxiv.org/abs/2408.03492)]
- **`arXiv 2024`** Can LLMs plan paths with extra hints from solvers?. [[paper](https://arxiv.org/abs/2410.05045)]
- **`arXiv 2024`** **HYBRIDMIND**: Meta Selection of Natural Language and Symbolic Language for Enhanced LLM Reasoning. [[paper](https://arxiv.org/abs/2409.19381)]
- **`arXiv 2024`** **LLM-ARC**: Enhancing LLMs with an Automated Reasoning Critic. [[paper](https://arxiv.org/abs/2406.17663)]
- **`arXiv 2024`** **LOGIC-LM++**: Multi-Step Refinement for Symbolic Formulations. [[paper](https://arxiv.org/abs/2407.02514)]
- **`arXiv 2024`** **NeuroSynt**: A Neuro-symbolic Portfolio Solver for Reactive Synthesis. [[paper](https://arxiv.org/abs/2401.12131)]
- **`arXiv 2024`** **Proof of Thought **: Neurosymbolic Program Synthesis allows Robust and Interpretable Reasoning. [[paper](https://arxiv.org/abs/2409.17270)]
- **`arXiv 2024`** **ProSLM**: A Prolog Synergized Language Model for explainable Domain Specific Knowledge Based Question Answering. [[paper](https://arxiv.org/abs/2409.11589)]
- **`arXiv 2024`** Reliable Reasoning Beyond Natural Language. [[paper](https://arxiv.org/abs/2407.11373)] [[code](https://github.com/NasimBorazjani/Reasoning-Beyond-NL)]
- **`Findings of ACL 2023`** Coupling Large Language Models with Logic Programming for Robust and General Reasoning from Text. [[paper](https://arxiv.org/abs/2307.07696)] [[code](https://github.com/azreasoners/LLM-ASP)]
- **`Findings of EMNLP 2023`** Disentangling Extraction and Reasoning in Multi-hop Spatial Reasoning. [[paper](https://aclanthology.org/2023.findings-emnlp.221/)]
- **`EMNLP 2023`** Language Models with Rationality. [[paper](https://arxiv.org/abs/2305.14250)]
- **`EMNLP 2023`** **LINC**: A Neurosymbolic Approach for Logical Reasoning by Combining Language Models with First-Order Logic Provers. [[paper](https://arxiv.org/abs/2310.15164)] [[code](https://github.com/benlipkin/linc)] 📖
- **`Findings of EMNLP 2023`** **Logic-LM**: Empowering Large Language Models with Symbolic Solvers for Faithful Logical Reasoning. [[paper](https://arxiv.org/abs/2305.12295)] [[code](https://github.com/teacherpeterpan/Logic-LLM)] 📖
- **`NeurIPS 2023`** Monitor-Guided Decoding of Code LMs with Static Analysis of Repository Context. [[paper](https://doi.org/10.52202/075280-1401)] [[code](https://github.com/microsoft/monitors4codegen)]
- **`ICLR 2023`** Neuro-Symbolic Procedural Planning with Commonsense Prompting. [[paper](https://arxiv.org/abs/2206.02928)] [[code](https://github.com/YujieLu10/CLAP)]
- **`NeurIPS 2023`** **Parsel🦆**: Algorithmic Reasoning with Language Models by Composing Decompositions. [[paper](https://arxiv.org/abs/2212.10561)] [[code](https://github.com/ezelikman/parsel)]
- **`NeurIPS 2023`** **SatLM**: Satisfiability-Aided Language Models Using Declarative Prompting. [[paper](https://arxiv.org/abs/2305.09656)] [[code](https://github.com/xiye17/SAT-LM)] 📖
- **`NeurIPS 2023`** **SatLM**: Satisfiability-Aided Language Models Using Declarative Prompting. [[paper](https://doi.org/10.52202/075280-1974)] [[code](https://github.com/xiye17/SAT-LM)] 📖
- **`arXiv 2023`** Experimental results from applying GPT-4 to an unpublished formal language. [[paper](https://arxiv.org/abs/2305.12196)]
- **`arXiv 2023`** Solving Math Word Problems by Combining Language Models With Symbolic Solvers. [[paper](https://arxiv.org/abs/2304.09102)] [[code](https://github.com/joyheyueya/declarative-math-word-problem)]
- **`ICLP 2022`** A Neuro-Symbolic ASP Pipeline for Visual Question Answering. [[paper](https://arxiv.org/abs/2205.07548)] [[code](https://github.com/macehil/nesy-asp-vqa-pipeline)]
- **`arXiv 2022`** **MRKL Systems**: A modular, neuro-symbolic architecture that combines large language models, external knowledge sources and discrete reasoning. [[paper](https://arxiv.org/abs/2205.00445)]
- **`NeurIPS 2021`** Improving Coherence and Consistency in Neural Sequence Models with Dual-System, Neuro-Symbolic Reasoning. [[paper](https://arxiv.org/abs/2107.02794)]
- **`ACL 2021`** Neural-Symbolic Solver for Math Word Problems with Auxiliary Tasks. [[paper](https://arxiv.org/abs/2107.01431)]
- **`Findings of EMNLP 2021`** **Recall and Learn**: A Memory-augmented Solver for Math Word Problems. [[paper](https://arxiv.org/abs/2109.13112)]
- **`SAT 2019`** Guiding High-Performance SAT Solvers with Unsat-Core Predictions. [[paper](https://arxiv.org/abs/1903.04671)]
- **`Network and Distributed System Security Symposium 2019`** **Neuro-Symbolic Execution**: The Feasibility of an Inductive Approach to Symbolic Execution. [[paper](https://arxiv.org/abs/1807.00575)]
- **`COLING 2018`** Neural Math Word Problem Solver with Reinforcement Learning. [[paper](https://aclanthology.org/C18-1018/)]
- **`EMNLP 2017`** Deep Neural Solver for Math Word Problems. [[paper](https://aclanthology.org/D17-1088/)]
- **`CAV 2017`** **Reluplex**: An Efficient SMT Solver for Verifying Deep Neural Networks. [[paper](https://arxiv.org/abs/1702.01135)]
- **`NAACL 2016`** A Tag-based English Math Word Problem Solver with Understanding, Reasoning and Explanation. [[paper](https://aclanthology.org/N16-3014/)]
- **`EMNLP 2015`** **Solving Geometry Problems**: Combining Text and Diagram Interpretation. [[paper](https://aclanthology.org/D15-1171/)]
- **`arXiv 2008`** ON THE DECISION PROBLEM AND THE MECHANIZATION OF THEOREM-PROVING IN ELEMENTARY GEOMETRY. [[paper](https://doi.org/10.1142/9789812791085_0008)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-2-2"></a>

#### Program Execution and Tool Orchestration

- **`CVPR 2026`** **CodeDance**: A Dynamic Tool-integrated MLLM for Executable Visual Reasoning. [[paper](https://arxiv.org/abs/2512.17312)]
- **`CVPR 2026`** Geometrically-Constrained Agent for Spatial Reasoning. [[paper](https://arxiv.org/abs/2511.22659)] [[code](https://github.com/gca-spatial-reasoning/gca)] [[project](https://gca-spatial-reasoning.github.io)]
- **`NeurIPS 2026`** **Perceive, Interact, Reason**: Building Tool-Augmented Visual Agents for Spatial Reasoning. [[paper](https://arxiv.org/abs/2606.12830)]
- **`ICLR 2026`** **pySpatial**: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning. [[paper](https://arxiv.org/abs/2603.00905)]
- **`Findings of EACL 2026`** **SymCode**: A Neurosymbolic Approach to Mathematical Reasoning via Verifiable Code Generation. [[paper](https://arxiv.org/abs/2510.25975)]
- **`ICLR 2026`** **T1**: Tool-integrated Verification for Test-time Compute Scaling in Small Language Models. [[paper](https://arxiv.org/abs/2504.04718)]
- **`ICLR 2026`** **Thyme**: Think Beyond Images. [[paper](https://arxiv.org/abs/2508.11630)] [[code](https://github.com/yfzhang114/Thyme)] [[project](https://thyme-vl.github.io/)]
- **`CVPR 2026`** **VIRO**: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension. [[paper](https://arxiv.org/abs/2601.12781)]
- **`ICRA 2025`** **Chameleon**: Fast-Slow Neuro-Symbolic Lane Topology Extraction. [[paper](https://arxiv.org/abs/2503.07485)] [[code](https://github.com/XR-Lee/neural-symbolic)]
- **`ICML 2025`** **CodeSteer**: Symbolic-Augmented Language Models via Code/Text Guidance. [[paper](https://arxiv.org/abs/2502.04350)] [[code](https://github.com/yongchao98/CodeSteer-v1.0)]
- **`NAACL 2025`** **CodeTree**: Agent-guided Tree Search for Code Generation with Large Language Models. [[paper](https://arxiv.org/abs/2411.04329)]
- **`Findings of ACL 2025`** **Data Interpreter**: An LLM Agent For Data Science. [[paper](https://arxiv.org/abs/2402.18679)]
- **`IJCNN 2025`** **From Metaphor to Mechanism**: How LLMs Decode Traditional Chinese Medicine Symbolic Language for Modern Clinical Relevance. [[paper](https://arxiv.org/abs/2503.02760)]
- **`NeurIPS 2025`** **InstructFlow**: Adaptive Symbolic Constraint-Guided Code Generation for Long-Horizon Planning. [[paper](https://doi.org/10.52202/085713-0092)]
- **`ICLR 2025`** **Multi-modal Agent Tuning**: Building a VLM-Driven Agent for Efficient Tool Usage. [[paper](https://arxiv.org/abs/2412.15606)]
- **`ICLR 2025`** **OpenHands**: An Open Platform for AI Software Developers as Generalist Agents. [[paper](https://arxiv.org/abs/2407.16741)] [[code](https://github.com/OpenHands/OpenHands)] 📖
- **`AAAI 2025`** Reasoning over Uncertain Text by Generative Large Language Models. [[paper](https://doi.org/10.1609/aaai.v39i23.34674)] [[code](https://github.com/HLR/BLInD)]
- **`ACL 2025`** **RelationalCoder**: Rethinking Complex Tables via Programmatic Relational Transformation. [[paper](https://aclanthology.org/2025.acl-long.89/)] [[code](https://github.com/haoyudong/RelationalCoder)]
- **`IJCAI 2025`** **SRA-MCTS**: Self-driven Reasoning Augmentation with Monte Carlo Tree Search for Code Generation. [[paper](https://arxiv.org/abs/2411.11053)] [[code](https://github.com/DIRECT-BIT/SRA-MCTS)]
- **`ICLR 2025`** Steering Large Language Models between Code Execution and Textual Reasoning. [[paper](https://arxiv.org/abs/2410.03524)]
- **`NeurIPS 2025`** **SymRTLO**: Enhancing RTL Code Optimization with LLMs and Neuron-Inspired Symbolic Reasoning. [[paper](https://arxiv.org/abs/2504.10369)] [[code](https://github.com/NellyW8/SymRTLO)]
- **`ACL 2025`** **ToolCoder**: A Systematic Code-Empowered Tool Learning Framework for Large Language Models. [[paper](https://arxiv.org/abs/2502.11404)]
- **`Findings of ACL 2025`** Towards Better Understanding of Program-of-Thought Reasoning in Cross-Lingual and Multilingual Environments. [[paper](https://arxiv.org/abs/2502.17956)]
- **`Proceedings of the ACM on Software Engineering 2025`** **Tratto**: A Neuro-Symbolic Approach to Deriving Axiomatic Test Oracles. [[paper](https://arxiv.org/abs/2504.04251)]
- **`CVPR 2025`** **VADAR**: Visual Agentic AI for Spatial Reasoning with a Dynamic API. [[paper](https://arxiv.org/abs/2502.06787)] [[code](https://github.com/damianomarsili/VADAR)] [[project](https://glab-caltech.github.io/vadar/)]
- **`Anthropic 2025`** Claude 3.7 Sonnet and Claude Code. [[paper](https://www.anthropic.com/news/claude-3-7-sonnet)] 📖
- **`OpenAI 2025`** Introducing Codex. [[paper](https://openai.com/index/introducing-codex/)] 📖
- **`arXiv 2025`** **OctoTools**: An Agentic Framework with Extensible Tools for Complex Reasoning. [[paper](https://arxiv.org/abs/2502.11271)] [[code](https://github.com/octotools/octotools)] [[project](https://octotools.github.io/)]
- **`arXiv 2025`** **PyVision**: Agentic Vision with Dynamic Tooling. [[paper](https://arxiv.org/abs/2507.07998)] [[code](https://github.com/agents-x-project/PyVision)] [[project](https://agent-x.space/pyvision/)]
- **`arXiv 2025`** **TIGeR**: Tool-Integrated Geometric Reasoning in Vision-Language Models for Robotics. [[paper](https://arxiv.org/abs/2510.07181)]
- **`ICLR 2024`** A Real-World WebAgent with Planning, Long Context Understanding, and Program Synthesis. [[paper](https://arxiv.org/abs/2307.12856)]
- **`ICML 2024`** **Chain of Code**: Reasoning with a Language Model-Augmented Code Emulator. [[paper](https://arxiv.org/abs/2312.04474)] 📖
- **`ECAI 2024`** **CoTran**: An LLM-Based Code Translator Using Reinforcement Learning with Feedback from Compiler and Symbolic Execution. [[paper](https://arxiv.org/abs/2306.06755)]
- **`ICLR 2024`** **CRITIC**: Large Language Models Can Self-Correct with Tool-Interactive Critiquing. [[paper](https://arxiv.org/abs/2305.11738)] [[code](https://github.com/microsoft/ProphetNet)]
- **`ACM MM 2024`** **De-fine**: Decomposing and Refining Visual Programs with Auto-Feedback. [[paper](https://arxiv.org/abs/2311.12890)]
- **`EMNLP 2024`** Empowering Multi-step Reasoning across Languages via Program-Aided Language Models. [[paper](https://aclanthology.org/2024.emnlp-main.678)]
- **`ICML 2024`** **CodeAct**: Executable Code Actions Elicit Better LLM Agents. [[paper](https://arxiv.org/abs/2402.01030)] [[code](https://github.com/xingyaoww/code-act)]
- **`CVPR 2024`** **MoReVQA**: Exploring Modular Reasoning Models for Video Question Answering. [[paper](https://arxiv.org/abs/2404.06511)]
- **`Findings of ACL 2024`** **OpenCodeInterpreter**: Integrating Code Generation with Execution and Refinement. [[paper](https://arxiv.org/abs/2402.14658)] [[code](https://github.com/opencodeinterpreter/opencodeinterpreter)]
- **`ECCV 2024`** **RVP**: Recursive Visual Programming. [[paper](https://arxiv.org/abs/2312.02249)]
- **`ICLR 2024`** **CSV**: Solving Challenging Math Word Problems Using GPT-4 Code Interpreter with Code-based Self-Verification. [[paper](https://arxiv.org/abs/2308.07921)]
- **`NeurIPS 2024`** **SWE-agent**: Agent-Computer Interfaces Enable Automated Software Engineering. [[paper](https://arxiv.org/abs/2405.15793)] [[code](https://github.com/SWE-agent/SWE-agent)] [[project](https://swe-agent.com)] 📖
- **`CoLLAs 2024`** **SymbolicAI**: A framework for logic-based approaches combining generative models and solvers. [[paper](https://arxiv.org/abs/2402.00854)] [[code](https://github.com/extensityai/benchmark)]
- **`Intelligent Computing 2024`** **TaskMatrix.AI**: Completing Tasks by Connecting Foundation Models with Millions of APIs. [[paper](https://arxiv.org/abs/2303.16434)]
- **`ICLR 2024`** **Self-Debugging**: Teaching Large Language Models to Self-Debug. [[paper](https://arxiv.org/abs/2304.05128)] [[code](https://github.com/amazon-science/self_debug)]
- **`EMNLP 2024`** **ToolPlanner**: A Tool Augmented LLM for Multi Granularity Instructions with Path Planning and Feedback. [[paper](https://arxiv.org/abs/2409.14826)] [[code](https://github.com/XiaoMi/toolplanner)]
- **`ICLR 2024`** **ToRA**: A Tool-Integrated Reasoning Agent for Mathematical Problem Solving. [[paper](https://arxiv.org/abs/2309.17452)] [[code](https://github.com/microsoft/tora)]
- **`CVPR 2024`** Visual Programming for Zero-Shot Open-Vocabulary 3D Visual Grounding. [[paper](https://arxiv.org/abs/2311.15383)] [[code](https://github.com/CurryYuan/ZSVG3D)]
- **`NeSy 2024`** Learning to Solve Abstract Reasoning Problems with Neurosymbolic Program Synthesis and Task Generation. [[paper](https://arxiv.org/abs/2410.04480)]
- **`arXiv 2024`** Python Symbolic Execution with LLM-powered Code Generation. [[paper](https://arxiv.org/abs/2409.09271)]
- **`arXiv 2024`** **Sketch-Plan-Generalize**: Learning and Planning with Neuro-Symbolic Programmatic Representations for Inductive Spatial Concepts. [[paper](https://arxiv.org/abs/2404.07774)]
- **`arXiv 2024`** **TRIP-PAL**: Travel Planning with Guarantees by Combining Large Language Models and Automated Planners. [[paper](https://arxiv.org/abs/2406.10196)]
- **`NeurIPS 2023`** **Chameleon**: Plug-and-Play Compositional Reasoning with Large Language Models. [[paper](https://arxiv.org/abs/2304.09842)] [[code](https://github.com/lupantech/chameleon-llm)]
- **`Findings of EMNLP 2023`** **ChatCoT**: Tool-Augmented Chain-of-Thought Reasoning on Chat-based Large Language Models. [[paper](https://arxiv.org/abs/2305.14323)] [[code](https://github.com/RUCAIBOX/ChatCoT)]
- **`NeurIPS 2023`** **HuggingGPT**: Solving AI Tasks with ChatGPT and its Friends in Hugging Face. [[paper](https://arxiv.org/abs/2303.17580)] 📖
- **`ICML 2023`** **LEVER**: Learning to Verify Language-to-Code Generation with Execution. [[paper](https://arxiv.org/abs/2302.08468)] [[code](https://github.com/niansong1996/lever)]
- **`ACL 2023`** **CodeVQA**: Modular Visual Question Answering via Code Generation. [[paper](https://arxiv.org/abs/2306.05392)] [[code](https://github.com/sanjayss34/codevqa)]
- **`ICML 2023`** **PAL**: Program-aided Language Models. [[paper](https://arxiv.org/abs/2211.10435)] [[code](https://github.com/reasoning-machines/pal)] 📖
- **`EMNLP 2023`** **Plan, Verify and Switch**: Integrated Reasoning with Diverse X-of-Thoughts. [[paper](https://arxiv.org/abs/2310.14628)]
- **`TMLR 2023`** **Program of Thoughts Prompting**: Disentangling Computation from Reasoning for Numerical Reasoning Tasks. [[paper](https://arxiv.org/abs/2211.12588)] [[code](https://github.com/TIGER-AI-Lab/Program-of-Thoughts)] 📖
- **`Findings of ACL 2023`** Reasoning in Large Language Models Through Symbolic Math Word Problems. [[paper](https://aclanthology.org/2023.findings-acl.364/)] [[code](https://github.com/vedantgaur/Symbolic-MWP-Reasoning)]
- **`EMNLP 2023`** Symbolic Planning and Code Generation for Grounded Dialogue. [[paper](https://aclanthology.org/2023.emnlp-main.460/)]
- **`NeurIPS 2023`** **ToolkenGPT**: Augmenting Frozen Language Models with Massive Tools via Tool Embeddings. [[paper](https://arxiv.org/abs/2305.11554)] [[code](https://github.com/Ber666/ToolkenGPT)]
- **`ICCV 2023`** **ViperGPT**: Visual Inference via Python Execution for Reasoning. [[paper](https://arxiv.org/abs/2303.08128)] [[code](https://github.com/cvlab-columbia/viper)] 📖
- **`arXiv 2023`** **ART**: Automatic multi-step reasoning and tool-use for large language models. [[paper](https://arxiv.org/abs/2303.09014)]
- **`arXiv:2305.15334 2023`** **Gorilla**: Large Language Model Connected with Massive APIs. [[paper](https://arxiv.org/abs/2305.15334)]
- **`arXiv 2023`** **Graph-ToolFormer**: To Empower LLMs with Graph Reasoning Ability via Prompt Augmented by ChatGPT. [[paper](https://arxiv.org/abs/2304.11116)]
- **`arXiv 2023`** **MM-REACT**: Prompting ChatGPT for Multimodal Reasoning and Action. [[paper](https://arxiv.org/abs/2303.11381)] [[code](https://github.com/microsoft/MM-REACT)]
- **`arXiv 2023`** Program-Aided Reasoners (better) Know What They Know. [[paper](https://arxiv.org/abs/2311.09553)]
- **`arXiv 2023`** **TaskWeaver**: A Code-First Agent Framework. [[paper](https://arxiv.org/abs/2311.17541)] [[code](https://github.com/microsoft/taskweaver)]
- **`MATHNLP Workshop 2022`** Towards Autoformalization of Mathematics and Code Correctness: Experiments with Elementary Proofs. [[paper](https://arxiv.org/abs/2301.02195)]
- **`arXiv 2022`** **Visual Programming**: Compositional visual reasoning without training. [[paper](https://arxiv.org/abs/2211.11559)] [[code](https://github.com/allenai/visprog)] 📖
- **`AAAI 2020`** **Just Add Functions**: A Neural-Symbolic Language Model. [[paper](https://arxiv.org/abs/1912.05421)]
- **`ICLR 2017`** Neuro-Symbolic Program Synthesis. [[paper](https://arxiv.org/abs/1611.01855)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-2-3"></a>

#### Proof Assistants and Formal Verification

- **`FSE (PACMSE) 2026`** Agentic Verification of Software Systems. [[paper](https://arxiv.org/abs/2511.17330)]
- **`ICLR 2026`** Automated Formalization via Conceptual Retrieval-Augmented LLMs. [[paper](https://arxiv.org/abs/2508.06931)]
- **`IJCNN 2026`** Automatic Generation of Safety-compliant Linear Temporal Logic via Large Language Model: A Self-supervised Framework. [[paper](https://arxiv.org/abs/2503.15840)]
- **`TSE 2026`** **C2SaferRust**: Transforming C Projects Into Safer Rust With NeuroSymbolic Techniques. [[paper](https://arxiv.org/abs/2501.14257)]
- **`ASE 2026`** Certified Program Synthesis with a Multi-modal Verifier. [[paper](https://arxiv.org/abs/2604.16584)]
- **`ICSE 2026`** **Cobblestone**: A Divide-and-Conquer Approach for Automating Formal Verification. [[paper](https://arxiv.org/abs/2410.19940)]
- **`NeurIPS 2026`** Curriculum proof repair with learned counterexamples. [[paper](https://arxiv.org/abs/2611.13627)]
- **`ICML 2026`** **Decompose, Structure, and Repair**: A Neuro-Symbolic Framework for Autoformalization via Operator Trees. [[paper](https://arxiv.org/abs/2604.19000)] [[code](https://github.com/XiaoyangLiu-sjtu/DSR)] 📖
- **`ICML 2026`** **ExVerus**: Verus Proof Repair via Counterexample Reasoning. [[paper](https://arxiv.org/abs/2603.25810)]
- **`ICML 2026`** **FormalJudge**: A Neuro-Symbolic Paradigm for Agentic Oversight. [[paper](https://arxiv.org/abs/2602.11136)] 📖
- **`COLM 2026`** **Goedel-Code-Prover**: Hierarchical Proof Search for Open State-of-the-Art Code Verification. [[paper](https://arxiv.org/abs/2603.19329)]
- **`NeurIPS 2026`** **Lean4Agent**: Formal Modeling and Verification for Agent Workflow and Trajectory. [[paper](https://arxiv.org/abs/2606.06523)] [[code](https://github.com/RickySkywalker/Lean4Agent)]
- **`NeurIPS 2026`** **P3**: Joint Program-and-Proof Planning for Verified Code Generation. [[paper](https://arxiv.org/abs/2608.09277)]
- **`ASE 2026`** **ProbGuard**: Proactive Runtime Monitoring for LLM Agent Safety via Probabilistic Prediction. [[paper](https://arxiv.org/abs/2508.00500)]
- **`ICLR 2026`** **ProofBridge**: Auto-Formalization of Natural Language Proofs in Lean via Joint Embeddings. [[paper](https://arxiv.org/abs/2510.15681)]
- **`ICML 2026`** **Propose, Solve, Verify**: Self-Play Through Formal Verification. [[paper](https://arxiv.org/abs/2512.18160)]
- **`COLM 2026`** **Quokka**: Accelerating Program Verification with LLMs via Invariant Synthesis. [[paper](https://arxiv.org/abs/2509.21629)] [[code](https://github.com/Anjiang-Wei/Quokka)]
- **`Findings of EMNLP 2026`** Reliable Proof Generation with LLMs via Analogical Retrieval and Symbolic Verification: A Case Study in Euclidean Geometry. [[paper](https://arxiv.org/abs/2505.14479)]
- **`TACAS 2026`** **VeriStruct**: AI-assisted Automated Verification of Data-Structure Modules in Verus. [[paper](https://arxiv.org/abs/2510.25015)]
- **`arXiv 2026`** **Agent Behavioral Contracts**: Formal Specification and Runtime Enforcement for Reliable Autonomous AI Agents. [[paper](https://arxiv.org/abs/2602.22302)]
- **`arXiv 2026`** Automating Formal Verification with Reinforcement Learning and Recursive Inference. [[paper](https://arxiv.org/abs/2605.30914)]
- **`arXiv 2026`** **AxDafny**: Agentic Verified Code Generation in Dafny. [[paper](https://arxiv.org/abs/2606.32007)]
- **`arXiv 2026`** **Beyond Red-Teaming**: Formal Guarantees of LLM Guardrail Classifiers. [[paper](https://arxiv.org/abs/2605.10901)]
- **`arXiv 2026`** C-to-Rust Translation Validation at the LLVM IR Level via AI-Assisted Refinement Proof. [[paper](https://arxiv.org/abs/2611.18036)]
- **`arXiv 2026`** **DafnyPro**: LLM-Assisted Automated Verification for Dafny Programs. [[paper](https://arxiv.org/abs/2601.05385)]
- **`arXiv 2026`** **Forethought**: Verifiable Reasoning from Neurosymbolic Primitive Programming. [[paper](https://arxiv.org/abs/2607.04096)]
- **`arXiv 2026`** **Formal Disco**: Scalable Open-Ended Generation of Formally Verified Programs. [[paper](https://arxiv.org/abs/2607.04631)] [[code](https://github.com/metareflection/formal-disco)]
- **`arXiv 2026`** Harnessing Code Agents for Automatic Software Verification. [[paper](https://arxiv.org/abs/2607.06341)]
- **`arXiv 2026`** **LAMP**: Lean-based Agentic framework with MCP and Proof Repair. [[paper](https://arxiv.org/abs/2606.28841)]
- **`arXiv 2026`** Language Models as Higher-Order Planning Formalizers. [[paper](https://arxiv.org/abs/2603.23844)]
- **`arXiv 2026`** **No Certificate for Alignment**: Two Independent Impossibilities and the Pareto Frontier of Achievable Safety Guarantees. [[paper](https://arxiv.org/abs/2603.08761)]
- **`arXiv 2026`** Putnam 2025 Problems in Rocq using Opus 4.6 and Rocq-MCP. [[paper](https://arxiv.org/abs/2603.20405)] [[code](https://github.com/LLM4Rocq/rocq-mcp)]
- **`arXiv 2026`** **Resolution of Erdős Problem #728**: a writeup of Aristotle's Lean proof. [[paper](https://arxiv.org/abs/2601.07421)]
- **`arXiv 2026`** **WybeCoder**: Verified Imperative Code Generation. [[paper](https://arxiv.org/abs/2603.29088)] [[code](https://github.com/facebookresearch/wybecoder)]
- **`FSE (PACMSE) 2025`** **AlphaTrans**: A Neuro-Symbolic Compositional Approach for Repository-Level Code Translation and Validation. [[paper](https://arxiv.org/abs/2410.24117)]
- **`ICML 2025`** **AlphaVerus**: Bootstrapping Formally Verified Code Generation through Self-Improving Translation and Treefinement. [[paper](https://arxiv.org/abs/2412.06176)] [[code](https://github.com/cmu-l3/alphaverus)]
- **`PACMPL 2025`** **Automated Program Refinement**: Guide and Verify Code Large Language Model with Refinement Calculus. [[paper](https://doi.org/10.1145/3704905)]
- **`ICLR 2025`** **SAFE**: Automated Proof Generation for Rust Code via Self-Evolution. [[paper](https://arxiv.org/abs/2410.15756)]
- **`PACMPL 2025`** **AutoVerus**: Automated Proof Generation for Rust Code. [[paper](https://arxiv.org/abs/2409.13082)]
- **`FMCAD 2025`** Can Large Language Models Autoformalize Kinematics?. [[paper](https://arxiv.org/abs/2509.21840)]
- **`ACL 2025`** Can LLMs Reason About Program Semantics? A Comprehensive Evaluation of LLMs on Formal Specification Inference. [[paper](https://arxiv.org/abs/2503.04779)]
- **`FSE (PACMSE) 2025`** **Clause2Inv**: A Generate-Combine-Check Framework for Loop Invariant Inference. [[paper](https://doi.org/10.1145/3728920)]
- **`ACL 2025`** Faithful and Robust LLM-Driven Theorem Proving for NLI Explanations. [[paper](https://arxiv.org/abs/2505.24264)]
- **`ICML 2025`** Flexible and Efficient Grammar-Constrained Decoding. [[paper](https://arxiv.org/abs/2502.05111)]
- **`NAACL 2025`** Integrating Symbolic Execution into the Fine-Tuning of Code-Generating LLMs. [[paper](https://aclanthology.org/2025.naacl-srw.27/)]
- **`PACMPL 2025`** **Laurel**: Unblocking Automated Verification with Large Language Models. [[paper](https://arxiv.org/abs/2405.16792)]
- **`NeuS 2025`** **Lean Copilot**: Large Language Models as Copilots for Theorem Proving in Lean. [[paper](https://arxiv.org/abs/2404.12534)] [[code](https://github.com/lean-dojo/LeanCopilot)]
- **`ICLR 2025`** **IRIS**: LLM-Assisted Static Analysis for Detecting Security Vulnerabilities. [[paper](https://arxiv.org/abs/2405.17238)] [[code](https://github.com/iris-sast/iris)]
- **`EMNLP 2025`** **MASA**: LLM-Driven Multi-Agent Systems for Autoformalization. [[paper](https://arxiv.org/abs/2510.08988)] [[code](https://github.com/lanzhang128/multi_agent_autoformalization)]
- **`TMLR 2025`** On Almost Surely Safe Alignment of Large Language Models at Inference-Time. [[paper](https://arxiv.org/abs/2502.01208)]
- **`ACL 2025`** **PEIRCE**: Unifying Material and Formal Reasoning via LLM-Driven Neuro-Symbolic Refinement. [[paper](https://arxiv.org/abs/2504.04110)]
- **`NDSS 2025`** **PropertyGPT**: LLM-driven Formal Verification of Smart Contracts through Retrieval-Augmented Property Generation. [[paper](https://arxiv.org/abs/2405.02580)]
- **`ICSE 2025`** **QEDCartographer**: Automating Formal Verification Using Reward-Free Reinforcement Learning. [[paper](https://arxiv.org/abs/2408.09237)]
- **`ICSE 2025`** **Rango**: Adaptive Retrieval-Augmented Proving for Automated Software Verification. [[paper](https://arxiv.org/abs/2412.14063)]
- **`TMLR 2025`** Re:Form -- Reducing Human Annotations in Scalable Formal Software Verification with RL in LLMs: A Preliminary Study on Dafny. [[paper](https://arxiv.org/abs/2507.16331)]
- **`NeurIPS 2025`** **RvLLM**: LLM Runtime Verification with Domain Knowledge. [[paper](https://doi.org/10.52202/085713-2693)]
- **`ACL 2025`** **Safe**: Enhancing Mathematical Reasoning in Large Language Models via Retrospective Step-aware Formal Verification. [[paper](https://arxiv.org/abs/2506.04592)] [[code](https://github.com/liuchengwucn/safe)]
- **`ICSE 2025`** **SpecGen**: Automated Generation of Formal Program Specifications via Large Language Models. [[paper](https://arxiv.org/abs/2401.08807)]
- **`ICSE 2025`** Towards Neural Synthesis for SMT-Assisted Proof-Oriented Programming. [[paper](https://arxiv.org/abs/2405.01787)]
- **`ICLR 2025`** **Trust or Escalate**: LLM Judges with Provable Guarantees for Human Agreement. [[paper](https://openreview.net/forum?id=UHPnqSTBPO)]
- **`FormaliSE 2025`** **VeCoGen**: Automating Generation of Formally Verified C Code With Large Language Models. [[paper](https://arxiv.org/abs/2411.19275)] [[code](https://github.com/ASSERT-KTH/Vecogen)]
- **`ASE 2025`** **VERT**: Verified Equivalent Rust Transpilation with Large Language Models as Few-Shot Learners. [[paper](https://arxiv.org/abs/2404.18852)]
- **`MATHNLP Workshop 2025`** Logically Constrained Decoding. [[paper](https://aclanthology.org/2025.mathnlp-main.11/)]
- **`arXiv 2025`** **AssertionForge**: Enhancing Formal Verification Assertion Generation with Structured Representation of Specifications and RTL. [[paper](https://arxiv.org/abs/2503.19174)]
- **`arXiv 2025`** **ATLAS**: Automated Toolkit for Large-Scale Verified Code Synthesis. [[paper](https://arxiv.org/abs/2512.10173)]
- **`arXiv 2025`** Can LLMs Enable Verification in Mainstream Programming?. [[paper](https://arxiv.org/abs/2503.14183)]
- **`arXiv 2025`** **FLAG**: Formal and LLM-assisted SVA Generation for Formal Specifications of On-Chip Communication Protocols. [[paper](https://arxiv.org/abs/2504.17226)]
- **`arXiv 2025`** Generating Millions Of Lean Theorems With Proofs By Exploring State Transition Graphs. [[paper](https://arxiv.org/abs/2503.04772)]
- **`arXiv 2025`** Large Language Model Powered Symbolic Execution. [[paper](https://arxiv.org/abs/2505.13452)]
- **`arXiv 2025`** **ProofWright**: Towards Agentic Formal Verification of CUDA. [[paper](https://arxiv.org/abs/2511.12294)]
- **`arXiv 2025`** **PyVeritas**: On Verifying Python via LLM-Based Transpilation and Bounded Model Checking for C. [[paper](https://arxiv.org/abs/2508.08171)]
- **`arXiv 2025`** **RAG-Verus**: Repository-Level Program Verification with LLMs using Retrieval Augmented Generation. [[paper](https://arxiv.org/abs/2502.05344)]
- **`arXiv 2025`** Scaling Natural-Language Graph-Based Test Time Compute for Automated Theorem Proving. [[paper](https://arxiv.org/abs/2503.11657)]
- **`arXiv 2025`** Step-Wise Formal Verification for LLM-Based Mathematical Problem Solving. [[paper](https://arxiv.org/abs/2505.20869)]
- **`arXiv 2025`** **VeriGuard**: Enhancing LLM Agent Safety via Verified Code Generation. [[paper](https://arxiv.org/abs/2510.05156)]
- **`ACL 2024`** **AutoDSL**: Automated domain-specific language design for structural representation of procedures with constraints. [[paper](https://aclanthology.org/2024.acl-long.659/)]
- **`FSE (PACMSE) 2024`** **nl2postcond**: Can Large Language Models Transform Natural Language Intent into Formal Method Postconditions?. [[paper](https://arxiv.org/abs/2310.01831)]
- **`ASE 2024`** CoqPilot, a plugin for LLM-based generation of proofs. [[paper](https://arxiv.org/abs/2410.19605)] [[code](https://github.com/JetBrains-Research/coqpilot)]
- **`ICLR 2024`** **Don't Trust**: Verify - Grounding LLM Quantitative Reasoning with Autoformalization. [[paper](https://arxiv.org/abs/2403.18120)] [[code](https://github.com/jinpz/dtv)]
- **`CAV 2024`** **AutoSpec**: Enchanting Program Specification Synthesis by Large Language Models using Static Analysis and Program Verification. [[paper](https://arxiv.org/abs/2404.00762)]
- **`FMCAD 2024`** Evaluating LLM-driven User-Intent Formalization for Verification-Aware Languages. [[paper](https://arxiv.org/abs/2406.09757)]
- **`NeurIPS 2024`** **FVEL**: Interactive Formal Verification Environment with Large Language Models via Theorem Proving. [[paper](https://arxiv.org/abs/2406.14408)] [[code](https://github.com/fveler/fvel)]
- **`NAACL 2024`** **LeanReasoner**: Boosting Complex Logical Reasoning with Lean. [[paper](https://arxiv.org/abs/2403.13312)]
- **`ICLR 2024`** **Lemur**: Integrating Large Language Models in Automated Program Verification. [[paper](https://arxiv.org/abs/2310.04870)] [[code](https://github.com/wu-haoze/lemur-program-verification)]
- **`ICLR 2024`** **Llemma**: An Open Language Model For Mathematics. [[paper](https://arxiv.org/abs/2310.10631)]
- **`ASE 2024`** **LLM Meets Bounded Model Checking**: Neuro-symbolic Loop Invariant Inference. [[paper](https://doi.org/10.1145/3691620.3695014)]
- **`ASE 2024`** **PALM**: Proof Automation with Large Language Models. [[paper](https://arxiv.org/abs/2409.14274)]
- **`ACL 2024`** **Selene**: Pioneering Automated Proof in Software Verification. [[paper](https://arxiv.org/abs/2401.07663)]
- **`NeurIPS 2024`** **SGLang**: Efficient Execution of Structured Language Model Programs. [[paper](https://arxiv.org/abs/2312.07104)]
- **`LIPIcs 2024`** **Vehicle**: Bridging the Embedding Gap in the Verification of Neuro-Symbolic Programs. [[paper](https://arxiv.org/abs/2401.06379)]
- **`NeurIPS 2024`** **LLMLift**: Verified Code Transpilation with LLMs. [[paper](https://arxiv.org/abs/2406.03003)]
- **`arXiv 2024`** Combining LLM Code Generation with Formal Specifications and Reactive Program Synthesis. [[paper](https://arxiv.org/abs/2410.19736)]
- **`arXiv 2024`** **CryptoFormalEval**: Integrating LLMs and Formal Verification for Automated Cryptographic Protocol Vulnerability Detection. [[paper](https://arxiv.org/abs/2411.13627)]
- **`arXiv 2024`** **dafny-annotator**: AI-Assisted Verification of Dafny Programs. [[paper](https://arxiv.org/abs/2411.15143)] [[code](https://github.com/metareflection/dafny-annotator)]
- **`arXiv 2024`** **DeepSeekMath**: Pushing the Limits of Mathematical Reasoning in Open Language Models. [[paper](https://arxiv.org/abs/2402.03300)]
- **`arXiv 2024`** **Logic-Explainer**: Enhancing Ethical Explanations of Large Language Models through Iterative Symbolic Refinement. [[paper](https://arxiv.org/abs/2402.00745)]
- **`arXiv 2024`** Towards AI-Assisted Synthesis of Verified Dafny Methods. [[paper](https://arxiv.org/abs/2402.00247)]
- **`arXiv 2024`** Towards Automated Verification of LLM-Synthesized C Programs. [[paper](https://arxiv.org/abs/2410.14835)]
- **`arXiv 2024`** **Explanation-Refiner**: Verification and Refinement of Natural Language Explanations through LLM-Symbolic Theorem Proving. [[paper](https://arxiv.org/abs/2405.01379)] [[code](https://github.com/neuro-symbolic-ai/explanation_refinement)]
- **`FSE 2023`** **Baldur**: Whole-Proof Generation and Repair with Large Language Models. [[paper](https://arxiv.org/abs/2303.04910)] 📖
- **`ICML 2023`** Can Large Language Models Reason about Program Invariants?. [[paper](https://openreview.net/forum?id=mXv2aVqUGG)]
- **`EMNLP 2023`** Grammar-Constrained Decoding for Structured NLP Tasks without Finetuning. [[paper](https://arxiv.org/abs/2305.13971)]
- **`TOPLAS 2023`** **Passport**: Improving Automated Formal Verification Using Identifiers. [[paper](https://arxiv.org/abs/2204.10370)]
- **`Findings of EMNLP 2023`** Ranking LLM-Generated Loop Invariants for Program Verification. [[paper](https://arxiv.org/abs/2310.09342)] [[code](https://github.com/microsoft/NeuralInvariantRanker)]
- **`arXiv 2023`** A New Approach Towards Autoformalization. [[paper](https://arxiv.org/abs/2310.07957)]
- **`arXiv 2023`** **A New Era in Software Security**: Towards Self-Healing Software via Large Language Models and Formal Verification. [[paper](https://arxiv.org/abs/2305.14752)]
- **`arXiv 2023`** Certifying LLM Safety against Adversarial Prompting. [[paper](https://arxiv.org/abs/2309.02705)]
- **`arXiv 2023`** Formally Specifying the High-Level Behavior of LLM-Based Agents. [[paper](https://arxiv.org/abs/2310.08535)] [[code](https://github.com/IBM/llm-agent-framework)]
- **`arXiv 2023`** Leveraging Large Language Models for Automated Proof Synthesis in Rust. [[paper](https://arxiv.org/abs/2311.03739)]
- **`arXiv 2023`** **LLMSTEP**: LLM proofstep suggestions in Lean. [[paper](https://arxiv.org/abs/2310.18457)]
- **`arXiv 2022`** Towards a Mathematics Formalisation Assistant using Large Language Models. [[paper](https://arxiv.org/abs/2211.07524)]
- **`PLDI 2021`** Fast and precise certification of transformers. [[paper](https://doi.org/10.1145/3453483.3454056)]
- **`ICLR 2020`** **CLN2INV**: Learning Loop Invariants with Continuous Logic Networks. [[paper](https://arxiv.org/abs/1909.11542)]
- **`ICLR 2020`** Robustness Verification for Transformers. [[paper](https://arxiv.org/abs/2002.06622)]
- **`MAPL 2020`** Generating correctness proofs with neural networks. [[paper](https://arxiv.org/abs/1907.07794)] [[code](https://github.com/UCSD-PL/proverbot9001)]
- **`CPP 2019`** Exploration of neural machine translation in autoformalization of mathematics in Mizar. [[paper](https://arxiv.org/abs/1912.02636)]
- **`CAV 2019`** The Marabou Framework for Verification and Analysis of Deep Neural Networks. [[paper](https://doi.org/10.1007/978-3-030-25540-4_26)]
- **`CICM 2018`** First Experiments with Neural Translation of Informal to Formal Mathematics. [[paper](https://arxiv.org/abs/1805.06502)]
- **`NeurIPS 2018`** Learning Loop Invariants for Program Verification. [[paper](https://papers.nips.cc/paper_files/paper/2018/hash/65b1e92c585fd4c2159d5f33b5030ff2-Abstract.html)] [[code](https://github.com/PL-ML/code2inv)]
- **`SYNASC 2017`** **System Description**: Statistical Parsing of Informalized Mizar Formulas. [[paper](https://doi.org/10.1109/SYNASC.2017.00036)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-2-4"></a>

#### Structured Query Engines

- **`Findings of EACL 2026`** Analyzing LLM Instruction Optimization for Tabular Fact Verification. [[paper](https://arxiv.org/abs/2602.17937)]
- **`Findings of ACL 2026`** **Arctic-Text2SQL-R1**: Simple Rewards, Strong Reasoning in Text-to-SQL. [[paper](https://arxiv.org/abs/2505.20315)]
- **`ACL 2026`** **ASTRA**: Adaptive Semantic Tree Reasoning Architecture for Complex Table Question Answering. [[paper](https://arxiv.org/abs/2604.08999)]
- **`AKBC 2026`** Evidence-Guided Schema Normalization for Temporal Tabular Reasoning. [[paper](https://arxiv.org/abs/2512.00329)]
- **`Findings of EMNLP 2026`** **KARMA**: Knowledge graph-based Automated Reasoning Materialization and Alignment. [[paper](https://arxiv.org/abs/2607.03166)]
- **`IEEE TASLP 2026`** Large Language Model-Enhanced Symbolic Reasoning for Knowledge Base Completion. [[paper](https://arxiv.org/abs/2501.01246)]
- **`ICML 2026`** **MARS-SQL**: A multi-agent reinforcement learning framework for Text-to-SQL. [[paper](https://arxiv.org/abs/2511.01008)]
- **`AAAI 2026`** **PathMind**: A Retrieve-Prioritize-Reason Framework for Knowledge Graph Reasoning with Large Language Models. [[paper](https://arxiv.org/abs/2511.14256)]
- **`Information Fusion 2026`** **Two Heads Are Better Than One**: Integrating Knowledge from Knowledge Graphs and Large Language Models for Entity Alignment. [[paper](https://arxiv.org/abs/2401.16960)]
- **`ICML 2025`** **Alpha-SQL**: Zero-Shot Text-to-SQL using Monte Carlo Tree Search. [[paper](https://arxiv.org/abs/2502.17248)]
- **`Computers & Security 2025`** AttacKG+:Boosting Attack Knowledge Graph Construction with Large Language Models. [[paper](https://arxiv.org/abs/2405.04753)]
- **`Automation in Construction 2025`** Automating construction contract review using knowledge graph-enhanced large language models. [[paper](https://arxiv.org/abs/2309.12132)]
- **`CCIS 2025`** **Beyond Isolation**: Multi-Agent Synergy for Improving Knowledge Graph Construction. [[paper](https://arxiv.org/abs/2312.03022)]
- **`ICLR 2025`** **CHASE-SQL**: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL. [[paper](https://arxiv.org/abs/2410.01943)]
- **`NAACL 2025`** **CuriousLLM**: Elevating Multi-Document Question Answering with LLM-Enhanced Knowledge Graph Reasoning. [[paper](https://arxiv.org/abs/2404.09077)]
- **`Findings of EMNLP 2025`** **DAVIS**: Planning Agent with Knowledge Graph-Powered Inner Monologue. [[paper](https://arxiv.org/abs/2410.09252)]
- **`ACL 2025`** **Decoding on Graphs**: Faithful and Sound Reasoning on Knowledge Graphs through Generation of Well-Formed Chains. [[paper](https://arxiv.org/abs/2410.18415)]
- **`PMLR 2025`** **Dual Reasoning**: A GNN-LLM Collaborative Framework for Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2406.01145)]
- **`AAAI 2025`** Enhancing SQL Query Generation with Neurosymbolic Reasoning. [[paper](https://arxiv.org/abs/2408.13888)]
- **`ICASSP 2025`** Exploring Large Language Models for Knowledge Graph Completion. [[paper](https://arxiv.org/abs/2308.13916)] [[code](https://github.com/yao8839836/kg-llm)]
- **`NAACL 2025`** **H-STAR**: LLM-driven Hybrid SQL-Text Adaptive Reasoning on Tables. [[paper](https://aclanthology.org/2025.naacl-long.445/)]
- **`ICML 2025`** Hierarchical Planning for Complex Tasks with Knowledge Graph-RAG and Symbolic Verification. [[paper](https://arxiv.org/abs/2504.04578)]
- **`JII 2025`** Knowledge Graph Enhanced Retrieval-Augmented Generation for Failure Mode and Effects Analysis. [[paper](https://arxiv.org/abs/2406.18114)]
- **`EMNLP 2025`** **LinkAlign**: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL. [[paper](https://arxiv.org/abs/2503.18596)] [[code](https://github.com/Satissss/LinkAlign)]
- **`COLING 2025`** **MAC-SQL**: A Multi-Agent Collaborative Framework for Text-to-SQL. [[paper](https://aclanthology.org/2025.coling-main.36/)] [[code](https://github.com/wbbeyourself/MAC-SQL)] 📖
- **`COLING 2025`** **MCS-SQL**: Leveraging Multiple Prompts and Multiple-Choice Selection For Text-to-SQL Generation. [[paper](https://arxiv.org/abs/2405.07467)]
- **`ACL 2025`** **NeuSym-RAG**: Hybrid Neural Symbolic Retrieval with Multiview Structuring for PDF Question Answering. [[paper](https://arxiv.org/abs/2505.19754)]
- **`PVLDB 2025`** **OmniSQL**: Synthesizing High-quality Text-to-SQL Data at Scale. [[paper](https://arxiv.org/abs/2503.02240)] [[code](https://github.com/RUCKBReasoning/OmniSQL)]
- **`WWW 2025`** **OntoTune**: Ontology-Driven Self-training for Aligning Large Language Models. [[paper](https://arxiv.org/abs/2502.05478)]
- **`SIGMOD 2025`** **OpenSearch-SQL**: Enhancing Text-to-SQL with Dynamic Few-shot and Consistency Alignment. [[paper](https://arxiv.org/abs/2502.14913)]
- **`AAAI 2025`** Promoting Knowledge Base Question Answering by Directing LLMs to Generate Task-relevant Logical Forms. [[paper](https://doi.org/10.1609/aaai.v39i22.34564)]
- **`KBS 2025`** Prompting Large Language Models with Knowledge Graphs for Question Answering Involving Long-tail Facts. [[paper](https://arxiv.org/abs/2405.06524)]
- **`SIGIR 2025`** Reasoning and Retrieval for Complex Semi-structured Tables via Reinforced Relational Data Transformation. [[paper](https://doi.org/10.1145/3726302.3730071)]
- **`COLM 2025`** **Reasoning-SQL**: Reinforcement Learning with SQL Tailored Partial Rewards for Reasoning-Enhanced Text-to-SQL. [[paper](https://arxiv.org/abs/2503.23157)]
- **`NeurIPS 2025`** **SQL-R1**: Training Natural Language to SQL Reasoning Model By Reinforcement Learning. [[paper](https://arxiv.org/abs/2504.08600)] [[code](https://github.com/IDEA-FinAI/SQL-R1)] [[project](https://huggingface.co/collections/MPX0222forHF/sql-r1-682ae0b3483ed07ae622d8a4)]
- **`Findings of ACL 2025`** **SQLForge**: Synthesizing Reliable and Diverse Data to Enhance Text-to-SQL Reasoning in LLMs. [[paper](https://arxiv.org/abs/2505.13725)]
- **`ACL 2025`** **STaR-SQL**: Self-Taught Reasoner for Text-to-SQL. [[paper](https://arxiv.org/abs/2502.13550)]
- **`ICML 2025`** **SGU-SQL**: Structure-Guided Large Language Models for Text-to-SQL Generation. [[paper](https://arxiv.org/abs/2402.13284)]
- **`NeurIPS 2025`** **Towards Graph Foundation Models**: Training on Knowledge Graphs Enables Transferability to General Graphs. [[paper](https://arxiv.org/abs/2410.12609)]
- **`Neurosymbolic AI Journal 2025`** Towards semantically enriched embeddings for knowledge graph completion. [[paper](https://arxiv.org/abs/2308.00081)]
- **`ICLR 2025`** **Triples as the Key**: Structuring Makes Decomposition and Verification Easier in LLM-based TableQA. [[paper](https://openreview.net/forum?id=UwcZEoNP19)]
- **`AAAI 2025`** **TrustUQA**: A Trustful Framework for Unified Structured Data Question Answering. [[paper](https://arxiv.org/abs/2406.18916)]
- **`ICDE 2025`** Enhancing Large Language Models with Pseudo-and Multisource-Knowledge Graphs for Open-ended Question Answering. [[paper](https://arxiv.org/abs/2402.09911)]
- **`arXiv 2025`** **DeepEye-SQL**: A Software-Engineering-Inspired Text-to-SQL Framework. [[paper](https://arxiv.org/abs/2510.17586)]
- **`arXiv 2025`** **ExCoT**: Optimizing Reasoning for Text-to-SQL with Execution Feedback. [[paper](https://arxiv.org/abs/2503.19988)]
- **`arXiv 2025`** **ReFoRCE**: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration. [[paper](https://arxiv.org/abs/2502.00675)] [[code](https://github.com/hao-ai-lab/ReFoRCE)]
- **`arXiv 2025`** **SQL-of-Thought**: Multi-agentic Text-to-SQL with Guided Error Correction. [[paper](https://arxiv.org/abs/2509.00581)] [[code](https://github.com/shollercoaster/SQL-of-Thought)]
- **`arXiv 2025`** **XiYan-SQL**: A Novel Multi-Generator Framework for Text-to-SQL. [[paper](https://arxiv.org/abs/2507.04701)]
- **`ICANN 2024`** An Enhanced Prompt-Based LLM Reasoning Scheme via Knowledge Graph-Integrated Collaboration. [[paper](https://arxiv.org/abs/2402.04978)]
- **`KSEM 2024`** An In-Context Schema Understanding Method for Knowledge Base Question Answering. [[paper](https://arxiv.org/abs/2310.14174)]
- **`TKDE 2024`** **AutoAlign**: Fully Automatic and Effective Knowledge Graph Alignment Enabled by Large Language Models. [[paper](https://arxiv.org/abs/2307.11772)]
- **`Findings of ACL 2024`** Chain-of-History Reasoning for Temporal Knowledge Graph Forecasting. [[paper](https://arxiv.org/abs/2402.14382)]
- **`ICLR 2024`** **Chain-of-Table**: Evolving Tables in the Reasoning Chain for Table Understanding. [[paper](https://arxiv.org/abs/2401.04398)] [[code](https://github.com/cyqiq/multicot)]
- **`Findings of ACL 2024`** **ChatKBQA**: A Generate-then-Retrieve Framework for Knowledge Base Question Answering with Fine-tuned Large Language Models. [[paper](https://arxiv.org/abs/2310.08975)] [[code](https://github.com/LHRLAB/ChatKBQA)]
- **`SIGMOD 2024`** **CodeS**: Towards Building Open-source Language Models for Text-to-SQL. [[paper](https://arxiv.org/abs/2402.16347)] [[code](https://github.com/ruckbreasoning/codes)]
- **`ACL 2024`** Complex Reasoning over Logical Queries on Commonsense Knowledge Graphs. [[paper](https://arxiv.org/abs/2403.07398)]
- **`NeurIPS 2024`** Construction and Application of Materials Knowledge Graph in Multidisciplinary Materials Science via Large Language Model. [[paper](https://arxiv.org/abs/2404.03080)]
- **`Findings of EACL 2024`** Contextualization Distillation from Large Language Model for Knowledge Graph Completion. [[paper](https://arxiv.org/abs/2402.01729)]
- **`Findings of ACL 2024`** Conversational Question Answering with Reformulations over Knowledge Graph. [[paper](https://arxiv.org/abs/2312.17269)]
- **`Findings of NAACL 2024`** **DIVKNOWQA**: Assessing the Reasoning Ability of LLMs via Open-Domain Question Answering over Knowledge Base and Text. [[paper](https://arxiv.org/abs/2310.20170)]
- **`Findings of ACL 2024`** Efficient Knowledge Infusion via KG-LLM Alignment. [[paper](https://arxiv.org/abs/2406.03746)]
- **`KBS 2024`** Enhancing text-based knowledge graph completion with zero-shot large language models: A focus on semantic enhancement. [[paper](https://arxiv.org/abs/2310.08279)]
- **`ICAART 2024`** Evaluating Large Language Models in Semantic Parsing for Conversational Question Answering over Knowledge Graphs. [[paper](https://arxiv.org/abs/2401.01711)]
- **`LREC 2024`** **EventGround**: Narrative Reasoning by Grounding to Eventuality-centric Knowledge Graphs. [[paper](https://arxiv.org/abs/2404.00209)]
- **`EMNLP 2024`** **Extract, Define, Canonicalize**: An LLM-based Framework for Knowledge Graph Construction. [[paper](https://arxiv.org/abs/2404.03868)]
- **`AAAI 2024`** **FlexKBQA**: A Flexible LLM-Powered Framework for Few-Shot Knowledge Base Question Answering. [[paper](https://arxiv.org/abs/2308.12060)]
- **`EMNLP 2024`** **Generate-on-Graph**: Treat LLM as both Agent and KG for Incomplete Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2404.14741)]
- **`ACS Engineering Au 2024`** Generative retrieval-augmented ontologic graph and multi-agent strategies for interpretive large language model-based materials design. [[paper](https://arxiv.org/abs/2310.19998)]
- **`AAAI 2024`** **GLaM**: Fine-Tuning Large Language Models for Domain Knowledge Graph Alignment via Neighborhood Partitioning and Generative Subgraph Encoding. [[paper](https://arxiv.org/abs/2402.06764)]
- **`Findings of ACL 2024`** How Proficient Are Large Language Models in Formal Languages? An In-Depth Insight for Knowledge Base Question Answering. [[paper](https://arxiv.org/abs/2401.05777)]
- **`ACL 2024`** **Interactive-KBQA**: Multi-Turn Interactions for Knowledge Base Question Answering with Large Language Models. [[paper](https://arxiv.org/abs/2402.15131)]
- **`LREC 2024`** **KC-GenRe**: A Knowledge-constrained Generative Re-ranking Method Based on Large Language Models for Knowledge Graph Completion. [[paper](https://arxiv.org/abs/2403.17532)]
- **`Findings of ACL 2024`** Knowledge Graph-Enhanced Large Language Models via Path Selection. [[paper](https://arxiv.org/abs/2406.13862)]
- **`Findings of ACL 2024`** Knowledgeable Preference Alignment for LLMs in Domain-specific Question Answering. [[paper](https://arxiv.org/abs/2311.06503)]
- **`Complex & Intelligent Systems 2024`** **KnowledgeNavigator**: leveraging large language models for enhanced reasoning over knowledge graph. [[paper](https://arxiv.org/abs/2312.15880)]
- **`Findings of EMNLP 2024`** Learning to Plan for Retrieval-Augmented Large Language Models from Knowledge Graphs. [[paper](https://arxiv.org/abs/2406.14282)]
- **`Findings of ACL 2024`** **LLM as Prompter**: Low-resource Inductive Reasoning on Arbitrary Knowledge Graphs. [[paper](https://arxiv.org/abs/2402.11804)]
- **`ACM MM 2024`** Making Large Language Models Perform Better in Knowledge Graph Completion. [[paper](https://arxiv.org/abs/2310.06671)]
- **`ACL 2024`** Multimodal Reasoning with Multimodal Knowledge Graph. [[paper](https://arxiv.org/abs/2406.02030)]
- **`AAAI 2024`** **NeSyFOLD**: Neurosymbolic Framework for Interpretable Image Classification. [[paper](https://arxiv.org/abs/2301.12667)]
- **`PVLDB 2024`** **ReAcTable**: Enhancing ReAct for Table Question Answering. [[paper](https://arxiv.org/abs/2310.00815)]
- **`ICKG 2024`** **Reasoning on Efficient Knowledge Paths**: Knowledge Graph Guides Large Language Model for Domain Question Answering. [[paper](https://arxiv.org/abs/2404.10384)]
- **`ICISDM 2024`** Relations Prediction for Knowledge Graph Completion using Large Language Models. [[paper](https://arxiv.org/abs/2405.02738)]
- **`SIGIR 2024`** Retrieval-Augmented Generation with Knowledge Graphs for Customer Service Question Answering. [[paper](https://arxiv.org/abs/2404.17723)]
- **`EMNLP 2024`** **Right for Right Reasons**: Large Language Models for Verifiable Commonsense Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2403.01390)]
- **`Findings of EMNLP 2024`** **R³-NL2GQL**: A Model Coordination and Knowledge Graph Alignment Approach for NL2GQL. [[paper](https://arxiv.org/abs/2311.01862)]
- **`LREC 2024`** Self-Improvement Programming for Temporal Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2404.01720)]
- **`SWAT4HCLS 2024`** **SPARQL Generation**: an analysis on fine-tuning OpenLLaMA for Question Answering over a Life Science Knowledge Graph. [[paper](https://arxiv.org/abs/2402.04627)]
- **`TMLR 2024`** **SQL-PaLM**: Improved Large Language Model Adaptation for Text-to-SQL (extended). [[paper](https://arxiv.org/abs/2306.00739)]
- **`ACL 2024`** **SENSE**: Synthesizing Text-to-SQL Data from Weak and Strong LLMs. [[paper](https://arxiv.org/abs/2408.03256)]
- **`TACL 2024`** **TabVer**: Tabular Fact Verification with Natural Logic. [[paper](https://aclanthology.org/2024.tacl-1.89/)]
- **`PVLDB 2024`** **Text-to-SQL Empowered by Large Language Models**: A Benchmark Evaluation. [[paper](https://arxiv.org/abs/2308.15363)] [[code](https://github.com/beachwang/dail-sql)]
- **`ETFA 2024`** Toward a Method to Generate Capability Ontologies from Natural Language Descriptions. [[paper](https://arxiv.org/abs/2406.07962)]
- **`ACL 2024`** **Tree-of-Traversals**: A Zero-Shot Reasoning Algorithm for Augmenting Black-box Language Models with Knowledge Graphs. [[paper](https://arxiv.org/abs/2407.21358)]
- **`Findings of ACL 2024`** Two-stage Generative Question Answering on Temporal Knowledge Graph Using Large Language Models. [[paper](https://arxiv.org/abs/2402.16568)]
- **`NeurIPS 2024`** **UrbanKGent**: A Unified Large Language Model Agent Framework for Urban Knowledge Graph Construction. [[paper](https://arxiv.org/abs/2402.06861)] [[code](https://github.com/usail-hkust/UrbanKGent)]
- **`SemWeb Workshop 2024`** Finetuning Generative Large Language Models with Discrimination Instructions for Knowledge Graph Completion. [[paper](https://arxiv.org/abs/2407.16127)]
- **`BIONLP Workshop 2024`** **KG-Rank**: Enhancing Large Language Models for Medical QA with Knowledge Graphs and Ranking Techniques. [[paper](https://arxiv.org/abs/2403.05881)]
- **`arXiv 2024`** Automated Construction of Theme-specific Knowledge Graphs. [[paper](https://arxiv.org/abs/2404.19146)]
- **`arXiv 2024`** **AutoRD**: An Automatic and End-to-End System for Rare Disease Knowledge Graph Construction Based on Ontologies-enhanced Large Language Models. [[paper](https://arxiv.org/abs/2403.00953)]
- **`arXiv 2024`** **Chain of History**: Learning and Forecasting with LLMs for Temporal Knowledge Graph Completion. [[paper](https://arxiv.org/abs/2401.06072)]
- **`arXiv 2024`** **Chain-of-Knowledge**: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs. [[paper](https://arxiv.org/abs/2407.00653)]
- **`arXiv 2024`** **CHESS**: Contextual Harnessing for Efficient SQL Synthesis. [[paper](https://arxiv.org/abs/2405.16755)] [[code](https://github.com/shayantalaei/chess)]
- **`arXiv 2024`** **Clue-Guided Path Exploration**: An Efficient Knowledge Base Question-Answering Framework with Low Computational Resource Consumption. [[paper](https://doi.org/10.48550/arXiv.2401.13444)]
- **`arXiv 2024`** Construction of Hyper-Relational Knowledge Graphs Using Pre-Trained Large Language Models. [[paper](https://arxiv.org/abs/2403.11786)]
- **`arXiv 2024`** **Docs2KG**: Unified Knowledge Graph Construction from Heterogeneous Documents Assisted by Large Language Models. [[paper](https://arxiv.org/abs/2406.02962)]
- **`arXiv 2024`** Enhancing Temporal Knowledge Graph Forecasting with Large Language Models via Chain-of-History Reasoning. [[paper](https://doi.org/10.48550/arXiv.2402.14382)]
- **`arXiv 2024`** **From human experts to machines**: An LLM supported approach to ontology and knowledge graph construction. [[paper](https://arxiv.org/abs/2403.08345)]
- **`arXiv 2024`** **KGValidator**: A Framework for Automatic Validation of Knowledge Graph Construction. [[paper](https://arxiv.org/abs/2404.15923)]
- **`arXiv 2024`** **Logic Query of Thoughts**: Guiding Large Language Models to Answer Complex Logic Queries with Knowledge Graphs. [[paper](https://arxiv.org/abs/2404.04264)]
- **`arXiv 2024`** Multi-hop Question Answering over Knowledge Graphs using Large Language Models. [[paper](https://arxiv.org/abs/2404.19234)]
- **`arXiv 2024`** **SAC-KG**: Exploiting Large Language Models as Skilled Automatic Constructors for Domain Knowledge Graph. [[paper](https://arxiv.org/abs/2410.02811)]
- **`arXiv 2024`** **TechGPT-2.0**: A large language model project to solve the task of knowledge graph construction. [[paper](https://arxiv.org/abs/2401.04507)] [[code](https://github.com/neukg/TechGPT-2.0)]
- **`arXiv 2024`** **Text2SQL is Not Enough**: Unifying AI and Databases with TAG. [[paper](https://arxiv.org/abs/2408.14717)] [[code](https://github.com/tag-research/tag-bench)]
- **`arXiv 2024`** **UniOQA**: A Unified Framework for Knowledge Graph Question Answering with Large Language Models. [[paper](https://arxiv.org/abs/2406.02110)]
- **`Findings of EMNLP 2023`** **ACT-SQL**: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought. [[paper](https://arxiv.org/abs/2310.17342)]
- **`ISWC 2023`** Can ChatGPT Replace Traditional KBQA Models? An In-Depth Analysis of the Question Answering Performance of the GPT LLM Family. [[paper](https://arxiv.org/abs/2303.07992)]
- **`Findings of ACL 2023`** Contrastive Learning with Generated Representations for Inductive Knowledge Graph Embedding. [[paper](https://aclanthology.org/2023.findings-acl.900/)]
- **`NeurIPS 2023`** **DIN-SQL**: Decomposed In-Context Learning of Text-to-SQL with Self-Correction. [[paper](https://arxiv.org/abs/2304.11015)] [[code](https://github.com/mohammadrezapourreza/few-shot-nl2sql-with-prompting)]
- **`ACL 2023`** **Don’t Generate, Discriminate**: A Proposal for Grounding Language Models to Real-World Environments. [[paper](https://arxiv.org/abs/2212.09736)] [[code](https://github.com/dki-lab/pangu)]
- **`Phil. Trans. R. Soc. A 2023`** **DreamCoder**: growing generalizable, interpretable knowledge with wake–sleep Bayesian program learning. [[paper](https://arxiv.org/abs/2006.08381)]
- **`ACL 2023`** **FactKG**: Fact Verification via Reasoning on Knowledge Graphs. [[paper](https://arxiv.org/abs/2305.06590)]
- **`ACL 2023`** **KB-BINDER**: Few-shot In-context Learning on Knowledge Base Question Answering. [[paper](https://aclanthology.org/2023.acl-long.385/)] [[code](https://github.com/TIGER-AI-Lab/KB-BINDER)] 📖
- **`EMNLP 2023`** Fine-tuned LLMs Know More, Hallucinate Less with Few-Shot Sequence-to-Sequence Semantic Parsing over Wikidata. [[paper](https://arxiv.org/abs/2305.14202)]
- **`RuleML+RR 2023`** Fine-tuning Large Enterprise Language Models via Ontological Reasoning. [[paper](https://arxiv.org/abs/2306.10723)]
- **`CCIS 2023`** In-Context Learning for Knowledge Base Question Answering for Unmanned Systems based on Large Language Models. [[paper](https://arxiv.org/abs/2311.02956)]
- **`ICML 2023`** Interpretable Neural-Symbolic Concept Reasoning. [[paper](https://arxiv.org/abs/2304.14068)] [[code](https://github.com/pietrobarbiero/pytorch_explain)]
- **`Findings of ACL 2023`** Investigating Transformer-Guided Chaining for Interpretable Natural Logic Reasoning. [[paper](https://aclanthology.org/2023.findings-acl.588/)]
- **`SIGIR 2023`** **Large Language Models are Versatile Decomposers**: Decomposing Evidence and Questions for Table-based Reasoning. [[paper](https://arxiv.org/abs/2301.13808)]
- **`IROS 2023`** **LGMCTS**: Language-Guided Monte-Carlo Tree Search for Executable Semantic Object Rearrangement. [[paper](https://arxiv.org/abs/2309.15821)] [[code](https://github.com/changhaonan/LGMCTS-D)]
- **`ACL 2023`** Query Structure Modeling for Inductive Logical Reasoning Over Knowledge Graphs. [[paper](https://aclanthology.org/2023.acl-long.259/)]
- **`EMNLP 2023`** **ReasoningLM**: Enabling Structural Subgraph Reasoning in Pre-trained Language Models for Question Answering over Knowledge Graph. [[paper](https://aclanthology.org/2023.emnlp-main.228/)]
- **`ACL 2023`** Simple Augmentations of Logical Rules for Neuro-Symbolic Knowledge Graph Completion. [[paper](https://aclanthology.org/2023.acl-short.23/)]
- **`EMNLP 2023`** **StructGPT**: A General Framework for Large Language Model to Reason over Structured Data. [[paper](https://arxiv.org/abs/2305.09645)] 📖
- **`NLRSE Workshop 2023`** Knowledge-Augmented Language Model Prompting for Zero-Shot Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2306.04136)]
- **`arXiv 2023`** A Multimodal Ecological Civilization Pattern Recommendation Method Based on Large Language Models and Knowledge Graph. [[paper](https://arxiv.org/abs/2310.18951)]
- **`arXiv 2023`** **C3**: Zero-shot Text-to-SQL with ChatGPT. [[paper](https://arxiv.org/abs/2307.07306)] [[code](https://github.com/bigbigwatermalon/c3sql)]
- **`arXiv 2023`** Enhancing Knowledge Graph Construction Using Large Language Models. [[paper](https://arxiv.org/abs/2305.04676)]
- **`arXiv 2023`** Evaluating and Enhancing Large Language Models for Conversational Reasoning on Knowledge Graphs. [[paper](https://arxiv.org/abs/2312.11282)]
- **`arXiv 2023`** Iterative Zero-Shot LLM Prompting for Knowledge Graph Construction. [[paper](https://arxiv.org/abs/2307.01128)]
- **`arXiv 2023`** **Knowledge Graph Completion Models are Few-shot Learners**: An Empirical Study of Relation Labeling in E-commerce with LLMs. [[paper](https://arxiv.org/abs/2305.09858)]
- **`arXiv 2023`** Leveraging LLMs in Scholarly Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2311.09841)]
- **`arXiv 2023`** On Exploring the Reasoning Capability of Large Language Models with Knowledge Graphs. [[paper](https://arxiv.org/abs/2312.00353)]
- **`arXiv 2023`** **RecallM**: An Adaptable Memory Mechanism with Temporal Understanding for Large Language Models. [[paper](https://arxiv.org/abs/2307.02738)]
- **`arXiv 2023`** **Retrieve-Rewrite-Answer**: A KG-to-Text Enhanced LLMs Framework for Knowledge Graph Question Answering. [[paper](https://arxiv.org/abs/2309.11206)]
- **`EMNLP 2022`** Empowering Language Models with Knowledge Graph Reasoning for Open-Domain Question Answering. [[paper](https://arxiv.org/abs/2211.08380)]
- **`arXiv 2022`** **Binder**: Binding Language Models in Symbolic Languages. [[paper](https://arxiv.org/abs/2210.02875)] [[code](https://github.com/xlang-ai/Binder)]
- **`arXiv 2022`** **Greybox XAI**: a Neural-Symbolic learning framework to produce interpretable predictions for image classification. [[paper](https://arxiv.org/abs/2209.14974)] [[code](https://github.com/AdriBento/Greybox-)]
- **`Findings of ACL 2021`** Leveraging Abstract Meaning Representation for Knowledge Base Question Answering. [[paper](https://aclanthology.org/2021.findings-acl.339/)]
- **`EMNLP 2021`** **PICARD**: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models. [[paper](https://aclanthology.org/2021.emnlp-main.779/)] 📖
- **`KSEM 2021`** Sememes-Based Framework for Knowledge Graph Embedding with Comprehensive-Information. [[paper](https://doi.org/10.1007/978-3-030-82147-0_34)]
- **`CICM 2020`** Guiding Inferences in Connection Tableau by Recurrent Neural Networks. [[paper](https://arxiv.org/abs/1905.07961)]
- **`ACL 2019`** Relation Embedding with Dihedral Group in Knowledge Graph. [[paper](https://aclanthology.org/P19-1026/)]
- **`arXiv 2019`** Neural Variational Inference For Estimating Uncertainty in Knowledge Graph Embeddings. [[paper](https://arxiv.org/abs/1906.04985)]
- **`EMNLP 2015`** A Tableau Prover for Natural Logic and Language. [[paper](https://aclanthology.org/D15-1296/)]
- **`ITP 2015`** Learning to Parse on Aligned Corpora (Rough Diamond). [[paper](https://doi.org/10.1007/978-3-319-22102-1_15)]
- **`Cognition 1991`** Ontological categories guide young children's inductions of word meaning: Object terms and substance terms. [[paper](https://doi.org/10.1016/0010-0277(91)90051-5)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-2-5"></a>

#### Planning Engines and Replanning

- **`ICRA 2026`** Fast Task Planning With Neuro-Symbolic Relaxation. [[paper](https://arxiv.org/abs/2507.15975)]
- **`ICLR 2026`** **Grounding Generative Planners in Verifiable Logic**: A Hybrid Architecture for Trustworthy Embodied AI. [[paper](https://arxiv.org/abs/2602.08373)]
- **`NeurIPS 2026`** Hierarchical Task Network Planning with LLM-Generated Heuristics. [[paper](https://arxiv.org/abs/2605.07707)]
- **`ICRA 2026`** **LAD-VF**: LLM-Automatic Differentiation Enables Fine-Tuning-Free Robot Planning from Formal Methods Feedback. [[paper](https://arxiv.org/abs/2509.18384)]
- **`ICLR 2026`** Natural Language PDDL (NL-PDDL) for Open-world Goal-oriented Commonsense Regression Planning in Embodied AI. [[paper](https://openreview.net/forum?id=kWCNhRdcDI)]
- **`NeurIPS 2026`** Property-Guided LLM Program Synthesis for Planning. [[paper](https://arxiv.org/abs/2605.16142)]
- **`AAAI 2026`** **SPIRAL**: Symbolic LLM Planning via Grounded and Reflective Search. [[paper](https://arxiv.org/abs/2512.23167)]
- **`ICAPS 2026`** Successor-Generator Planning with LLM-generated Heuristics. [[paper](https://arxiv.org/abs/2501.18784)]
- **`arXiv 2026`** A Close Look At World Model Recovery In Supervised Fine-Tuned LLM Planners. [[paper](https://arxiv.org/abs/2606.03685)]
- **`arXiv 2026`** **Agentic LLM Planning via Step-Wise PDDL Simulation**: An Empirical Characterisation. [[paper](https://arxiv.org/abs/2603.06064)]
- **`arXiv 2026`** LLM-Evolved Domain-Independent Heuristics for Symbolic AI Planning. [[paper](https://arxiv.org/abs/2605.29649)]
- **`arXiv 2026`** Localizing and Correcting Errors for LLM-based Planners. [[paper](https://arxiv.org/abs/2602.00276)]
- **`ICRA 2025`** Bootstrapping Object-Level Planning with Large Language Models. [[paper](https://arxiv.org/abs/2409.12262)]
- **`IJCAI 2025`** **Breaking the Self-Evaluation Barrier**: Reinforced Neuro-Symbolic Planning with Large Language Models. [[paper](https://doi.org/10.24963/ijcai.2025/682)]
- **`ICIC 2025`** Can LLM be a Good Path Planner based on Prompt Engineering? Mitigating the Hallucination for Path Planning. [[paper](https://arxiv.org/abs/2408.13184)]
- **`NeurIPS 2025`** **Classical Planning with LLM-Generated Heuristics**: Challenging the State of the Art with Python Code. [[paper](https://arxiv.org/abs/2503.18809)]
- **`ICRA 2025`** **DELTA**: Decomposed Efficient Long-Term Robot Task Planning Using Large Language Models. [[paper](https://arxiv.org/abs/2404.03275)]
- **`ICRA 2025`** Fast and Accurate Task Planning using Neuro-Symbolic Language Models and Multi-Level Goal Decomposition. [[paper](https://arxiv.org/abs/2409.19250)]
- **`IJCAI 2025`** Improving Efficiency of Answer Set Planning with Rough Solutions from Large Language Models for Robotic Task Planning. [[paper](https://doi.org/10.24963/ijcai.2025/509)]
- **`ICRA 2025`** **LaMMA-P**: Generalizable Multi-Agent Long-Horizon Task Allocation and Planning with LM-Driven PDDL Planner. [[paper](https://arxiv.org/abs/2409.20560)] 📖
- **`NAACL 2025`** Language Models Can Infer Action Semantics for Symbolic Planners from Environment Feedback. [[paper](https://aclanthology.org/2025.naacl-long.440/)]
- **`CoRL 2025`** Meta-Optimization and Program Search using Language Models for Task and Motion Planning. [[paper](https://arxiv.org/abs/2505.03725)]
- **`Findings of ACL 2025`** **Metagent-P**: A Neuro-Symbolic Planning Agent with Metacognition for Open Worlds. [[paper](https://aclanthology.org/2025.findings-acl.1169)]
- **`ACL 2025`** Open-World Planning via Lifted Regression with LLM-Inferred Affordances for Embodied Agents. [[paper](https://aclanthology.org/2025.acl-long.1018/)]
- **`AAAI 2025`** **Safe Planner**: Empowering Safety Awareness in Large Pre-Trained Models for Robot Task Planning. [[paper](https://arxiv.org/abs/2411.06920)]
- **`TMLR 2025`** Tree Search for Language Model Agents. [[paper](https://arxiv.org/abs/2407.01476)]
- **`ASE 2025`** **Bridging LLM Planning Agents and Formal Methods**: A Case Study in Plan Verification. [[paper](https://arxiv.org/abs/2510.03469)]
- **`arXiv 2025`** End-to-end PDDL Planning with Hardcoded and Dynamic Agents. [[paper](https://arxiv.org/abs/2512.09629)]
- **`arXiv 2025`** **LLM Reasoner and Automated Planner**: A New NPC Approach. [[paper](https://arxiv.org/abs/2501.10106)]
- **`arXiv 2025`** **LLM+MAP**: Bimanual Robot Task Planning using Large Language Models and Planning Domain Definition Language. [[paper](https://arxiv.org/abs/2503.17309)]
- **`arXiv 2025`** **LOOP**: A Plug-and-Play Neuro-Symbolic Framework for Enhancing Planning in Autonomous Systems. [[paper](https://arxiv.org/abs/2508.13371)]
- **`arXiv 2025`** **SafePlan**: Leveraging Formal Logic and Chain-of-Thought Reasoning for Enhanced Safety in LLM-based Robotic Task Planning. [[paper](https://arxiv.org/abs/2503.06892)]
- **`arXiv 2025`** **T3 Planner**: A Self-Correcting LLM Framework for Robotic Motion Planning with Temporal Logic. [[paper](https://arxiv.org/abs/2510.16767)]
- **`arXiv 2025`** Toward PDDL Planning Copilot. [[paper](https://arxiv.org/abs/2509.12987)]
- **`arXiv 2025`** **VerifyLLM**: LLM-Based Pre-Execution Task Plan Verification for Robots. [[paper](https://arxiv.org/abs/2507.05118)]
- **`arXiv 2025`** **VeriPlan**: Integrating Formal Verification and LLMs into End-User Planning. [[paper](https://arxiv.org/abs/2502.17898)]
- **`CoRL 2024`** **APRICOT**: Active Preference Learning and Constraint-Aware Task Planning with LLMs. [[paper](https://arxiv.org/abs/2410.19656)]
- **`RSS 2024`** **AutoGPT+P**: Affordance-based Task Planning with Large Language Models. [[paper](https://arxiv.org/abs/2402.10778)]
- **`ICRA 2024`** **AutoTAMP**: Autoregressive Task and Motion Planning with LLMs as Translators and Checkers. [[paper](https://arxiv.org/abs/2306.06531)] [[code](https://github.com/yongchao98/AutoTAMP)]
- **`ICML 2024`** Language Agent Tree Search Unifies Reasoning Acting and Planning in Language Models. [[paper](https://arxiv.org/abs/2310.04406)] [[code](https://github.com/lapisrocks/LanguageAgentTreeSearch)]
- **`RSS 2024`** Language-Augmented Symbolic Planner for Open-World Task Planning. [[paper](https://arxiv.org/abs/2407.09792)]
- **`IROS 2024`** **LLM3**: Large Language Model-based Task and Motion Planning with Motion Failure Reasoning. [[paper](https://arxiv.org/abs/2403.11552)]
- **`ICMLA 2024`** **NSP**: A Neuro-Symbolic Natural Language Navigational Planner. [[paper](https://arxiv.org/abs/2409.06859)]
- **`AAAI 2024`** **SayCanPay**: Heuristic Planning with Large Language Models using Learnable Domain Knowledge. [[paper](https://arxiv.org/abs/2308.12682)]
- **`NeurIPS 2024`** **Thought of Search**: Planning with Language Models Through The Lens of Efficiency. [[paper](https://arxiv.org/abs/2404.11833)]
- **`ICLR 2024`** **Tree-Planner**: Efficient Close-loop Task Planning with Large Language Models. [[paper](https://arxiv.org/abs/2310.08582)] [[code](https://github.com/Aaron617/tree-planner)]
- **`NeurIPS 2024 Workshop`** **LLM-DP**: Dynamic Planning with a LLM. [[paper](https://openreview.net/forum?id=ewx2RFiEYR)] [[code](https://github.com/itl-ed/llm-dp)] 📖
- **`arXiv 2024`** **Beyond A***: Better Planning with Transformers via Search Dynamics Bootstrapping. [[paper](https://arxiv.org/abs/2402.14083)] [[code](https://github.com/facebookresearch/searchformer)]
- **`arXiv 2024`** **CLMASP**: Coupling Large Language Models with Answer Set Programming for Robotic Task Planning. [[paper](https://arxiv.org/abs/2406.03367)]
- **`arXiv 2024`** Guiding Long-Horizon Task and Motion Planning with Vision Language Models. [[paper](https://arxiv.org/abs/2410.02193)]
- **`arXiv 2024`** LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks. [[paper](https://arxiv.org/abs/2402.01817)]
- **`arXiv 2024`** **Robust Planning with LLM-Modulo Framework**: Case Study in Travel Planning. [[paper](https://arxiv.org/abs/2405.20625)]
- **`arXiv 2024`** Towards Human Awareness in Robot Task Planning with Large Language Models. [[paper](https://arxiv.org/abs/2404.11267)]
- **`arXiv 2024`** **TwoStep**: Multi-agent Task Planning using Classical Planners and Large Language Models. [[paper](https://arxiv.org/abs/2403.17246)]
- **`arXiv 2024`** What's the Plan? Evaluating and Developing Planning-Aware Techniques for Language Models. [[paper](https://arxiv.org/abs/2402.11489)]
- **`NeurIPS 2023`** **AdaPlanner**: Adaptive Planning from Feedback with Language Models. [[paper](https://arxiv.org/abs/2305.16653)] [[code](https://github.com/haotiansun14/AdaPlanner)]
- **`NeurIPS 2023`** Leveraging Pre-trained Large Language Models to Construct and Utilize World Models for Model-based Task Planning. [[paper](https://arxiv.org/abs/2305.14909)] [[code](https://github.com/GuanSuns/LLMs-World-Models-for-Planning)] 📖
- **`IJCAI 2023`** **Plansformer Tool**: Demonstrating Generation of Symbolic Plans Using Transformers. [[paper](https://doi.org/10.24963/ijcai.2023/839)]
- **`EMNLP 2023`** Reasoning with Language Model is Planning with World Model. [[paper](https://aclanthology.org/2023.emnlp-main.507/)]
- **`IROS 2023`** Task and Motion Planning with Large Language Models for Object Rearrangement. [[paper](https://arxiv.org/abs/2303.06247)]
- **`Autonomous Robots 2023`** **Text2Motion**: from natural language instructions to feasible plans. [[paper](https://arxiv.org/abs/2303.12153)]
- **`arXiv 2023`** **Errors are Useful Prompts**: Instruction Guided Task Programming with Verifier-Assisted Iterative Prompting. [[paper](https://arxiv.org/abs/2303.14100)] [[code](https://github.com/ac-rad/xdl-generation)]
- **`arXiv 2023`** **LLM+P**: Empowering Large Language Models with Optimal Planning Proficiency. [[paper](https://arxiv.org/abs/2304.11477)] [[code](https://github.com/Cranial-XIX/llm-pddl)] 📖
- **`arXiv 2023`** **Neuro Symbolic Reasoning for Planning**: Counterexample Guided Inductive Synthesis using Large Language Models and Satisfiability Solving. [[paper](https://arxiv.org/abs/2309.16436)]
- **`NAACL 2022`** **NeuroLogic A*esque Decoding**: Constrained Text Generation with Lookahead Heuristics. [[paper](https://aclanthology.org/2022.naacl-main.57/)]
- **`ICRA 2022`** **SGL**: Symbolic Goal Learning in a Hybrid, Modular Framework for Human Instruction Following. [[paper](https://arxiv.org/abs/2202.12912)]
- **`ACL 2022`** Skill Induction and Planning with Latent Language. [[paper](https://arxiv.org/abs/2110.01517)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-2-6"></a>

#### Simulation, Optimization and Physical Execution

- **`npj Artificial Intelligence 2026`** A self-correcting multi-agent LLM framework for language-based physics simulation and explanation. [[paper](https://doi.org/10.1038/s44387-025-00057-z)]
- **`ICML 2026`** **AnalogVerifier**: A Neuro-Symbolic Framework for Analog Circuit Verification. [[paper](https://openreview.net/forum?id=jTiplBUfn9)] 📖
- **`arXiv 2026`** **Vertex-Softmax**: Tight Transformer Verification via Exact Softmax Optimization. [[paper](https://arxiv.org/abs/2605.10974)]
- **`ECAI 2025`** Generative Agents for Multi-Agent Autoformalization of Interaction Scenarios. [[paper](https://arxiv.org/abs/2412.08805)]
- **`AAAI 2025`** **Instruction-Augmented Long-Horizon Planning**: Embedding Grounding Mechanisms in Embodied Mobile Manipulation. [[paper](https://arxiv.org/abs/2503.08084)]
- **`Artificial Intelligence 2025`** Integrating Symbolic Reasoning into Neural Generative Models for Design Generation. [[paper](https://arxiv.org/abs/2310.09383)]
- **`NeurIPS 2025`** **LaRes**: Evolutionary Reinforcement Learning with LLM-based Adaptive Reward Search. [[paper](https://doi.org/10.52202/085713-0786)]
- **`CVPR 2025`** **LayoutVLM**: Differentiable Optimization of 3D Layout via Vision-Language Models. [[paper](https://arxiv.org/abs/2412.02193)] [[code](https://github.com/sunfanyunn/LayoutVLM)] [[project](https://ai.stanford.edu/~sunfanyun/layoutvlm/)] 📖
- **`NAACL 2025`** **LLaMA-Berry**: Pairwise Optimization for O1-like Olympiad-Level Mathematical Reasoning. [[paper](https://arxiv.org/abs/2410.02884)] [[code](https://github.com/trotsky1997/MathBlackBox)]
- **`The Physics of Fluids 2025`** **OpenFOAMGPT**: A retrieval-augmented large language model (LLM) agent for OpenFOAM-based computational fluid dynamics. [[paper](https://arxiv.org/abs/2501.06327)]
- **`arXiv 2025`** Achieving Scalable Robot Autonomy via neurosymbolic planning using lightweight local LLM. [[paper](https://arxiv.org/abs/2505.08492)] [[code](https://github.com/NichAttGH/Gideon)]
- **`arXiv 2025`** **LogicGuard**: Improving Embodied LLM agents through Temporal Logic based Critics. [[paper](https://arxiv.org/abs/2507.03293)]
- **`ICML 2024`** **Code as Reward**: Empowering Reinforcement Learning with VLMs. [[paper](https://arxiv.org/abs/2402.04764)]
- **`IJAIRR 2024`** Consolidating Trees of Robotic Plans Generated Using Large Language Models to Improve Reliability. [[paper](https://arxiv.org/abs/2401.07868)]
- **`ICML 2024`** Convex and Bilevel Optimization for Neural-Symbolic Inference and Learning. [[paper](https://openreview.net/forum?id=6NQ77Vj3DT)]
- **`ICLR 2024`** **Eureka**: Human-Level Reward Design via Coding Large Language Models. [[paper](https://arxiv.org/abs/2310.12931)] [[code](https://github.com/eureka-research/Eureka)]
- **`ICRA 2024`** **PlanCollabNL**: Leveraging Large Language Models for Adaptive Plan Generation in Human-Robot Collaboration. [[paper](https://doi.org/10.1109/icra57147.2024.10610055)]
- **`CoRL 2024`** **ReKep**: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation. [[paper](https://arxiv.org/abs/2409.01652)]
- **`ICLR 2024`** **Text2Reward**: Reward Shaping with Language Models for Reinforcement Learning. [[paper](https://arxiv.org/abs/2309.11489)] [[code](https://github.com/xlang-ai/text2reward)]
- **`EMNLP 2024`** **To the Globe (TTG)**: Towards Language-Driven Guaranteed Travel Planning. [[paper](https://arxiv.org/abs/2410.16456)]
- **`CoRL 2024`** **Trust the PRoC3S**: Solving Long-Horizon Robotics Problems with LLMs and Constraint Satisfaction. [[paper](https://arxiv.org/abs/2406.05572)] [[code](https://github.com/Learning-and-Intelligent-Systems/proc3s)]
- **`arXiv 2024`** **Anticipate & Collab**: Data-driven Task Anticipation and Knowledge-driven Planning for Human-robot Collaboration. [[paper](https://arxiv.org/abs/2404.03587)] [[code](https://github.com/dataplan-hrc/DaTAPlan)]
- **`arXiv 2024`** Steering Language Models with Game-Theoretic Solvers. [[paper](https://arxiv.org/abs/2402.01704)]
- **`CoRL 2023`** **L2R**: Language to Rewards for Robotic Skill Synthesis. [[paper](https://arxiv.org/abs/2306.08647)]
- **`ICRA 2023`** Learning Neuro-symbolic Programs for Language Guided Robot Manipulation. [[paper](https://arxiv.org/abs/2211.06652)]
- **`Frontiers in Robotics and AI 2023`** **Learning to reason over scene graphs**: a case study of finetuning GPT-2 into a robot language model for grounded task planning. [[paper](https://arxiv.org/abs/2305.07716)]
- **`PMLR 2022`** **JARVIS**: A Neuro-Symbolic Commonsense Reasoning Framework for Conversational Embodied Agents. [[paper](https://arxiv.org/abs/2208.13266)]
- **`IEEE T-ASE 2022`** **RoboCat**: A Category Theoretic Framework for Robotic Interoperability Using Goal-Oriented Programming. [[paper](https://doi.org/10.1109/tase.2021.3094055)]
- **`arXiv 2022`** Leveraging Language Models to Efficiently Learn Symbolic Optimization Solutions. [[paper](https://ala2022.github.io/papers/ALA2022_paper_24.pdf)]
- **`arXiv 2021`** Deep Symbolic Optimization for Electric Component Sizing in Fixed Topology Power Converters. [[paper](https://openreview.net/forum?id=u_ghY9PnAyZ)]
- **`arXiv 2021`** **Improving exploration in policy gradient search**: Application to symbolic optimization. [[paper](https://arxiv.org/abs/2107.09158)]
- **`MLCAD 2020`** Exploring Logic Optimizations with Reinforcement Learning and Graph Convolutional Network. [[paper](https://doi.org/10.1145/3380446.3430622)] [[code](https://github.com/krzhu/abcRL)]
- **`NeurIPS 2015`** **Galileo**: Perceiving Physical Object Properties by Integrating a Physics Engine with Deep Learning. [[paper](https://proceedings.neurips.cc/paper_files/paper/2015/hash/d09bf41544a3365a46c9077ebb5e35c3-Abstract.html)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-3"></a>

### Pattern 3 · Search and Discovery

*The model proposes many candidate symbolic objects and an evaluator scores them, so the system can search for equations, proofs or programs that no single sample would find.*

<a id="sec-a-3-1"></a>

#### Symbolic Equation Discovery

- **`ICML 2026`** **DecAEvolve**: Decompose, Adapt, and Evolve for Effective LLM-based Scientific Equation Discovery. [[paper](https://openreview.net/forum?id=nApMHaYSM6)]
- **`ICML 2026`** **Deliberate Evolution**: Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs. [[paper](https://arxiv.org/abs/2606.04360)]
- **`NeurIPS 2026`** **FunctionEvolve**: Structure-Guided Symbolic Regression with LLMs. [[paper](https://arxiv.org/abs/2606.07704)]
- **`ICML 2026`** **Influence-Guided Symbolic Regression**: Scientific Discovery via LLM-Driven Equation Search with Granular Feedback. [[paper](https://arxiv.org/abs/2605.29184)]
- **`KDD 2026 AI for Sciences Track 2026`** LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization. [[paper](https://arxiv.org/abs/2602.10576)]
- **`NeurIPS 2026`** **VIPER-R1**: Mimicking the Physicist's Eye:A VLM-centric Approach for Physics Formula Discovery. [[paper](https://arxiv.org/abs/2508.17380)] [[code](https://github.com/Jiaaqiliu/VIPER-R1)] [[project](https://jiaaqiliu.github.io/VIPER-R1/)]
- **`ICLR 2026`** **SR-Scientist**: Scientific Equation Discovery With Agentic AI. [[paper](https://arxiv.org/abs/2510.11661)] [[code](https://github.com/GAIR-NLP/SR-Scientist)]
- **`Neural Networks 2026`** **UniSymNet**: A Unified Symbolic Network with Sparse Encoding and Bi-level Optimization. [[paper](https://arxiv.org/abs/2505.06091)]
- **`arXiv 2026`** Language models guide symbolic equation discovery by controlling search. [[paper](https://arxiv.org/abs/2607.04156)]
- **`arXiv 2026`** **Think like a Scientist**: Physics-guided LLM Agent for Equation Discovery. [[paper](https://arxiv.org/abs/2602.12259)]
- **`The Physics of Fluids 2025`** **AutoTurb**: Using large language models for automatic algebraic turbulence model discovery. [[paper](https://doi.org/10.1063/5.0247759)]
- **`ICLR 2025`** **KAN**: Kolmogorov-Arnold Networks. [[paper](https://arxiv.org/abs/2404.19756)] [[code](https://github.com/kindxiaoming/pykan)]
- **`Nature Communications 2025`** Learning interpretable network dynamics via universal neural symbolic regression. [[paper](https://arxiv.org/abs/2411.06833)]
- **`IEEE TEVC 2025`** **LLM-Meta-SR**: In-Context Learning for Evolving Selection Operators in Symbolic Regression. [[paper](https://arxiv.org/abs/2505.18602)]
- **`ICLR 2025`** **LLM-SR**: Scientific Equation Discovery via Programming with Large Language Models. [[paper](https://arxiv.org/abs/2404.18400)] [[code](https://github.com/deep-symbolic-mathematics/LLM-SR)] 📖
- **`PNAS 2025`** **SR-LLM**: An incremental symbolic regression framework driven by LLM-based retrieval-augmented generation. [[paper](https://doi.org/10.1073/pnas.2516995122)] 📖
- **`AAAI 2025`** Symbolic Neural Ordinary Differential Equations. [[paper](https://arxiv.org/abs/2503.08059)]
- **`arXiv 2025`** A neural symbolic model for space physics. [[paper](https://arxiv.org/abs/2503.07994)]
- **`arXiv 2025`** Can Test-time Computation Mitigate Reproduction Bias in Neural Symbolic Regression?. [[paper](https://arxiv.org/abs/2505.22081)]
- **`arXiv 2025`** **DrSR**: LLM based Scientific Equation Discovery with Dual Reasoning from Data and Experience. [[paper](https://arxiv.org/abs/2506.04282)]
- **`arXiv 2025`** Knowledge integration for physics-informed symbolic regression using pre-trained large language models. [[paper](https://arxiv.org/abs/2509.03036)]
- **`arXiv 2025`** **LLM-Feynman**: Leveraging Large Language Models for Universal Scientific Formula and Theory Discovery. [[paper](https://arxiv.org/abs/2503.06512)]
- **`ICML 2024`** Automated Statistical Model Discovery with Language Models. [[paper](https://arxiv.org/abs/2402.17879)]
- **`NeurIPS 2024`** **D3**: Data-Driven Discovery of Dynamical Systems in Pharmacology using Large Language Models. [[paper](https://doi.org/10.52202/079017-3053)]
- **`TNNLS 2024`** Deep Learning and Symbolic Regression for Discovering Parametric Equations. [[paper](https://arxiv.org/abs/2207.00529)]
- **`ACL 2024`** **In-Context Symbolic Regression**: Leveraging Large Language Models for Function Discovery. [[paper](https://arxiv.org/abs/2404.19094)] [[code](https://github.com/merlerm/In-Context-Symbolic-Regression)]
- **`The Physics of Fluids 2024`** Large language models for automatic equation discovery of nonlinear dynamics. [[paper](https://doi.org/10.1063/5.0224297)]
- **`ICML 2024`** **LLM and Simulation as Bilevel Optimizers**: A New Paradigm to Advance Physical Scientific Discovery. [[paper](https://arxiv.org/abs/2405.09783)] [[code](https://github.com/PingchuanMa/SGA)]
- **`ICLR 2024`** **SNIP**: Bridging Mathematical Symbolic and Numeric Realms with Unified Pre-training. [[paper](https://arxiv.org/abs/2310.02227)] [[code](https://github.com/deep-symbolic-mathematics/Multimodal-Math-Pretraining)]
- **`NeurIPS 2024`** **LaSR**: Symbolic Regression with a Learned Concept Library. [[paper](https://arxiv.org/abs/2409.09359)] 📖
- **`IEEE Access 2024`** **SymFormer**: End-to-End Symbolic Regression Using Transformer-Based Architecture. [[paper](https://arxiv.org/abs/2205.15764)]
- **`IJCAI 2024`** Vertical Symbolic Regression via Deep Policy Gradient. [[paper](https://arxiv.org/abs/2402.00254)]
- **`arXiv 2024`** Combining Neural Networks and Symbolic Regression for Analytical Lyapunov Function Discovery. [[paper](https://arxiv.org/abs/2406.15675)]
- **`arXiv 2024`** **LLM4ED**: Large Language Models for Automatic Equation Discovery. [[paper](https://arxiv.org/abs/2405.07761)]
- **`ICML 2023`** Controllable Neural Symbolic Regression. [[paper](https://arxiv.org/abs/2304.10336)]
- **`ICML 2023`** Deep Generative Symbolic Regression with Monte-Carlo-Tree-Search. [[paper](https://arxiv.org/abs/2302.11223)] 📖
- **`ApJ 2023`** Deep Symbolic Regression for Physics Guided by Units Constraints: Toward the Automated Discovery of Physical Laws. [[paper](https://arxiv.org/abs/2303.03192)] [[code](https://github.com/wassimtenachi/physo)]
- **`NeurIPS 2023`** **TPSR**: Transformer-based Planning for Symbolic Regression. [[paper](https://arxiv.org/abs/2303.06833)] [[code](https://github.com/deep-symbolic-mathematics/TPSR)]
- **`NeurIPS 2022`** A Unified Framework for Deep Symbolic Regression. [[paper](https://openreview.net/forum?id=2FNnBhwJsHK)]
- **`NeurIPS 2022`** **CoNSoLe**: Convex Neural Symbolic Learning. [[paper](https://arxiv.org/abs/2206.00257)]
- **`ICLR 2021`** **Deep symbolic regression**: Recovering mathematical expressions from data via risk-seeking policy gradients. [[paper](https://arxiv.org/abs/1912.04871)] [[code](https://github.com/dso-org/deep-symbolic-optimization)] 📖
- **`TNNLS 2021`** Integration of Neural Network-Based Symbolic Regression in Deep Learning for Scientific Discovery. [[paper](https://arxiv.org/abs/1912.04825)]
- **`ICML 2021`** Neural Symbolic Regression that Scales. [[paper](https://arxiv.org/abs/2106.06427)]
- **`NeurIPS 2021`** Symbolic Regression via Neural-Guided Genetic Programming Population Seeding. [[paper](https://arxiv.org/abs/2111.00053)]
- **`NeurIPS 2020`** **AI Feynman 2.0**: Pareto-optimal symbolic regression exploiting graph modularity. [[paper](https://arxiv.org/abs/2006.10782)]
- **`NeurIPS 2020`** Discovering Symbolic Models from Deep Learning with Inductive Biases. [[paper](https://arxiv.org/abs/2006.11287)] [[code](https://github.com/MilesCranmer/symbolic_deep_...)]
- **`arXiv 2020`** **OccamNet**: A Fast Neural Model for Symbolic Regression at Scale. [[paper](https://arxiv.org/abs/2007.10784)]
- **`arXiv 2019`** Neural-Guided Symbolic Regression with Semantic Prior. [[paper](https://arxiv.org/abs/1901.07714)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-3-2"></a>

#### Formal Proof Search

- **`ICML 2026`** A Minimal Agent for Automated Theorem Proving. [[paper](https://arxiv.org/abs/2602.24273)]
- **`ICML 2026`** Automated Formal Proofs of Combinatorial Identities via Wilf-Zeilberger Guidance and LLMs. [[paper](https://arxiv.org/abs/2605.04472)]
- **`NeurIPS 2026`** **DAPS**: Dependency-Aware Premise Selection for LLM Theorem Proving. [[paper](https://arxiv.org/abs/2610.41536)]
- **`NeurIPS 2026`** Distilling LLM Feedback for Lean Theorem Proving. [[paper](https://arxiv.org/abs/2605.30861)]
- **`ICLR 2026`** **EvolProver**: Advancing Automated Theorem Proving by Evolving Formalized Problems via Symmetry and Difficulty. [[paper](https://arxiv.org/abs/2510.00732)]
- **`ICLR 2026`** **GAR**: Generative Adversarial Reinforcement Learning for Formal Theorem Proving. [[paper](https://arxiv.org/abs/2510.11769)]
- **`ICLR 2026`** **Hilbert**: Recursively Building Formal Proofs with Informal Reasoning. [[paper](https://arxiv.org/abs/2509.22819)]
- **`Findings of EMNLP 2026`** **HybridProver**: Augmenting Theorem Proving with LLM-Driven Proof Synthesis and Refinement. [[paper](https://arxiv.org/abs/2505.15740)]
- **`ASE 2026`** **KVerus**: Scalable and Resilient Formal Verification Proof Generation for Rust Code. [[paper](https://arxiv.org/abs/2605.03822)] [[code](https://github.com/asterinas/KVerus)]
- **`NeurIPS 2026`** **LEAP**: Supercharging LLMs for Formal Mathematics with Agentic Frameworks. [[paper](https://arxiv.org/abs/2606.03303)]
- **`OSDI 2026`** Neuro-Symbolic Proof Generation for Scaling Systems Software Verification. [[paper](https://arxiv.org/abs/2603.19715)] [[code](https://github.com/SoaringE/seL4-proof-search)]
- **`ICML 2026`** **Numina-Lean-Agent**: An Open and General Agentic Reasoning System for Formal Mathematics. [[paper](https://arxiv.org/abs/2601.14027)] [[code](https://github.com/project-numina/numina-lean-agent)] [[project](https://demo.projectnumina.ai/)]
- **`ICLR 2026`** **ProofOptimizer**: Training Language Models to Simplify Proofs without Human Demonstrations. [[paper](https://arxiv.org/abs/2510.15700)]
- **`TMLR 2026`** **Prover Agent**: An Agent-based Framework for Formal Mathematical Proofs. [[paper](https://arxiv.org/abs/2506.19923)] [[code](https://github.com/kAIto47802/Prover-Agent)]
- **`arXiv 2026`** Advancing Mathematics Research with AI-Driven Formal Proof Search. [[paper](https://arxiv.org/abs/2605.22763)]
- **`arXiv 2026`** **Pythagoras-Prover**: Advancing Efficient Formal Proving via Augmented Lean Formalisation. [[paper](https://arxiv.org/abs/2606.12594)]
- **`NeurIPS 2025`** **APOLLO**: Automated LLM and Lean Collaboration for Advanced Formal Reasoning. [[paper](https://arxiv.org/abs/2505.05758)] [[code](https://github.com/aziksh-ospanov/APOLLO)]
- **`ACL 2025`** **Aristotle**: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework. [[paper](https://arxiv.org/abs/2412.16953)] [[code](https://github.com/Aiden0526/Aristotle)] 📖
- **`ACL 2025`** **BFS-Prover**: Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving. [[paper](https://arxiv.org/abs/2502.03438)]
- **`ICLR 2025`** **CARTS**: Advancing Neural Theorem Proving with Diversified Tactic Calibration and Bias-Resistant Tree Search. [[paper](https://openreview.net/forum?id=VQwI055flA)]
- **`ICLR 2025`** **DeepSeek-Prover-V1.5**: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search. [[paper](https://arxiv.org/abs/2408.08152)] [[code](https://github.com/deepseek-ai/deepseek-prover-v1.5)]
- **`ICML 2025`** Efficient Neural Theorem Proving via Fine-grained Proof Structure Analysis. [[paper](https://arxiv.org/abs/2501.18310)]
- **`COLM 2025`** **Goedel-Prover**: A Frontier Model for Open-Source Automated Theorem Proving. [[paper](https://arxiv.org/abs/2502.07640)] [[code](https://github.com/Goedel-LM/Goedel-Prover)]
- **`JSC 2025`** Graph Sequence Learning for Premise Selection. [[paper](https://arxiv.org/abs/2303.15642)]
- **`ICLR 2025`** **ImProver**: Agent-Based Automated Proof Optimization. [[paper](https://arxiv.org/abs/2410.04753)]
- **`ICLR 2025`** **Lean-STaR**: Learning to Interleave Thinking and Proving. [[paper](https://arxiv.org/abs/2407.10040)]
- **`ICLR 2025`** **LeanAgent**: Lifelong Learning for Formal Theorem Proving. [[paper](https://arxiv.org/abs/2410.06209)] [[code](https://github.com/lean-dojo/LeanAgent)]
- **`TMLR 2025`** **LeanProgress**: Guiding Search for Neural Theorem Proving via Proof Progress Prediction. [[paper](https://arxiv.org/abs/2502.17925)]
- **`ICML 2025`** **MA-LoT**: Model-Collaboration Lean-based Long Chain-of-Thought Reasoning enhances Formal Theorem Proving. [[paper](https://arxiv.org/abs/2503.03205)] [[code](https://github.com/rickyskywalker/leanofthought-official)]
- **`JSC 2025`** Machine Learning Meets The Herbrand Universe. [[paper](https://arxiv.org/abs/2210.03590)]
- **`NeurIPS 2025`** **MPS-Prover**: Advancing Stepwise Theorem Proving by Multi-Perspective Search and Data Curation. [[paper](https://arxiv.org/abs/2505.10962)]
- **`PMLR 2025`** **Neural Theorem Proving**: Generating and Structuring Proofs for Formal Verification. [[paper](https://arxiv.org/abs/2504.17017)]
- **`Nature 2025`** Olympiad-level formal mathematical reasoning with reinforcement learning. [[paper](https://doi.org/10.1038/s41586-025-09833-y)] 📖
- **`NeurIPS 2025`** **DSP+**: Reviving DSP for Advanced Theorem Proving in the Era of Reasoning Models. [[paper](https://arxiv.org/abs/2506.11487)]
- **`arXiv 2025`** **Aristotle**: IMO-level Automated Theorem Proving. [[paper](https://arxiv.org/abs/2510.01346)] [[project](https://harmonic.fun/)]
- **`arXiv 2025`** **Ax-Prover**: a deep reasoning agentic framework for theorem proving in mathematics and quantum physics. [[paper](https://arxiv.org/abs/2510.12787)]
- **`arXiv 2025`** **CuDIP**: Enhancing Theorem Proving in LLMs via Curriculum Learning-based Direct Preference Optimization. [[paper](https://arxiv.org/abs/2502.18532)]
- **`arXiv 2025`** **DeepTheorem**: Advancing LLM Reasoning for Theorem Proving Through Natural Language and Reinforcement Learning. [[paper](https://arxiv.org/abs/2505.23754)]
- **`arXiv 2025`** Discovering New Theorems via LLMs with In-Context Proof Learning in Lean. [[paper](https://arxiv.org/abs/2509.14274)]
- **`arXiv 2025`** **Kimina-Prover Preview**: Towards Large Formal Reasoning Models with Reinforcement Learning. [[paper](https://arxiv.org/abs/2504.11354)] [[code](https://github.com/MoonshotAI/Kimina-Prover-Preview)]
- **`arXiv 2025`** **Leanabell-Prover-V2**: Verifier-integrated Reasoning for Formal Theorem Proving via Reinforcement Learning. [[paper](https://arxiv.org/abs/2507.08649)] [[code](https://github.com/Leanabell-LM/Leanabell-Prover-V2)]
- **`arXiv 2025`** **Lemmanaid**: Neuro-Symbolic Lemma Conjecturing. [[paper](https://arxiv.org/abs/2504.04942)]
- **`arXiv 2025`** **LLM Library Learning Fails**: A LEGO-Prover Case Study. [[paper](https://arxiv.org/abs/2504.03048)]
- **`arXiv 2025`** Proof Strategy Extraction from LLMs for Enhancing Symbolic Provers. [[paper](https://arxiv.org/abs/2510.10131)]
- **`arXiv 2025`** **ProofCompass**: Enhancing Specialized Provers with LLM Guidance. [[paper](https://arxiv.org/abs/2507.14335)]
- **`arXiv 2025`** **REAL-Prover**: Retrieval Augmented Lean Prover for Mathematical Reasoning. [[paper](https://arxiv.org/abs/2505.20613)] [[code](https://github.com/frenzymath/REAL-Prover)]
- **`arXiv 2025`** Reinforced Large Language Model is a formal theorem prover. [[paper](https://arxiv.org/abs/2502.08908)] [[code](https://github.com/zhilingluo/theorem_prover)]
- **`arXiv 2025`** **BFS-Prover-V2**: Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers. [[paper](https://arxiv.org/abs/2509.06493)]
- **`arXiv 2025`** **Seed-Prover**: Deep and Broad Reasoning for Automated Theorem Proving. [[paper](https://arxiv.org/abs/2507.23726)] [[code](https://github.com/ByteDance-Seed/Seed-Prover)]
- **`arXiv 2025`** **Delta Prover**: Solving Formal Math Problems by Decomposition and Iterative Reflection. [[paper](https://arxiv.org/abs/2507.15225)]
- **`arXiv 2025`** Steering LLMs for Formal Theorem Proving. [[paper](https://arxiv.org/abs/2502.15507)]
- **`arXiv 2025`** **StepFun-Prover Preview**: Let's Think and Verify Step by Step. [[paper](https://arxiv.org/abs/2507.20199)]
- **`COLM 2024`** **COPRA**: An In-Context Learning Agent for Formal Theorem-Proving. [[paper](https://arxiv.org/abs/2310.04353)] [[code](https://github.com/trishullab/copra)]
- **`EMNLP 2024`** **BC-Prover**: Backward Chaining Prover for Formal Theorem Proving. [[paper](https://aclanthology.org/2024.emnlp-main.180/)]
- **`PNAS 2024`** Evaluating language models for mathematics through interactions. [[paper](https://arxiv.org/abs/2306.01694)]
- **`ICML 2024`** **Graph2Tac**: Online Representation Learning of Formal Math Concepts. [[paper](https://arxiv.org/abs/2401.02949)]
- **`TMLR 2024`** **Lyra**: Orchestrating Dual Correction in Automated Theorem Proving. [[paper](https://arxiv.org/abs/2309.15806)] [[code](https://github.com/chuanyang-zheng/lyra-theorem-prover)]
- **`ICLR 2024`** **Magnushammer**: A Transformer-based Approach to Premise Selection. [[paper](https://arxiv.org/abs/2303.04488)]
- **`NeurIPS 2024`** **POETRY**: Proving Theorems Recursively. [[paper](https://arxiv.org/abs/2405.14414)]
- **`ICLR 2024`** **REFACTOR**: Learning to Extract Theorems from Proofs. [[paper](https://arxiv.org/abs/2402.17032)]
- **`Nature 2024`** **AlphaGeometry**: Solving olympiad geometry without human demonstrations. [[paper](https://doi.org/10.1038/s41586-023-06747-5)] [[code](https://github.com/google-deepmind/alphageometry)] 📖
- **`SIGCSE 2024`** Solving Proof Block Problems Using Large Language Models. [[paper](https://doi.org/10.1145/3626252.3630928)]
- **`arXiv 2024`** **HUNYUANPROVER**: A Scalable Data Synthesis Framework and Guided Tree Search for Automated Theorem Proving. [[paper](https://arxiv.org/abs/2412.20735)]
- **`arXiv 2024`** **InternLM2.5-StepProver**: Advancing Automated Theorem Proving via Critic-Guided Search. [[paper](https://arxiv.org/abs/2410.15700)]
- **`arXiv 2024`** **LEAN-GitHub**: Compiling GitHub LEAN repositories for a versatile LEAN prover. [[paper](https://arxiv.org/abs/2407.17227)]
- **`arXiv 2024`** Machine learning and information theory concepts towards an AI Mathematician. [[paper](https://arxiv.org/abs/2403.04571)]
- **`arXiv 2024`** **Pantograph**: A Machine-to-Machine Interaction Interface for Advanced Theorem Proving, High Level Reasoning, and Data Extraction in Lean 4. [[paper](https://arxiv.org/abs/2410.16429)] [[code](https://github.com/stanford-centaur/PyPantograph)]
- **`arXiv 2024`** **TongGeometry**: Proposing and solving olympiad geometry with guided tree search. [[paper](https://arxiv.org/abs/2412.10673)]
- **`arXiv 2024`** **SubgoalXL**: Subgoal-based Expert Learning for Theorem Proving. [[paper](https://arxiv.org/abs/2408.11172)]
- **`arXiv 2024`** **VerMCTS**: Synthesizing Multi-Step Programs using a Verifier, a Large Language Model, and Tree Search. [[paper](https://arxiv.org/abs/2402.08147)] [[code](https://github.com/namin/llm-verified-with-monte-carlo-tree-search)]
- **`arXiv 2024`** Wu's Method can Boost Symbolic AI to Rival Silver Medalists and AlphaGeometry to Outperform Gold Medalists at IMO Geometry. [[paper](https://arxiv.org/abs/2404.06405)]
- **`IJCAI 2023`** An Ensemble Approach for Automated Theorem Proving Based on Efficient Name Invariant Graph Neural Representations. [[paper](https://arxiv.org/abs/2305.08676)]
- **`EACL 2023`** **BERT Is Not The Count**: Learning to Match Mathematical Statements with Proofs. [[paper](https://arxiv.org/abs/2302.09350)]
- **`CICM 2023`** **CoProver**: A Recommender System for Proof Construction. [[paper](https://arxiv.org/abs/2304.10486)]
- **`ACL 2023`** **DT-Solver**: Automated Theorem Proving with Dynamic-Tree Sampling Guided by Proof-level Value Function. [[paper](https://aclanthology.org/2023.acl-long.706)]
- **`ICLR 2023`** Formal Mathematics Statement Curriculum Learning. [[paper](https://arxiv.org/abs/2202.01344)] [[code](https://github.com/openai/lean-gym)]
- **`FroCoS 2023`** Learning Proof Transformations and Its Applications in Interactive Theorem Proving. [[paper](https://doi.org/10.1007/978-3-031-43369-6_13)]
- **`TPAMI 2023`** Learning to Guide a Saturation-Based Theorem Prover. [[paper](https://arxiv.org/abs/2106.03906)]
- **`NeurIPS 2023`** Mathematical Capabilities of ChatGPT. [[paper](https://arxiv.org/abs/2301.13867)]
- **`ITP 2023`** MizAR 60 for Mizar 50. [[paper](https://arxiv.org/abs/2303.06686)]
- **`NeurIPS 2023`** **MLFMF**: Data Sets for Machine Learning for Mathematical Formalization. [[paper](https://arxiv.org/abs/2310.16005)]
- **`Phil. Trans. R. Soc. A 2023`** **Peano**: learning formal mathematical reasoning. [[paper](https://arxiv.org/abs/2211.15864)]
- **`EMNLP 2023`** **UniMath**: A Foundational and Multimodal Mathematical Reasoner. [[paper](https://aclanthology.org/2023.emnlp-main.440/)]
- **`NeSy 2023`** Exploring Mathematical Conjecturing with Large Language Models. [[paper](https://ceur-ws.org/Vol-3432/paper5.pdf)]
- **`arXiv 2023`** **Decomposing the Enigma**: Subgoal-based Demonstration Learning for Formal Theorem Proving. [[paper](https://arxiv.org/abs/2305.16366)]
- **`arXiv 2023`** Enhancing Neural Theorem Proving through Data Augmentation and Dynamic Sampling Method. [[paper](https://arxiv.org/abs/2312.14188)]
- **`arXiv 2023`** Getting More out of Large Language Models for Proofs. [[paper](https://arxiv.org/abs/2305.04369)]
- **`arXiv 2023`** **gym-saturation**: Gymnasium Environments for Saturation Provers (System description). [[paper](https://arxiv.org/abs/2309.09022)]
- **`arXiv 2023`** Large Language Models for Mathematicians. [[paper](https://arxiv.org/abs/2312.04556)]
- **`arXiv 2023`** **Large Language Models' Understanding of Math**: Source Criticism and Extrapolation. [[paper](https://arxiv.org/abs/2311.07618)]
- **`IJMLC 2022`** Attention recurrent cross-graph neural network for selecting premises. [[paper](https://doi.org/10.1007/s13042-021-01448-9)]
- **`ICSE 2022`** Diversity-Driven Automated Formal Verification. [[paper](https://doi.org/10.1145/3510003.3510138)]
- **`EMNLP 2022`** **Entailer**: Answering Questions with Faithful and Truthful Chains of Reasoning. [[paper](https://aclanthology.org/2022.emnlp-main.134/)]
- **`EMNLP 2022`** Generating Natural Language Proofs with Verifier-Guided Search. [[paper](https://aclanthology.org/2022.emnlp-main.7/)]
- **`IJCAR 2022`** Guiding an Automated Theorem Prover with Neural Rewriting. [[paper](https://doi.org/10.1007/978-3-031-10769-6_35)]
- **`NeurIPS 2022`** Learning to Find Proofs and Theorems by Learning to Refine Search Strategies. [[paper](https://arxiv.org/abs/2205.14229)]
- **`Findings of NAACL 2022`** **METGEN**: A Module-Based Entailment Tree Generation Framework for Answer Explanation. [[paper](https://aclanthology.org/2022.findings-naacl.145/)]
- **`NeurIPS 2022`** **NaturalProver**: Grounded Mathematical Proof Generation with Language Models. [[paper](https://arxiv.org/abs/2205.12910)]
- **`ICLR 2022`** Proof Artifact Co-training for Theorem Proving with Language Models. [[paper](https://arxiv.org/abs/2102.06203)]
- **`TACL 2022`** **ProoFVer**: Natural Logic Theorem Proving for Fact Verification. [[paper](https://aclanthology.org/2022.tacl-1.59/)]
- **`ICML 2022`** Proving Theorems using Incremental Learning and Hindsight Experience Replay. [[paper](https://arxiv.org/abs/2112.10664)]
- **`ITP 2022`** The Isabelle ENIGMA. [[paper](https://arxiv.org/abs/2205.01981)]
- **`NeurIPS 2022`** **Thor**: Wielding Hammers to Integrate Language Models and Automated Theorem Provers. [[paper](https://arxiv.org/abs/2205.10893)]
- **`TextGraphs 2022`** **IJS at TextGraphs-16 Natural Language Premise Selection Task**: Will Contextual Information Improve Natural Language Premise Selection?. [[paper](https://aclanthology.org/2022.textgraphs-1.12/)]
- **`TextGraphs 2022`** Keyword-based Natural Language Premise Selection for an Automatic Mathematical Statement Proving. [[paper](https://aclanthology.org/2022.textgraphs-1.14/)]
- **`TextGraphs 2022`** **SNLP at TextGraphs 2022 Shared Task**: Unsupervised Natural Language Premise Selection in Mathematical Texts Using Sentence-MPNet. [[paper](https://aclanthology.org/2022.textgraphs-1.13/)]
- **`TextGraphs 2022`** TextGraphs 2022 Shared Task on Natural Language Premise Selection. [[paper](https://aclanthology.org/2022.textgraphs-1.11/)]
- **`TextGraphs 2022`** **TextGraphs-16 Natural Language Premise Selection Task**: Zero-Shot Premise Selection with Prompting Generative Language Models. [[paper](https://aclanthology.org/2022.textgraphs-1.15/)]
- **`arXiv 2022`** **Draft, Sketch, and Prove**: Guiding Formal Theorem Provers with Informal Proofs. [[paper](https://arxiv.org/abs/2210.12283)] [[code](https://github.com/albertqjiang/draft_sketch_prove)]
- **`arXiv 2022`** Formal Premise Selection With Language Models. [[paper](http://aitp-conference.org/2022/abstract/AITP_2022_paper_32.pdf)]
- **`arXiv 2022`** **HTPS**: HyperTree Proof Search for Neural Theorem Proving. [[paper](https://arxiv.org/abs/2205.11491)]
- **`arXiv 2022`** Learning to Prove Trigonometric Identities. [[paper](https://arxiv.org/abs/2207.06679)]
- **`Journal of Logic and Computation 2021`** A Study of Continuous Vector Representationsfor Theorem Proving. [[paper](https://arxiv.org/abs/2101.09142)]
- **`FroCoS 2021`** Fast and Slow Enigmas and Parental Guidance. [[paper](https://arxiv.org/abs/2107.06750)]
- **`CADE 2021`** Improving ENIGMA-style Clause Selection while Learning From History. [[paper](https://doi.org/10.1007/978-3-030-79876-5_31)]
- **`CICM 2021`** Improving Stateful Premise Selection with Transformers. [[paper](https://doi.org/10.1007/978-3-030-81097-9_6)]
- **`TABLEAUX 2021`** **lazyCoP**: Lazy Paramodulation Meets Neurally Guided Search. [[paper](https://doi.org/10.1007/978-3-030-86059-2_11)]
- **`EPTCS 2021`** Learned Provability Likelihood for Tactical Search. [[paper](https://arxiv.org/abs/2109.03234)]
- **`ICML 2021`** **LIME**: Learning Inductive Bias for Primitives of Mathematical Reasoning. [[paper](https://arxiv.org/abs/2101.06223)]
- **`EACL 2021`** **STAR**: Cross-modal [STA]tement [R]epresentation for selecting relevant mathematical premises. [[paper](https://aclanthology.org/2021.eacl-main.282/)]
- **`NeurIPS 2021`** **TacticZero**: Learning to Prove Theorems from Scratch with Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/2102.09756)]
- **`TABLEAUX 2021`** The Role of Entropy in Guiding a Connection Prover. [[paper](https://arxiv.org/abs/2105.14706)]
- **`FroCoS 2021`** Vampire With a Brain Is a Good ITP Hammer. [[paper](https://arxiv.org/abs/2102.03529)]
- **`arXiv 2021`** Graph Contrastive Pre-training for Effective Theorem Reasoning. [[paper](https://arxiv.org/abs/2108.10821)]
- **`arXiv 2021`** Latent Action Space for Eﬃcient Planning in Theorem Proving. [[paper](https://aitp-conference.org/2021/abstract/paper_24.pdf)]
- **`arXiv 2021`** Learning Theorem Proving Components. [[paper](https://arxiv.org/abs/2107.10034)]
- **`arXiv 2021`** Training a First-Order Theorem Prover from Synthetic Data. [[paper](https://arxiv.org/abs/2103.03798)]
- **`BigCom 2020`** Automated Theorem Proving via Interacting with Proof Assistants by Dynamic Strategies. [[paper](https://doi.org/10.1109/BigCom51056.2020.00016)]
- **`IJCAR 2020`** **ENIGMA Anonymous**: Symbol-Independent Inference Guiding Machine (System Description). [[paper](https://arxiv.org/abs/2002.05406)]
- **`AAAI 2020`** Graph Representations for Higher-Order Logic and Theorem Proving. [[paper](https://arxiv.org/abs/1905.10006)]
- **`ICLR 2020`** Language Modeling for Formal Mathematics. [[paper](https://arxiv.org/abs/2006.04757)]
- **`NeurIPS 2020`** Learning to Prove Theorems by Learning to Generate Theorems. [[paper](https://arxiv.org/abs/2002.07019)]
- **`CAV 2020`** **Manthan**: A Data-Driven Approach for Boolean Function Synthesis. [[paper](https://arxiv.org/abs/2005.06922)]
- **`ICLR 2020`** Mathematical Reasoning in Latent Space. [[paper](https://arxiv.org/abs/1909.11851)]
- **`LREC 2020`** **Natural Language Premise Selection**: Finding Supporting Statements for Mathematical Text. [[paper](https://arxiv.org/abs/2004.14959)]
- **`ACL 2020`** Premise Selection in Natural Language Mathematical Texts. [[paper](https://aclanthology.org/2020.acl-main.657/)]
- **`EMNLP 2020`** **PRover**: Proof Generation for Interpretable Reasoning over Rules. [[paper](https://arxiv.org/abs/2010.02830)]
- **`ICLP 2020`** Stateful Premise Selection by Recurrent Neural Networks. [[paper](https://arxiv.org/abs/2004.08212)]
- **`PACMPL 2020`** **TacTok**: semantics-aware proof synthesis. [[paper](https://doi.org/10.1145/3428299)]
- **`arXiv 2020`** An Experimental Study of Formula Embeddings for Automated Theorem Proving in First-Order Logic. [[paper](https://arxiv.org/abs/2002.00423)]
- **`arXiv 2020`** Learning to Prove from Synthetic Theorems. [[paper](https://arxiv.org/abs/2006.11259)]
- **`FroCoS 2019`** A Neurally-Guided, Parallel Theorem Prover. [[paper](https://doi.org/10.1007/978-3-030-29007-8_3)]
- **`ICLR 2019`** **GamePad**: A Learning Environment for Theorem Proving. [[paper](https://arxiv.org/abs/1806.00608)]
- **`NeurIPS 2019`** Learning dynamic polynomial proofs. [[paper](https://arxiv.org/abs/1906.01681)]
- **`arXiv 2019`** **ENIGMA-NG**: Efficient Neural and Gradient-Boosted Inference Guidance for E. [[paper](https://arxiv.org/abs/1903.03182)]
- **`arXiv 2019`** Hammering Mizar by Learning Clause Guidance. [[paper](https://arxiv.org/abs/1904.01677)]
- **`arXiv 2019`** Learning to Reason in Large Theories without Imitation. [[paper](https://arxiv.org/abs/1905.10501)]
- **`arXiv 2019`** Property Invariant Embedding for Automated Reasoning. [[paper](https://arxiv.org/abs/1911.12073)]
- **`arXiv 2019`** Towards Finding Longer Proofs. [[paper](https://arxiv.org/abs/1905.13100)]
- **`arXiv 2018`** Automated Theorem Proving in Intuitionistic Propositional Logic by Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/1811.00796)]
- **`arXiv 2018`** Premise selection with neural networks and distributed representation of features. [[paper](https://arxiv.org/abs/1807.10268)]
- **`EMNLP 2017`** **LangPro**: Natural Language Theorem Prover. [[paper](https://aclanthology.org/D17-2020/)]
- **`ICONIP 2017`** Tree-Structure CNN for Automated Theorem Proving. [[paper](https://doi.org/10.1007/978-3-319-70096-0_1)]
- **`arXiv 2017`** Deep Network Guided Proof Search. [[paper](https://arxiv.org/abs/1701.06972)]
- **`arXiv 2016`** **Holophrasm**: a neural Automated Theorem Prover for higher-order logic. [[paper](https://arxiv.org/abs/1608.02644)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-3-3"></a>

#### Program and Algorithm Discovery

- **`NeurIPS 2026`** **AVO**: Agentic Variation Operators for Autonomous Evolutionary Search. [[paper](https://arxiv.org/abs/2603.24517)]
- **`ICLR 2026`** **CALM**: Co-evolution of Algorithms and Language Model for Automatic Heuristic Design. [[paper](https://arxiv.org/abs/2505.12285)]
- **`Findings of EMNLP 2026`** **CodeEvolve**: an open-source evolutionary framework for algorithmic discovery and optimization. [[paper](https://aclanthology.org/2026.findings-emnlp.1345/)] [[code](https://github.com/inter-science/codeevolve)] 📖
- **`ICLR 2026`** **Darwin Godel Machine**: Open-Ended Evolution of Self-Improving Agents. [[paper](https://arxiv.org/abs/2505.22954)] [[code](https://github.com/jennyzzt/dgm)]
- **`AAAI 2026`** **EoH-S**: Evolution of Heuristic Set using LLMs for Automated Heuristic Design. [[paper](https://arxiv.org/abs/2508.03082)]
- **`ICML 2026`** Learning to Discover at Test Time. [[paper](https://arxiv.org/abs/2601.16175)]
- **`ICLR 2026`** **LLEMA**: Evolutionary Search with LLMs for Multi-Objective Materials Discovery. [[paper](https://arxiv.org/abs/2510.22503)] [[code](https://github.com/scientific-discovery/LLEMA)]
- **`ICLR 2026`** LLM-Guided Evolutionary Program Synthesis for Quasi-Monte Carlo Design. [[paper](https://arxiv.org/abs/2510.03650)]
- **`ICLR 2026`** Multimodal LLM-assisted Evolutionary Search for Programmatic Control Policies. [[paper](https://arxiv.org/abs/2508.05433)]
- **`ICML 2026`** **PathWise**: Planning through World Model for Automated Heuristic Design via Self-Evolving LLMs. [[paper](https://arxiv.org/abs/2601.20539)]
- **`ICLR 2026`** **ShinkaEvolve**: Towards Open-Ended And Sample-Efficient Program Evolution. [[paper](https://arxiv.org/abs/2509.19349)]
- **`AAAI 2026`** Tapas are free! Training-Free Adaptation of Programmatic Agents via LLM-Guided Program Synthesis in Dynamic Environments. [[paper](https://arxiv.org/abs/2508.11425)]
- **`ICLR 2025`** **AFlow**: Automating Agentic Workflow Generation. [[paper](https://arxiv.org/abs/2410.10762)] [[code](https://github.com/foundationagents/aflow)]
- **`COLM 2025`** **Algorithm Discovery With LLMs**: Evolutionary Search Meets Reinforcement Learning. [[paper](https://arxiv.org/abs/2504.05108)]
- **`ICLR 2025`** **ADAS**: Automated Design of Agentic Systems. [[paper](https://arxiv.org/abs/2408.08435)] [[code](https://github.com/shengranhu/adas)]
- **`ICLR 2025`** **BARC**: Combining Induction and Transduction for Abstract Reasoning. [[paper](https://arxiv.org/abs/2411.02272)] [[code](https://github.com/xu3kev/barc)]
- **`ICLR 2025`** **MolLEO**: Efficient Evolutionary Search Over Chemical Space with Large Language Models. [[paper](https://arxiv.org/abs/2406.16976)] [[code](https://github.com/zoom-wang112358/molleo)]
- **`AAAI 2025`** **HSEvo**: Elevating Automatic Heuristic Design with Diversity-Driven Harmony Search and Genetic Algorithm Using LLMs. [[paper](https://arxiv.org/abs/2412.14995)]
- **`ACL 2025`** **Interactive Evolution**: A Neural-Symbolic Self-Training Framework For Large Language Models. [[paper](https://arxiv.org/abs/2406.11736)] [[code](https://github.com/xufangzhi/ENVISIONS)]
- **`ICML 2025`** **MCTS-AHD**: Monte Carlo Tree Search for Comprehensive Exploration in LLM-Based Automatic Heuristic Design. [[paper](https://arxiv.org/abs/2501.08603)] [[code](https://github.com/zz1358m/mcts-ahd-master)]
- **`NeurIPS 2025`** **Partition to Evolve**: Niching-enhanced Evolution with LLMs for Automated Algorithm Discovery. [[paper](https://doi.org/10.52202/085713-5177)]
- **`ICML 2025`** **SOAR**: Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI. [[paper](https://arxiv.org/abs/2507.14172)] [[code](https://github.com/flowersteam/SOAR)]
- **`arXiv 2025`** **AlphaResearch**: Accelerating New Algorithm Discovery with Language Models. [[paper](https://arxiv.org/abs/2511.08522)] [[code](https://github.com/answers111/alpha-research)] 📖
- **`arXiv 2025`** **Barbarians at the Gate**: How AI is Upending Systems Research. [[paper](https://arxiv.org/abs/2510.06189)]
- **`arXiv 2025`** Mathematical exploration and discovery at scale. [[paper](https://arxiv.org/abs/2511.02864)]
- **`NeurIPS 2024`** **REx**: Code Repair with LLMs gives an Exploration-Exploitation Tradeoff. [[paper](https://arxiv.org/abs/2405.17503)]
- **`ICML 2024`** **CodeIt**: Self-Improving Language Models with Prioritized Hindsight Replay. [[paper](https://arxiv.org/abs/2402.04858)] [[code](https://github.com/Qualcomm-AI-research/codeit)]
- **`NeurIPS 2024`** **DiscoPOP**: Discovering Preference Optimization Algorithms with and for Large Language Models. [[paper](https://arxiv.org/abs/2406.08414)] [[code](https://github.com/luchris429/DiscoPOP)]
- **`ICML 2024`** **Evolution of Heuristics**: Towards Efficient Automatic Algorithm Design Using Large Language Model. [[paper](https://arxiv.org/abs/2401.02051)]
- **`ICLR 2024`** **Hypothesis Search**: Inductive Reasoning with Language Models. [[paper](https://arxiv.org/abs/2309.05660)] [[code](https://github.com/relento/hypothesis_search)]
- **`NeurIPS 2024`** **HYSYNTH**: Context-Free LLM Approximation for Guiding Program Synthesis. [[paper](https://arxiv.org/abs/2405.15880)]
- **`NeurIPS 2024`** Is Programming by Example solved by LLMs?. [[paper](https://arxiv.org/abs/2406.08316)]
- **`ACM TELO 2024`** **Language Model Crossover**: Variation through Few-Shot Prompting. [[paper](https://arxiv.org/abs/2302.12170)]
- **`Nature 2024`** **FunSearch**: Mathematical discoveries from program search with large language models. [[paper](https://doi.org/10.1038/s41586-023-06924-6)] [[code](https://github.com/google-deepmind/funsearch)] 📖
- **`ICLR 2024`** **Phenomenal Yet Puzzling**: Testing Inductive Reasoning Capabilities of Language Models with Hypothesis Refinement. [[paper](https://arxiv.org/abs/2310.08559)] [[code](https://github.com/linlu-qiu/lm-inductive-reasoning)]
- **`NeurIPS 2024`** **ReEvo**: Large Language Models as Hyper-Heuristics with Reflective Evolution. [[paper](https://arxiv.org/abs/2402.01145)]
- **`ICLR 2024`** **Symbol**: Generating Flexible Black-Box Optimizers through Symbolic Equation Learning. [[paper](https://arxiv.org/abs/2402.02355)]
- **`arXiv 2024`** **LLaMEA**: A Large Language Model Evolutionary Algorithm for Automatically Generating Metaheuristics. [[paper](https://arxiv.org/abs/2405.20132)]
- **`NeurIPS 2023`** **EvoPrompting**: Language Models for Code-Level Neural Architecture Search. [[paper](https://arxiv.org/abs/2302.14838)]
- **`Nature 2023`** **AlphaDev**: Faster sorting algorithms discovered using deep reinforcement learning. [[paper](https://doi.org/10.1038/s41586-023-06004-9)]
- **`NeurIPS 2023`** **Lion**: Symbolic Discovery of Optimization Algorithms. [[paper](https://arxiv.org/abs/2302.06675)]
- **`arXiv 2023`** **PG-TD**: Planning with Large Language Models for Code Generation. [[paper](https://arxiv.org/abs/2303.05510)]
- **`arXiv 2022`** **ELM**: Evolution through Large Models. [[paper](https://arxiv.org/abs/2206.08896)]
- **`ICML 2021`** Discovering symbolic policies with deep reinforcement learning. [[paper](https://proceedings.mlr.press/v139/landajuela21a.html)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-4"></a>

### Pattern 4 · Symbolic Memory and Persistent State

*Symbolic structures are kept across steps, tasks or episodes: stored facts, tracked state, reusable skills and lemmas, and explicit models of the environment.*

<a id="sec-a-4-1"></a>

#### Declarative Knowledge Memory

- **`Findings of ACL 2026`** **LiCoMemory**: Lightweight and Cognitive Agentic Memory for Efficient Long-Term Reasoning. [[paper](https://arxiv.org/abs/2511.01448)] [[code](https://github.com/EverM0re/LiCoMemory)]
- **`ACL 2026`** **MAGMA**: A Multi-Graph based Agentic Memory Architecture for AI Agents. [[paper](https://arxiv.org/abs/2601.03236)] [[code](https://github.com/FredJiang0324/MAMGA)]
- **`Findings of ACL 2026`** **Memory Matters More**: Event-Centric Memory as a Logic Map for Agent Searching and Reasoning. [[paper](https://arxiv.org/abs/2601.04726)]
- **`NeurIPS 2025`** **A-Mem**: Agentic Memory for LLM Agents. [[paper](https://arxiv.org/abs/2502.12110)] [[code](https://github.com/WujiangXu/A-mem)] 📖
- **`IJCAI 2025`** **AriGraph**: Learning Knowledge Graph World Models with Episodic Memory for LLM Agents. [[paper](https://arxiv.org/abs/2407.04363)] [[code](https://github.com/airi-institute/arigraph)]
- **`ICML 2025`** **From RAG to Memory**: Non-Parametric Continual Learning for Large Language Models. [[paper](https://arxiv.org/abs/2502.14802)] [[code](https://github.com/OSU-NLP-Group/HippoRAG)]
- **`Findings of NAACL 2025`** **KnowAgent**: Knowledge-Augmented Planning for LLM-Based Agents. [[paper](https://aclanthology.org/2025.findings-naacl.205/)] [[code](https://github.com/zjunlp/KnowAgent)] [[project](https://zjunlp.github.io/project/KnowAgent/)] 📖
- **`arXiv 2025`** **Mem0**: Building Production-Ready AI Agents with Scalable Long-Term Memory. [[paper](https://arxiv.org/abs/2504.19413)] [[code](https://github.com/mem0ai/mem0)] [[project](https://mem0.ai/research)]
- **`arXiv 2025`** **Zep**: A Temporal Knowledge Graph Architecture for Agent Memory. [[paper](https://arxiv.org/abs/2501.13956)] [[code](https://github.com/getzep/graphiti)]
- **`NeurIPS 2024`** **HippoRAG**: Neurobiologically Inspired Long-Term Memory for Large Language Models. [[paper](https://arxiv.org/abs/2405.14831)] [[code](https://github.com/circlemind-ai/fast-graphrag)]
- **`Findings of ACL 2024`** **ONSEP**: A Novel Online Neural-Symbolic Framework for Event Prediction Based on Large Language Model. [[paper](https://arxiv.org/abs/2408.07840)]
- **`VLDB Workshops 2024`** **OneEdit**: A Neural-Symbolic Collaboratively Knowledge Editing System. [[paper](https://arxiv.org/abs/2409.07497)] [[code](https://github.com/zjunlp/OneEdit)]
- **`arXiv 2024`** Combining Knowledge Graphs and Large Language Models. [[paper](https://arxiv.org/abs/2407.06564)] 📖
- **`arXiv 2024`** **From Local to Global**: A Graph RAG Approach to Query-Focused Summarization. [[paper](https://arxiv.org/abs/2404.16130)] 📖
- **`arXiv 2023`** **ChatDB**: Augmenting LLMs with Databases as Their Symbolic Memory. [[paper](https://arxiv.org/abs/2306.03901)]
- **`arXiv 2023`** **HtT**: Large Language Models can Learn Rules. [[paper](https://arxiv.org/abs/2310.07064)] [[code](https://github.com/google-deepmind/llms_can_learn_rules)]
- **`arXiv 2023`** **RET-LLM**: Towards a General Read-Write Memory for Large Language Models. [[paper](https://arxiv.org/abs/2305.14322)]
- **`EMNLP 2022`** **Towards Teachable Reasoning Systems**: Using a Dynamic Memory of User Feedback for Continual System Improvement. [[paper](https://arxiv.org/abs/2204.13074)]
- **`EMNLP 2021`** **BeliefBank**: Adding Memory to a Pre-Trained Language Model for a Systematic Notion of Belief. [[paper](https://arxiv.org/abs/2109.14723)]
- **`NAACL 2021`** **Facts as Experts**: Adaptable and Interpretable Neural Memory over Symbolic Knowledge. [[paper](https://arxiv.org/abs/2007.00849)]
- **`NeurIPS 2020`** **RAG**: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. [[paper](https://arxiv.org/abs/2005.11401)] 📖
- **`arXiv 2018`** Bridging the gap between programming languages and hardware weak memory models. [[paper](https://arxiv.org/abs/1807.07892)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-4-2"></a>

#### Working and State Memory

- **`AAAI 2026`** **Beyond Fact Retrieval**: Episodic Memory for RAG with Generative Semantic Workspaces. [[paper](https://arxiv.org/abs/2511.07587)] [[code](https://github.com/roychowdhuryresearch/gsw-memory)]
- **`ICML 2026`** **HGMEM**: Hypergraph-based Working Memory to Improve Multi-step RAG for Long-Context Complex Relational Modeling. [[paper](https://arxiv.org/abs/2512.23959)] [[code](https://github.com/Encyclomen/HGMem)] [[project](https://github.com/Encyclomen/HGMem)]
- **`Findings of ACL 2025`** **TReMu**: Towards Neuro-Symbolic Temporal Reasoning for LLM-Agents with Memory in Multi-Session Dialogues. [[paper](https://arxiv.org/abs/2502.01630)]
- **`AAAI 2024`** **Graph of Thoughts**: Solving Elaborate Problems with Large Language Models. [[paper](https://arxiv.org/abs/2308.09687)] [[code](https://github.com/spcl/graph-of-thoughts)] 📖
- **`EMNLP 2024`** Symbolic Working Memory Enhances Language Models for Complex Rule Application. [[paper](https://arxiv.org/abs/2408.13654)] [[code](https://github.com/SiyuanWangw/RuleApplication)] 📖
- **`arXiv 2023`** **MemGPT**: Towards LLMs as Operating Systems. [[paper](https://arxiv.org/abs/2310.08560)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-4-3"></a>

#### Reusable Artefacts and Skills

- **`ICML 2026`** **APE-Bench**: Evaluating Automated Proof Engineering for Formal Math Libraries. [[paper](https://arxiv.org/abs/2504.19110)] [[code](https://github.com/xinhjBrant/APE-Bench)] 📖
- **`COLM 2026`** **DreamProver**: Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent. [[paper](https://arxiv.org/abs/2604.26311)]
- **`COLM 2026`** Learning Reusable Program Transformations via LLM-Guided Rule Synthesis. [[paper](https://openreview.net/forum?id=Zmh7XeI4h2)]
- **`ICML 2026`** **Lifting Traces to Logic**: Programmatic Skill Induction with Neuro-Symbolic Learning for Long-Horizon Agentic Tasks. [[paper](https://arxiv.org/abs/2605.01293)] 📖
- **`NeurIPS 2026`** **NeSyKC**: Neurosymbolic Knowledge Compilation For Lifelong Learning Embodied Agents. [[paper](https://openreview.net/forum?id=0KyH3bbBjN)]
- **`Findings of EMNLP 2026`** **SkillDAG**: Self-Evolving Typed Skill Graphs for LLM Skill Selection at Scale. [[paper](https://arxiv.org/abs/2606.03056)]
- **`NeurIPS 2026`** **SkillGen**: Verified Inference-Time Agent Skill Synthesis. [[paper](https://arxiv.org/abs/2605.10999)]
- **`ICLR 2026`** **Transductive Visual Programming**: Evolving Tool Libraries from Experience for Spatial Reasoning. [[paper](https://arxiv.org/abs/2512.20934)] [[code](https://github.com/transductive-visualprogram/tvp)] [[project](https://transductive-visualprogram.github.io/)]
- **`ICML 2025`** **AWM**: Agent Workflow Memory. [[paper](https://arxiv.org/abs/2409.07429)] [[code](https://github.com/zorazrw/agent-workflow-memory)]
- **`JMLR 2025`** Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2. [[paper](https://arxiv.org/abs/2502.03544)] [[code](https://github.com/google-deepmind/alphageometry2)] 📖
- **`COLM 2025`** **ASI**: Inducing Programmatic Skills for Agentic Tasks. [[paper](https://arxiv.org/abs/2504.06821)] [[code](https://github.com/zorazrw/agent-skill-induction)]
- **`ACL 2025`** **ToolMaker**: LLM Agents Making Agent Tools. [[paper](https://arxiv.org/abs/2502.11705)] [[code](https://github.com/katherlab/toolmaker)]
- **`NeurIPS 2025`** **NeSyPr**: Neurosymbolic Proceduralization For Efficient Embodied Reasoning. [[paper](https://arxiv.org/abs/2510.19429)]
- **`ICRA 2025`** **Neuro-Symbolic Imitation Learning**: Discovering Symbolic Abstractions for Skill Learning. [[paper](https://arxiv.org/abs/2503.21406)]
- **`IJCAI 2025`** **Odyssey **: Empowering Minecraft Agents with Open-World Skills. [[paper](https://arxiv.org/abs/2407.15325)]
- **`NeurIPS 2025`** Skill-Driven Neurosymbolic State Abstractions. [[paper](https://doi.org/10.52202/085713-0358)]
- **`arXiv 2025`** **AlphaEvolve**: A coding agent for scientific and algorithmic discovery. [[paper](https://arxiv.org/abs/2506.13131)] 📖
- **`NeurIPS 2024`** **AutoManual**: Constructing Instruction Manuals by LLM Agents via Interactive Environmental Learning. [[paper](https://arxiv.org/abs/2405.16247)] [[code](https://github.com/minghchen/automanual)]
- **`ICLR 2024`** **CRAFT**: Customizing LLMs by Creating and Retrieving from Specialized Toolsets. [[paper](https://arxiv.org/abs/2309.17428)]
- **`ICLR 2024`** **GENOME**: GenerativE Neuro-symbOlic visual reasoning by growing and reusing ModulEs. [[paper](https://arxiv.org/abs/2311.04901)] [[code](https://github.com/umass-foundation-model/genome)]
- **`ICLR 2024`** **LATM**: Large Language Models as Tool Makers. [[paper](https://arxiv.org/abs/2305.17126)] [[code](https://github.com/ctlllll/llm-toolmaker)]
- **`ICLR 2024`** **LEGO-Prover**: Neural Theorem Proving with Growing Libraries. [[paper](https://arxiv.org/abs/2310.00656)] [[code](https://github.com/wiio12/LEGO-Prover)] 📖
- **`ICLR 2024`** **LILO**: Learning Interpretable Libraries by Compressing and Documenting Code. [[paper](https://arxiv.org/abs/2310.19791)] [[code](https://github.com/gabegrand/lilo)]
- **`ICML 2024`** **ReGAL**: Refactoring Programs to Discover Generalizable Abstractions. [[paper](https://arxiv.org/abs/2401.16467)] [[code](https://github.com/esteng/regal_program_learning)]
- **`NeurIPS 2024`** **RL-GPT**: Integrating Reinforcement Learning and Code-as-policy. [[paper](https://arxiv.org/abs/2402.19299)]
- **`ICML 2024`** **TroVE**: Inducing Verifiable and Efficient Toolboxes for Solving Programmatic Tasks. [[paper](https://arxiv.org/abs/2401.12869)] [[code](https://github.com/zorazrw/trove)]
- **`TMLR 2024`** **Voyager**: An Open-Ended Embodied Agent with Large Language Models. [[paper](https://arxiv.org/abs/2305.16291)] [[code](https://github.com/MineDojo/Voyager)]
- **`Findings of EMNLP 2023`** **CREATOR**: Tool Creation for Disentangling Abstract and Concrete Reasoning of Large Language Models. [[paper](https://arxiv.org/abs/2305.14318)] [[code](https://github.com/qiancheng0/creator)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-4-4"></a>

#### Symbolic World Models

- **`ICML 2026`** **Agent World Model**: Infinity Synthetic Environments for Agentic Reinforcement Learning. [[paper](https://arxiv.org/abs/2602.10090)] [[code](https://github.com/Snowflake-Labs/agent-world-model)] [[project](https://github.com/Snowflake-Labs/agent-world-model)]
- **`NeurIPS 2026`** **Agent2World**: Learning to Generate Symbolic World Models via Adaptive Multi-Agent Feedback. [[paper](https://arxiv.org/abs/2512.22336)]
- **`ICLR 2026`** Code World Models for General Game Playing. [[paper](https://arxiv.org/abs/2510.04542)]
- **`ICLR 2026`** **ExoPredicator**: Learning Abstract Models of Dynamic Worlds for Robot Planning. [[paper](https://arxiv.org/abs/2509.26255)]
- **`ICCC 2026`** **IVIE**: A Neuro-symbolic Approach to Incremental and Validated Generation of Interactive Fiction Worlds. [[paper](https://arxiv.org/abs/2606.13348)]
- **`ICLR 2026`** **One Life to Learn**: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration. [[paper](https://arxiv.org/abs/2510.12088)] [[project](https://onelife-worldmodel.github.io/)] 📖
- **`TMLR 2025`** Generating Symbolic World Models via Test-time Scaling of Large Language Models. [[paper](https://arxiv.org/abs/2502.04728)] [[code](https://github.com/VMLPDDL/VML_PDDL)] [[project](https://vmlpddl.github.io)]
- **`CoRL 2025`** LLM-Guided Probabilistic Program Induction for POMDP Model Estimation. [[paper](https://arxiv.org/abs/2505.02216)]
- **`ICML 2025`** Neurosymbolic World Models for Sequential Decision Making. [[paper](https://openreview.net/forum?id=qkeYxpB9w0)] 📖
- **`NeurIPS 2025`** **PoE-World**: Compositional World Modeling with Products of Programmatic Experts. [[paper](https://arxiv.org/abs/2505.10819)] [[code](https://github.com/topwasu/poe-world)] [[project](https://topwasu.github.io/poe-world)]
- **`ICLR 2025`** **VisualPredicator**: Learning Abstract World Models with Neuro-Symbolic Predicates for Robot Planning. [[paper](https://arxiv.org/abs/2410.23156)]
- **`NeurIPS 2025`** **WALL-E 2.0**: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents. [[paper](https://arxiv.org/abs/2504.15785)] [[code](https://github.com/elated-sawyer/WALL-E)]
- **`arXiv 2025`** **CWM**: An Open-Weights LLM for Research on Code Generation with World Models. [[paper](https://arxiv.org/abs/2510.02387)] [[code](https://github.com/facebookresearch/cwm)] [[project](https://ai.meta.com/research/publications/cwm-preparedness)]
- **`ICRA 2024`** **From Pixels to Predicates**: Learning Symbolic World Models via Pretrained Vision-Language Models. [[paper](https://arxiv.org/abs/2501.00296)] 📖
- **`NeurIPS 2024`** **WorldCoder, a Model-Based LLM Agent**: Building World Models by Writing Code and Interacting with the Environment. [[paper](https://arxiv.org/abs/2402.12275)]
- **`arXiv 2024`** Making Large Language Models into World Models with Precondition and Effect Knowledge. [[paper](https://arxiv.org/abs/2409.12278)]
- **`arXiv 2024`** **WALL-E**: World Alignment by Rule Learning Improves World Model-based LLM Agents. [[paper](https://arxiv.org/abs/2410.07484)]
- **`ACL 2023`** Learning Neuro-Symbolic World Models with Conversational Proprioception. [[paper](https://aclanthology.org/2023.acl-short.57/)] 📖
- **`AAMAS 2023`** Neuro-Symbolic World Models for Adapting to Open World Novelty. [[paper](https://arxiv.org/abs/2301.06294)] 📖
- **`arXiv 2023`** **From Word Models to World Models**: Translating from Natural Language to the Probabilistic Language of Thought. [[paper](https://arxiv.org/abs/2306.12672)] [[code](https://github.com/gabegrand/world-models)]
- **`IROS 2022`** Learning Neuro-Symbolic Relational Transition Models for Bilevel Planning. [[paper](https://arxiv.org/abs/2105.14074)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-5"></a>

### Pattern 5 · Learning-Time Integration

*Symbolic checkers shape the model's weights, either as rewards during training or by filtering and generating verified training data.*

<a id="sec-a-5-1"></a>

#### Learning with Symbolic Tools and Formal Environments

- **`COLM 2026`** **Agent0**: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning. [[paper](https://arxiv.org/abs/2511.16043)] [[code](https://github.com/aiming-lab/Agent0)]
- **`ICLR 2026`** **ARPO**: Agentic Reinforced Policy Optimization. [[paper](https://arxiv.org/abs/2507.19849)] [[code](https://github.com/dongguanting/ARPO)] [[project](https://github.com/dongguanting/ARPO)]
- **`AAAI 2026`** Enhancing Logical Consistency in Language Models through Neuro-Symbolic Feedback and Structured Reasoning. [[paper](https://openreview.net/forum?id=X2qOD7uQxl)]
- **`ICML 2026`** **GLARE**: Scalable Neuro-Symbolic Reward Shaping for LLM Agents via Group-Level Automata. [[paper](https://icml.cc/virtual/2026/poster/66450)] 📖
- **`ICLR 2026`** **LogicReward**: Incentivizing LLM Reasoning via Step-Wise Logical Supervision. [[paper](https://arxiv.org/abs/2512.18196)] 📖
- **`ICLR 2026`** **R1-Code-Interpreter**: LLMs Reason with Code via Supervised and Multi-stage Reinforcement Learning. [[paper](https://arxiv.org/abs/2505.21668)] [[code](https://github.com/yongchao98/R1-Code-Interpreter)] [[project](https://huggingface.co/yongchao98)]
- **`NeurIPS 2026`** **Reinforcement Learning with Verifiable Physics**: Post-training LLMs with Continuous Rewards. [[paper](https://arxiv.org/abs/2607.10474)]
- **`ICLR 2026`** **ReTool**: Reinforcement Learning for Strategic Tool Use in LLMs. [[paper](https://arxiv.org/abs/2504.11536)] [[code](https://github.com/ReTool-RL/ReTool)] [[project](https://retool-rl.github.io/)]
- **`NeurIPS 2026`** **Rewarding Novel Deductions**: Solver-guided Process Supervision for Logical Reasoning. [[paper](https://arxiv.org/abs/2609.34660)]
- **`ICLR 2026`** **RuleReasoner**: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling. [[paper](https://arxiv.org/abs/2506.08672)] 📖
- **`CVPR 2026`** Scaling Agentic Reinforcement Learning for Tool-Integrated Reasoning in VLMs. [[paper](https://arxiv.org/abs/2511.19773)] [[code](https://github.com/Lucanyc/VISTA-Gym)]
- **`ICLR 2026`** **SimpleTIR**: End-to-End Reinforcement Learning for Multi-Turn Tool-Integrated Reasoning. [[paper](https://arxiv.org/abs/2509.02479)] [[code](https://github.com/ltzheng/SimpleTIR)] [[project](https://simpletir.notion.site/report)]
- **`AAAI 2026`** **SOKRATES**: Distilling Symbolic Knowledge into Option-Level Reasoning via Solver-Guided Preference Optimization. [[paper](https://openreview.net/forum?id=r8ZP6wOfrB)]
- **`CVPR 2026`** **SpaceTools**: Tool-Augmented Spatial Reasoning via Double Interactive RL. [[paper](https://arxiv.org/abs/2512.04069)] [[code](https://github.com/spacetools/SpaceTools)] [[project](https://spacetools.github.io/)]
- **`TMLR 2026`** **VerlTool**: Towards Holistic Agentic Reinforcement Learning with Tool Use. [[paper](https://arxiv.org/abs/2509.01055)] [[code](https://github.com/TIGER-AI-Lab/verl-tool)]
- **`arXiv 2026`** **Pushing the Boundaries of Natural Reasoning**: Interleaved Bonus from Formal-Logic Verification. [[paper](https://arxiv.org/abs/2601.22642)]
- **`NeurIPS 2025`** **Absolute Zero**: Reinforced Self-play Reasoning with Zero Data. [[paper](https://arxiv.org/abs/2505.03335)] [[code](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner)] [[project](https://andrewzh112.github.io/absolute-zero-reasoner/)]
- **`ACL 2025`** **Agentic Reward Modeling**: Integrating Human Preferences with Verifiable Correctness Signals for Reliable Reward Systems. [[paper](https://arxiv.org/abs/2502.19328)] [[code](https://github.com/THU-KEG/Agentic-Reward-Modeling)]
- **`Nature 2025`** DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. [[paper](https://arxiv.org/abs/2501.12948)] [[code](https://github.com/deepseek-ai/deepseek-r1)]
- **`COLM 2025`** **FormaRL**: Enhancing Autoformalization with no Labeled Data. [[paper](https://arxiv.org/abs/2508.18914)]
- **`NeurIPS 2025 Datasets and Benchmarks 2025`** **IFBench**: Generalizing Verifiable Instruction Following. [[paper](https://arxiv.org/abs/2507.02833)]
- **`ICLR 2025`** Logically Consistent Language Models via Neuro-Symbolic Integration. [[paper](https://arxiv.org/abs/2409.13724)] [[code](https://github.com/ddidacus/loco-llm)]
- **`CIKM 2025`** **On Verifiable Legal Reasoning**: A Multi-Agent Framework with Formalized Knowledge Representations. [[paper](https://arxiv.org/abs/2509.00710)]
- **`ICML 2025`** **RLEF**: Grounding Code LLMs in Execution Feedback with Reinforcement Learning. [[paper](https://arxiv.org/abs/2410.02089)]
- **`ECAI 2025`** **RLSF**: Fine-tuning LLMs via Symbolic Feedback. [[paper](https://arxiv.org/abs/2405.16661)] [[code](https://github.com/HLR/NeSyCoCo)] 📖
- **`ICLR 2025`** **SPaR**: Self-Play with Tree-Search Refinement to Improve Instruction-Following in Large Language Models. [[paper](https://arxiv.org/abs/2412.11605)] [[code](https://github.com/thu-coai/SPaR)]
- **`EMNLP 2025`** **START**: Self-taught Reasoner with Tools. [[paper](https://arxiv.org/abs/2503.04625)]
- **`AI Open 2025`** Symbolic Learning Enables Self-Evolving Agents. [[paper](https://arxiv.org/abs/2406.18532)] [[code](https://github.com/aiwaves-cn/agents)]
- **`NeurIPS 2025`** **ToolRL**: Reward is All Tool Learning Needs. [[paper](https://arxiv.org/abs/2504.13958)] [[code](https://github.com/qiancheng0/ToolRL)]
- **`COLM 2025`** **TÜLU 3**: Pushing Frontiers in Open Language Model Post-Training. [[paper](https://arxiv.org/abs/2411.15124)]
- **`arXiv 2025`** **Agent RL Scaling Law**: Agent RL with Spontaneous Code Execution for Mathematical Problem Solving. [[paper](https://arxiv.org/abs/2505.07773)]
- **`arXiv 2025`** **ARTIST**: Agentic Reasoning and Tool Integration for LLMs via Reinforcement Learning. [[paper](https://arxiv.org/abs/2505.01441)] [[project](https://www.microsoft.com/en-us/research/people/akshayn/unlocking-agentic-reasoning-in-llms/)]
- **`arXiv 2025`** **Logic-RL**: Unleashing LLM Reasoning with Rule-Based Reinforcement Learning. [[paper](https://arxiv.org/abs/2502.14768)] [[code](https://github.com/Unakar/Logic-RL)] 📖
- **`arXiv 2025`** **Reasoning Core**: A Scalable RL Environment for LLM Symbolic Reasoning. [[paper](https://arxiv.org/abs/2509.18083)] [[code](https://github.com/sileod/reasoning_core)] [[project](https://github.com/sileod/reasoning_core)]
- **`arXiv 2025`** **rStar2-Agent**: Agentic Reasoning Technical Report. [[paper](https://arxiv.org/abs/2508.20722)] [[code](https://github.com/microsoft/rStar)]
- **`arXiv 2025`** **Seed-Prover 1.5**: Mastering Undergraduate-Level Theorem Proving via Learning from Experience. [[paper](https://arxiv.org/abs/2512.17260)] [[code](https://github.com/ByteDance-Seed/Seed-Prover)] 📖
- **`arXiv 2025`** **Tool-Star**: Empowering LLM-Brained Multi-Tool Reasoner via Reinforcement Learning. [[paper](https://arxiv.org/abs/2505.16410)] [[code](https://github.com/dongguanting/Tool-Star)] [[project](https://github.com/dongguanting/Tool-Star/)]
- **`arXiv 2025`** **ToRL**: Scaling Tool-Integrated RL. [[paper](https://arxiv.org/abs/2503.23383)] [[code](https://github.com/gair-nlp/torl)]
- **`Symmetry 2024`** **FGeo-DRL**: Deductive Reasoning for Geometric Problems through Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/2402.09051)] [[code](https://github.com/PersonNoName/FGeoDRL)]
- **`NeurIPS 2024`** **Minimo**: Learning Formal Mathematics From Intrinsic Motivation. [[paper](https://arxiv.org/abs/2407.00695)]
- **`NeurIPS 2024`** **ReST-MCTS***: LLM Self-Training via Process Reward Guided Tree Search. [[paper](https://arxiv.org/abs/2406.03816)]
- **`NeurIPS 2024`** Rule Based Rewards for Language Model Safety. [[paper](https://doi.org/10.52202/079017-3457)]
- **`ACL 2024`** **StepCoder**: Improve Code Generation with Reinforcement Learning from Compiler Feedback. [[paper](https://arxiv.org/abs/2402.01391)] [[code](https://github.com/ablustrund/apps_plus)]
- **`arXiv 2024`** Formal Theorem Proving by Rewarding LLMs to Decompose Proofs Hierarchically. [[paper](https://arxiv.org/abs/2411.01829)]
- **`arXiv 2024`** **InternLM-Math**: Open Math Large Language Models Toward Verifiable Reasoning. [[paper](https://arxiv.org/abs/2402.06332)]
- **`TMLR 2023`** **PPOCoder**: Execution-based Code Generation using Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/2301.13816)] [[code](https://github.com/reddy-lab-code-research/PPOCoder)]
- **`Findings of ACL 2023`** **GeoDRL**: A Self-Learning Framework for Geometry Problem Solving using Reinforcement Learning in Deductive Reasoning. [[paper](https://aclanthology.org/2023.findings-acl.850/)]
- **`NeurIPS 2022`** **CodeRL**: Mastering Code Generation through Pretrained Models and Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/2207.01780)] [[code](https://github.com/salesforce/CodeRL)] 📖
- **`Machine Learning 2022`** **Detect, Understand, Act**: A Neuro-symbolic Hierarchical Reinforcement Learning Framework. [[paper](https://doi.org/10.1007/s10994-022-06142-7)]
- **`AAAI 2021`** A Deep Reinforcement Learning based Approach to Learning Transferable Proof Guidance Strategies. [[paper](https://arxiv.org/abs/1911.02065)]
- **`ICLP 2020`** Deep Reinforcement Learning for Synthesizing Functions in Higher-Order Logic. [[paper](https://arxiv.org/abs/1910.11797)]
- **`IJCAI 2019`** Transfer of Temporal Logic Formulas in Reinforcement Learning. [[paper](https://doi.org/10.24963/ijcai.2019/557)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-a-5-2"></a>

#### Verified Symbolic Data and Self-Training

- **`IEICE Transactions on Information and Systems 2026`** Advanced Weakly-Supervised Formula Exploration for Neuro-Symbolic Mathematical Reasoning. [[paper](https://arxiv.org/abs/2502.00629)]
- **`NeurIPS 2026 Evaluations and Datasets 2026`** **AuxGeoAgent**: Synthesizing Challenging Geometry Proving Data via Planning and Symbolic Deduction. [[paper](https://openreview.net/forum?id=YmbnV69f9P)]
- **`Applied Intelligence 2026`** **CMCTS**: A Constrained Monte Carlo Tree Search framework for mathematical reasoning in large language model. [[paper](https://arxiv.org/abs/2502.11169)]
- **`ICLR 2026`** **Goedel-Prover-V2**: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction. [[paper](https://arxiv.org/abs/2508.03613)] [[code](https://github.com/Goedel-LM/Goedel-Prover-V2)] [[project](https://blog.goedel-prover.com)] 📖
- **`ICML 2026`** **Scaling the Scaling Logic**: Agentic Meta-Synthesis of Logic Reasoning. [[paper](https://arxiv.org/abs/2602.13218)] [[code](https://github.com/AdAstraAbyssoque/Scaling-the-Scaling-Logic)]
- **`AAAI 2026`** **Step Back to Leap Forward**: Self-Backtracking for Boosting Reasoning of Language Models. [[paper](https://arxiv.org/abs/2502.04404)] [[code](https://github.com/LAMDASZ-ML/Self-Backtracking)]
- **`NeurIPS 2025`** Bootstrapping Hierarchical Autoregressive Formal Reasoner with Chain-of-Proxy-Autoformalization. [[paper](https://doi.org/10.52202/085713-0683)] [[code](https://github.com/Purewhite2019/har_copa_main)]
- **`EMNLP 2025`** Code Execution as Grounded Supervision for LLM Reasoning. [[paper](https://arxiv.org/abs/2506.10343)]
- **`NeurIPS 2025`** Counterfactual Evolution of Multimodal Datasets via Visual Programming. [[paper](https://doi.org/10.52202/085713-2739)]
- **`ICLR 2025`** **Dualformer**: Controllable Fast and Slow Thinking by Learning with Randomized Reasoning Traces. [[paper](https://arxiv.org/abs/2410.09918)] [[code](https://github.com/facebookresearch/searchformer)]
- **`EMNLP 2025`** Enhancing Logical Reasoning in Language Models via Symbolically-Guided Monte Carlo Process Supervision. [[paper](https://arxiv.org/abs/2505.20415)] [[code](https://github.com/Xingwei-Tan/Symbolic-Guided_MC)]
- **`Findings of ACL 2025`** **KodCode**: A Diverse, Challenging, and Verifiable Synthetic Dataset for Coding. [[paper](https://arxiv.org/abs/2503.02951)] [[code](https://github.com/KodCode-AI/kodcode)] [[project](https://kodcode-ai.github.io/)]
- **`ACL 2025`** **LogicPro**: Improving Complex Logical Reasoning via Program-Guided Learning. [[paper](https://arxiv.org/abs/2409.12929)] [[code](https://github.com/jiangjin1999/LogicPro)]
- **`NeurIPS 2025`** **LogicTree**: Improving Complex Reasoning of LLMs via Instantiated Multi-step Synthetic Logical Data. [[paper](https://doi.org/10.52202/085713-3802)]
- **`NeurIPS 2025`** **Mulberry**: Empowering MLLM with o1-like Reasoning and Reflection via Collective Monte Carlo Tree Search. [[paper](https://arxiv.org/abs/2412.18319)] [[code](https://github.com/HJYao00/Mulberry)]
- **`AAAI 2025`** **Neural-Symbolic Collaborative Distillation**: Advancing Small Language Models for Complex Reasoning Tasks. [[paper](https://arxiv.org/abs/2409.13203)] [[code](https://github.com/xnhyacinth/nesycd)]
- **`ICLR 2025`** Proving Olympiad Inequalities by Synergizing LLMs and Symbolic Reasoning. [[paper](https://arxiv.org/abs/2502.13834)] [[code](https://github.com/Lizn-zn/NeqLIPS)] 📖
- **`NeurIPS 2025`** **rStar-Coder**: Scaling Competitive Code Reasoning with a Large-Scale Verified Dataset. [[paper](https://arxiv.org/abs/2505.21297)]
- **`ICML 2025`** **rStar-Math**: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking. [[paper](https://arxiv.org/abs/2501.04519)] [[code](https://github.com/microsoft/rStar)]
- **`ICML 2025`** **STP**: Self-play LLM Theorem Provers with Iterative Conjecturing and Proving. [[paper](https://arxiv.org/abs/2502.00212)] [[code](https://github.com/kfdong/STP)]
- **`ACL 2025`** **TP-as-a-Judge**: Theorem Prover as a Judge for Synthetic Data Generation. [[paper](https://aclanthology.org/2025.acl-long.1448/)] 📖
- **`NeurIPS 2025`** **VeriThoughts**: Enabling Automated Verilog Code Generation using Reasoning and Formal Verification. [[paper](https://arxiv.org/abs/2505.20302)] [[code](https://github.com/wilyub/verithoughts)]
- **`arXiv 2025`** Can Large Language Models Learn Formal Logic? A Data-Driven Training and Evaluation Framework. [[paper](https://arxiv.org/abs/2504.20213)]
- **`arXiv 2025`** **DeepSeek-Prover-V2**: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition. [[paper](https://arxiv.org/abs/2504.21801)] [[code](https://github.com/deepseek-ai/DeepSeek-Prover-V2)] 📖
- **`arXiv 2025`** Enhancing Reasoning through Process Supervision with Monte Carlo Tree Search. [[paper](https://arxiv.org/abs/2501.01478)]
- **`arXiv 2025`** **LawGPT**: Knowledge-Guided Data Generation and Its Application to Legal LLM. [[paper](https://arxiv.org/abs/2502.06572)] [[code](https://github.com/LAMDASZ-ML/Knowledge-Guide-Data-Generation)]
- **`arXiv 2025`** **LeanConjecturer**: Automatic Generation of Mathematical Conjectures for Theorem Proving. [[paper](https://arxiv.org/abs/2506.22005)]
- **`arXiv 2025`** LLM-based Automated Theorem Proving Hinges on Scalable Synthetic Data Generation. [[paper](https://arxiv.org/abs/2505.12031)]
- **`NAACL 2024`** A Symbolic Framework for Evaluating Mathematical Reasoning and Generalisation with Transformers. [[paper](https://arxiv.org/abs/2305.12563)] [[code](https://github.com/jmeadows17/transformers-for-calculus)]
- **`ACL 2024`** Abstract Meaning Representation-Based Logic-Driven Data Augmentation for Logical Reasoning. [[paper](https://arxiv.org/abs/2305.12599)] [[code](https://github.com/Strong-AI-Lab/Logical-Equivalence-driven-AMR-Data-Augmentation-for-Representation-Learning)]
- **`NeurIPS 2024`** **AlphaMath Almost Zero**: process Supervision without process. [[paper](https://arxiv.org/abs/2405.03553)] [[code](https://github.com/MARIO-Math-Reasoning/Super_MARIO)]
- **`ICML 2024`** Alphazero-like Tree-Search can Guide Large Language Model Decoding and Training. [[paper](https://arxiv.org/abs/2309.17179)]
- **`TMLR 2024`** **Beyond Human Data**: Scaling Self-Training for Problem-Solving with Language Models. [[paper](https://arxiv.org/abs/2312.06585)]
- **`NeurIPS 2024`** **FLDx2**: Enhancing Reasoning Capabilities of LLMs via Principled Synthetic Logic Corpus. [[paper](https://arxiv.org/abs/2411.12498)]
- **`EMNLP 2024`** Evidence-Focused Fact Summarization for Knowledge-Augmented Zero-Shot Question Answering. [[paper](https://arxiv.org/abs/2403.02966)]
- **`Findings of ACL 2024`** **MARIO**: MAth Reasoning with code Interpreter Output - A Reproducible Pipeline. [[paper](https://arxiv.org/abs/2401.08190)] [[code](https://github.com/mario-math-reasoning/mario)]
- **`ICLR 2024`** **Mastering Symbolic Operations**: Augmenting Language Models with Compiled Neural Networks. [[paper](https://arxiv.org/abs/2304.01665)] [[code](https://github.com/wengsyx/Neural-Comprehension)]
- **`ACL 2024`** **Math-Shepherd**: Verify and Reinforce LLMs Step-by-step without Human Annotations. [[paper](https://arxiv.org/abs/2312.08935)]
- **`ICLR 2024`** **MathCoder**: Seamless Code Integration in LLMs for Enhanced Mathematical Reasoning. [[paper](https://arxiv.org/abs/2310.03731)]
- **`ICLR 2024`** **MUSTARD**: Mastering Uniform Synthesis of Theorem and Proof Data. [[paper](https://arxiv.org/abs/2402.08957)] [[code](https://github.com/eleanor-h/mustard)]
- **`NeurIPS 2024`** Neuro-Symbolic Data Generation for Math Reasoning. [[paper](https://arxiv.org/abs/2412.04857)]
- **`ICML 2024`** **NExT**: Teaching Large Language Models to Reason about Code Execution. [[paper](https://arxiv.org/abs/2404.14662)]
- **`NeurIPS 2024`** **OpenMathInstruct-1**: A 1.8 Million Math Instruction Tuning Dataset. [[paper](https://arxiv.org/abs/2402.10176)] [[code](https://github.com/kipok/nemo-skills)]
- **`NAACL 2024`** **PaD**: Program-aided Distillation Can Teach Small Models Reasoning Better than Chain-of-thought Fine-tuning. [[paper](https://arxiv.org/abs/2305.13888)] [[code](https://github.com/xuekai-zhu/pad)]
- **`NeurIPS 2024`** Proving Olympiad Algebraic Inequalities without Human Demonstrations. [[paper](https://arxiv.org/abs/2406.14219)]
- **`CVPR 2024`** Self-Training Large Language Models for Improved Visual Program Synthesis With Visual Reinforcement. [[paper](https://arxiv.org/abs/2404.04627)]
- **`CVPR 2024`** **Synthesize Step-by-Step**: Tools, Templates and LLMs as Data Generators for Reasoning-Based Chart VQA. [[paper](https://arxiv.org/abs/2403.16385)] [[project](https://bhavanj.github.io/projects/synthesize-step-by-step/)]
- **`CVPR 2024`** **Visual Program Distillation**: Distilling Tools and Programmatic Reasoning into Vision-Language Models. [[paper](https://arxiv.org/abs/2312.03052)]
- **`arXiv 2024`** **AlphaIntegrator**: Transformer Action Search for Symbolic Integration Proofs. [[paper](https://arxiv.org/abs/2410.02666)]
- **`arXiv 2024`** **Deductive Beam Search**: Decoding Deducible Rationale for Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2401.17686)] [[code](https://github.com/OSU-NLP-Group/Deductive-Beam-Search)]
- **`arXiv 2024`** **DeepSeek-Prover**: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data. [[paper](https://arxiv.org/abs/2405.14333)]
- **`arXiv 2024`** Improve Mathematical Reasoning in Language Models by Automated Process Supervision. [[paper](https://arxiv.org/abs/2406.06592)]
- **`arXiv 2024`** **Marco-o1**: Towards Open Reasoning Models for Open-Ended Solutions. [[paper](https://arxiv.org/abs/2411.14405)] [[code](https://github.com/AIDC-AI/Marco-o1)]
- **`arXiv 2024`** **MindStar**: Enhancing Math Reasoning in Pre-trained LLMs at Inference Time. [[paper](https://arxiv.org/abs/2405.16265)]
- **`arXiv 2024`** Monte Carlo Tree Search Boosts Reasoning via Iterative Preference Learning. [[paper](https://arxiv.org/abs/2405.00451)] [[code](https://github.com/YuxiXie/MCTS-DPO)]
- **`arXiv 2024`** **SKIntern**: Internalizing Symbolic Knowledge for Distilling Better CoT Capabilities into Small Language Models. [[paper](https://arxiv.org/abs/2409.13183)] [[code](https://github.com/Xnhyacinth/SKIntern)]
- **`arXiv 2024`** **Stream of Search (SoS)**: Learning to Search in Language. [[paper](https://arxiv.org/abs/2404.03683)] [[code](https://github.com/kanishkg/stream-of-search)]
- **`ACL 2023`** **I2D2**: Inductive Knowledge Distillation with NeuroLogic and Self-Imitation. [[paper](https://aclanthology.org/2023.acl-long.535/)]
- **`NeurIPS 2023`** Knowledge-Augmented Reasoning Distillation for Small Language Models in Knowledge-Intensive Tasks. [[paper](https://arxiv.org/abs/2305.18395)]
- **`NeurIPS 2023`** Localized Symbolic Knowledge Distillation for Visual Commonsense Models. [[paper](https://arxiv.org/abs/2312.04837)]
- **`NeurIPS 2023`** Self-Evaluation Guided Beam Search for Reasoning. [[paper](https://arxiv.org/abs/2305.00633)]
- **`NeurIPS 2023`** **Tree of Thoughts**: Deliberate Problem Solving with Large Language Models. [[paper](https://arxiv.org/abs/2305.10601)] [[code](https://github.com/princeton-nlp/tree-of-thought-llm)]
- **`Findings of ACL 2022`** **AMR-DA**: Data Augmentation by Abstract Meaning Representation. [[paper](https://aclanthology.org/2022.findings-acl.244/)] [[code](https://github.com/zzshou/amr-data-augmentation)]
- **`NeurIPS 2022`** Chain of Thought Imitation with Procedure Cloning. [[paper](https://arxiv.org/abs/2205.10816)] [[code](https://github.com/google-research/google-research)]
- **`arXiv 2022`** **Plansformer**: Generating Symbolic Plans using Transformers. [[paper](https://arxiv.org/abs/2212.08681)]
- **`arXiv 2021`** Distilling Wikipedia mathematical knowledge into neural network models. [[paper](https://arxiv.org/abs/2104.05930)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-t"></a>

---

## <img src="assets/nav/icon-t.png" height="30" align="top" alt=""> Tasks, Datasets and Benchmarks

> Where neuro-symbolic systems are measured. For each benchmark we note the symbolic form it uses or supports.

<a id="sec-t-1"></a>

### Logical Inference and Consistency

| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FOLLIE** | arXiv 2026 | French NLI with compositional NL-to-FOL mappings for automated reasoning | First-order logic | 19,983 inference records | [paper](https://arxiv.org/abs/2611.02129) |
| **HyperLogic** | arXiv 2026 | Forward-authored Chinese logic problems with answers derived by executing formalisations | Executable formalisations |  | [paper](https://arxiv.org/abs/2605.19597) |
| **JustLogic** | TMLR 2026 | Synthetic deductive arguments independent of prior knowledge | Propositional logic argument forms |  | [paper](https://arxiv.org/abs/2501.14851) [code](https://github.com/michaelchen-lab/JustLogic) |
| **LogicGraph** | EMNLP 2026 | Multi-path logical reasoning; problems generated and verified neuro-symbolically | First-order logic (solver-verified derivation graphs) |  | [paper](https://aclanthology.org/2026.emnlp-main.693/) |
| **MultiZebraLogic** | RESOURCEFUL Workshop @ LREC 2026 | Multilingual zebra (logic grid) puzzles in nine languages | Constraint satisfaction |  | [paper](https://arxiv.org/abs/2511.03553) |
| **NARS-FOL** | arXiv 2026 | NL reasoning problems translated to executable FOL and Narsese | First-order logic / Narsese |  | [paper](https://arxiv.org/abs/2604.18873) |
| **Pencil Puzzle Bench** | arXiv 2026 | Pencil puzzles with deterministic step-level verification | Constraint satisfaction | 300 puzzles (from 62,231) | [paper](https://arxiv.org/abs/2603.02119) |
| **QMFOL** | arXiv 2026 | Controllable deductive test generation via quantifiable monadic FOL | Monadic first-order logic |  | [paper](https://arxiv.org/abs/2606.20227) |
| **VisuLogic** | ICLR 2026 | Vision-centric logical reasoning | Implicit |  | [paper](https://arxiv.org/abs/2504.15279) |
| **ARC-AGI-2** | arXiv 2025 | Harder ARC tasks requiring compositional rule induction | Implicit programs |  | [paper](https://arxiv.org/abs/2505.11831) [code](https://github.com/arcprize/ARC-AGI-2) [project](https://arcprize.org) |
| **Enigmata** | NeurIPS 2025 | 36 puzzle tasks with generators and rule-based verifiers for RLVR | Puzzle rules + programmatic verifiers |  | [paper](https://arxiv.org/abs/2505.19914) [code](https://github.com/BytedTsinghua-SIA/Enigmata) |
| **K&K** | IJCNLP-AACL 2025 | Knights-and-Knaves puzzles; memorisation vs reasoning | Propositional logic (SAT) |  | [paper](https://arxiv.org/abs/2410.23123) [code](https://github.com/AlphaPav/mem-kk-logic) |
| **KANDY** | Machine Learning 2025 | Incremental NeSy learning on Kandinsky-pattern curricula | Symbolic rules over shapes/colours |  | [paper](https://arxiv.org/abs/2402.17431) |
| **LogicGame** | Findings ACL 2025 | Rule-based games with verifiable execution trajectories | Game rules / state transitions |  | [paper](https://aclanthology.org/2025.findings-acl.77/) |
| **LTLZinc** | arXiv 2025 | Neuro-symbolic temporal reasoning and continual learning over image sequences | Linear temporal logic + MiniZinc constraints |  | [paper](https://arxiv.org/abs/2507.17482) |
| **MathSticks** | arXiv 2025 | Matchstick-equation correction (visual symbolic compositional reasoning) | Arithmetic equations under move rules |  | [paper](https://arxiv.org/abs/2510.00483) [code](https://github.com/Yuheng2000/MathSticks) |
| **MME-Reasoning** | arXiv 2025 | Inductive, deductive and abductive reasoning in MLLMs | Implicit |  | [paper](https://arxiv.org/abs/2505.21327) |
| **MuSLR** | NeurIPS 2025 | Multimodal reasoning that requires formal logic rules over image+text | Propositional / FOL / NM logic |  | [paper](https://arxiv.org/abs/2509.25851) |
| **ProverQA** | ICLR 2025 | Prover-generated FOL reasoning problems at three difficulty levels | First-order logic (Prover9) | 1,500 test | [paper](https://arxiv.org/abs/2502.06563) [code](https://github.com/opendatalab/ProverGen) |
| **Reasoning Gym** | NeurIPS 2025 | 100+ procedural reasoning environments (algebra, logic, games, graphs) | Procedural generators + verifiers |  | [paper](https://arxiv.org/abs/2505.24760) [code](https://github.com/open-thought/reasoning-gym) |
| **RuleArena** | ACL 2025 | Apply real-world rule sets (airline fees, NBA, tax) | Executable rule programs |  | [paper](https://aclanthology.org/2025.acl-long.27/) [code](https://github.com/SkyRiver-2000/RuleArena) |
| **SATBench** | EMNLP 2025 | Logic puzzles generated from SAT formulas | CNF / SAT | 2,100 puzzles | [paper](https://aclanthology.org/2025.emnlp-main.1716/) [code](https://github.com/Anjiang-Wei/SATBench) |
| **Sudoku-Bench** | arXiv 2025 | Unconventional Sudoku variants for multi-step logical reasoning | Constraint satisfaction |  | [paper](https://arxiv.org/abs/2505.16135) |
| **SynLogic** | NeurIPS 2025 | 35 logical task generators with verifiers | Rule-based verifiers |  | [paper](https://arxiv.org/abs/2505.19641) |
| **TimeLogic** | arXiv 2025 | Temporal-logic questions over video events | Temporal logic |  | [paper](https://arxiv.org/abs/2501.07214) |
| **ZebraLogic** | ICML 2025 | Logic grid puzzles of controllable complexity | Constraint satisfaction problems | 1,000 puzzles | [paper](https://arxiv.org/abs/2502.01100) [code](https://github.com/WildEval/ZeroEval) |
| **DEER** | EACL 2024 | Induce natural-language rules from facts | NL rules (if-then) |  | [paper](https://aclanthology.org/2024.eacl-long.13/) |
| **FOLIO** | EMNLP 2024 | Expert-written NL premises/conclusions with FOL annotations; NL-FOL translation | First-order logic (Prover9-verified) | 1,430 examples | [paper](https://aclanthology.org/2024.emnlp-main.1229/) [code](https://github.com/Yale-LILY/FOLIO) |
| **LogicAsker** | EMNLP 2024 | Atomic-skill test cases generated from propositional and predicate logic rules | Propositional / predicate logic |  | [paper](https://aclanthology.org/2024.emnlp-main.128/) [code](https://github.com/yxwan123/LogicAsker) |
| **LogicBench** | ACL 2024 | 25 inference patterns across propositional, first-order and non-monotonic logic | Propositional / FOL / NM logic |  | [paper](https://aclanthology.org/2024.acl-long.739/) [code](https://github.com/Mihir3009/LogicBench) |
| **LogicVista** | arXiv 2024 | Visual logical reasoning (spatial, deductive, inductive, numeric) | Implicit |  | [paper](https://arxiv.org/abs/2407.04973) [code](https://github.com/Yijia-Xiao/LogicVista) |
| **MALLS** | ACL 2024 | NL-FOL sentence pairs for translation (LogicLLaMA) | First-order logic | 34k pairs | [paper](https://aclanthology.org/2024.acl-long.375/) [code](https://github.com/gblackout/LogicLLaMA) |
| **Multi-LogiEval** | EMNLP 2024 | Multi-step (depth 1-5) inference rule combinations | Propositional / FOL / NM logic |  | [paper](https://aclanthology.org/2024.emnlp-main.1160/) [code](https://github.com/Mihir3009/Multi-LogiEval) |
| **P-FOLIO** | Findings EMNLP 2024 | Human-written FOL reasoning chains for FOLIO stories | FOL inference rules per step |  | [paper](https://aclanthology.org/2024.findings-emnlp.966/) |
| **rsbench** | NeurIPS 2024 | Measure reasoning shortcuts / concept quality in NeSy models | Propositional knowledge (e.g. MNIST-addition, traffic rules) |  | [paper](https://arxiv.org/abs/2406.10368) [code](https://github.com/unitn-sml/rsbench-code) [project](https://unitn-sml.github.io/rsbench) |
| **ULogic** | ACL 2024 | Inferential rule base for stress-testing rule reasoning | Symbolic if-then rules (compositional) |  | [paper](https://aclanthology.org/2024.acl-long.406/) [code](https://github.com/SiyuanWangw/ULogic) |
| **Unigram-FOL** | EMNLP 2024 | Synthetic FOL reasoning problems from context-sensitive declarative grammars | First-order logic (Vampire-verified) |  | [paper](https://aclanthology.org/2024.emnlp-main.301/) |
| **BoardgameQA** | NeurIPS 2023 | Defeasible reasoning with conflicting rules and preferences | Defeasible logic theories |  | [paper](https://arxiv.org/abs/2306.07934) |
| **FLD** | ICML 2023 | Synthetic deduction corpus from formal logic theory | First-order predicate logic (natural deduction) |  | [paper](https://arxiv.org/abs/2308.07336) [code](https://github.com/hitachi-nlp/FLD) |
| **LogiEval** | arXiv 2023 | Aggregated logical MRC/NLI evaluation suite | Implicit |  | [paper](https://arxiv.org/abs/2304.03439) [code](https://github.com/csitfun/LogiEval) |
| **LogiGLUE** | arXiv 2023 | Suite of 24 deductive/abductive/inductive datasets | Mixed |  | [paper](https://arxiv.org/abs/2310.00836) |
| **PrOntoQA** | ICLR 2023 | Synthetic deductive QA with ontologies; proof-step analysis | First-order logic (ontology rules, modus ponens) |  | [paper](https://arxiv.org/abs/2210.01240) [code](https://github.com/asaparov/prontoqa) |
| **PrOntoQA-OOD** | NeurIPS 2023 | OOD deduction rules (and/or intro/elim, proof by contradiction) | Natural deduction |  | [paper](https://arxiv.org/abs/2305.15269) [code](https://github.com/asaparov/prontoqa) |
| **AR-LSAT** | IEEE/ACM TASLP 2022 | LSAT analytical reasoning (constraint puzzles) | Constraint satisfaction (used with Z3 in Logic-LM) |  | [paper](https://arxiv.org/abs/2108.00648) [code](https://github.com/zhongwanjun/AR-LSAT) |
| **RobustLR** | EMNLP 2022 | Robustness to logical edits (negation, conjunction, contrapositive) | Propositional logic rule bases |  | [paper](https://aclanthology.org/2022.emnlp-main.653/) [code](https://github.com/INK-USC/RobustLR) |
| **EntailmentBank** | EMNLP 2021 | Generate multi-step entailment trees explaining science answers | Entailment trees | 1,840 trees | [paper](https://aclanthology.org/2021.emnlp-main.585/) [code](https://github.com/allenai/entailment_bank) [project](https://allenai.org/data/entailmentbank) |
| **LogicNLI** | EMNLP 2021 | FOL-based NLI with proof diagnosis | First-order logic |  | [paper](https://aclanthology.org/2021.emnlp-main.303/) [code](https://github.com/omnilabNLP/LogicNLI) |
| **ProofWriter** | Findings ACL 2021 | Deduction with proof generation, implication enumeration, abduction | Logic programs with closed/open-world proofs |  | [paper](https://aclanthology.org/2021.findings-acl.317/) [project](https://allenai.org/data/proofwriter) |
| **LogiQA** | IJCAI 2020 | Multiple-choice logical reading comprehension (civil-service exams) | Implicit (categorical, conditional, disjunctive reasoning types) | 8,678 QA | [paper](https://arxiv.org/abs/2007.08124) [code](https://github.com/lgw863/LogiQA-dataset) |
| **ReClor** | ICLR 2020 | Multiple-choice logical reading comprehension (GMAT/LSAT) | Implicit argument structure | 6,138 QA | [paper](https://arxiv.org/abs/2002.04326) [code](https://github.com/yuweihao/reclor) [project](https://whyu.me/reclor/) |
| **RuleTaker** | IJCAI 2020 | Deductive QA over synthetic NL rule bases (depth 0-5) | Logic programs (Datalog-style rules) rendered in NL | ~500k questions | [paper](https://arxiv.org/abs/2002.05867) [code](https://allenai.org/data/ruletaker) |
| **ARC** | arXiv 2019 | Abstraction and Reasoning Corpus: few-shot grid transformation induction | Implicit programs (DSL-solvable grids) | 800 tasks (public) | [paper](https://arxiv.org/abs/1911.01547) [code](https://github.com/fchollet/ARC-AGI) [project](https://arcprize.org) |
| **CLUTRR** | EMNLP 2019 | Kinship relation inference from stories (systematic generalisation) | Horn rules over kinship relations / graph paths |  | [paper](https://aclanthology.org/D19-1458/) [code](https://github.com/facebookresearch/clutrr) |
| **MetaQA** | AAAI 2018 | Multi-hop KGQA over a movie KG | KG paths | 400k questions | [paper](https://arxiv.org/abs/1709.04071) [code](https://github.com/yuyuz/MetaQA) |

<details><summary>Methods and analyses evaluated on these tasks</summary>

- **`AAAI 2026`** Do LLMs Really Struggle at NL-FOL Translation? Revealing their Strengths via a Novel Benchmarking Strategy. [[paper](https://arxiv.org/abs/2511.11816)]
- **`ICLR 2026`** **MAD-Logic**: Multi-Agent Debate Enhances Symbolic Translation and Reasoning. [[paper](https://openreview.net/forum?id=3pkSTLDiHo)] 📖
- **`ICML 2026`** **MultiHal**: Multilingual Dataset for Knowledge-Graph Grounded Evaluation of LLM Hallucinations. [[paper](https://arxiv.org/abs/2505.14101)] [[code](https://github.com/ernlavr/multihal)]
- **`Journal of Web Semantics 2026`** **OntoURL**: A Benchmark for Evaluating Large Language Models on Symbolic Ontological Understanding, Reasoning and Learning. [[paper](https://arxiv.org/abs/2505.11031)]
- **`ICML 2026`** Open-World LLM Logical Reasoning. [[paper](https://openreview.net/forum?id=hEcxsQkZpW)] 📖
- **`EACL 2026`** **TimeRes**: A Turkish Benchmark For Evaluating Temporal Understanding of Large Language Models. [[paper](https://aclanthology.org/2026.eacl-srw.67/)]
- **`IWSDS Workshop 2026`** **Benchmarking Multilingual Temporal Reasoning in LLMs**: The Temporal Reasoning Dataset. [[paper](https://aclanthology.org/2026.iwsds-1.19/)]
- **`arXiv 2026`** Evaluating the Formal Reasoning Capabilities of Large Language Models through Chomsky Hierarchy. [[paper](https://arxiv.org/abs/2604.02709)]
- **`ICML 2025`** **Aligning with Logic**: Measuring, Evaluating and Improving Logical Preference Consistency in Large Language Models. [[paper](https://arxiv.org/abs/2410.02205)]
- **`ACL 2025`** Can LLMs Evaluate Complex Attribution in QA? Automatic Benchmarking using Knowledge Graphs. [[paper](https://arxiv.org/abs/2401.14640)]
- **`Findings of ACL 2025`** **Relevant or Random**: Can LLMs Truly Perform Analogical Reasoning?. [[paper](https://arxiv.org/abs/2404.12728)]
- **`ICML 2025`** **RULEBREAKERS**: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning. [[paper](https://arxiv.org/abs/2410.16502)]
- **`ICLR 2025`** **Test of Time**: A Benchmark for Evaluating LLMs on Temporal Reasoning. [[paper](https://arxiv.org/abs/2406.09170)]
- **`arXiv 2025`** **On the logical skills of large language models**: evaluations using arbitrarily complex first-order logic problems. [[paper](https://arxiv.org/abs/2502.14180)]
- **`arXiv 2025`** Robustness of Neurosymbolic Reasoners on First-Order Logic Problems. [[paper](https://arxiv.org/abs/2509.17377)]
- **`Findings of EACL 2024`** A Comprehensive Evaluation of Inductive Reasoning Capabilities and Problem Solving in Large Language Models. [[paper](https://aclanthology.org/2024.findings-eacl.22/)]
- **`ICLR 2024`** **AgentBench**: Evaluating LLMs as Agents. [[paper](https://arxiv.org/abs/2308.03688)]
- **`LREC 2024`** Construction of Paired Knowledge Graph - Text Datasets Informed by Cyclic Evaluation. [[paper](https://arxiv.org/abs/2309.11669)]
- **`Findings of ACL 2024`** Exploring Reasoning Biases in Large Language Models Through Syllogism: Insights from the NeuBAROCO Dataset. [[paper](https://aclanthology.org/2024.findings-acl.950/)]
- **`EACL 2024`** **It is not True that Transformers are Inductive Learners**: Probing NLI Models with External Negation. [[paper](https://aclanthology.org/2024.eacl-long.116/)]
- **`CVPR 2024`** **SOK-Bench**: A Situated Video Reasoning Benchmark with Aligned Open-World Knowledge. [[paper](https://arxiv.org/abs/2405.09713)]
- **`NeurIPS 2024`** **STaRK**: Benchmarking LLM Retrieval on Textual and Relational Knowledge Bases. [[paper](https://arxiv.org/abs/2404.13207)] [[code](https://github.com/snap-stanford/stark)]
- **`arXiv 2024`** Benchmarking Large Language Models in Complex Question Answering Attribution using Knowledge Graphs. [[paper](https://doi.org/10.48550/arXiv.2401.14640)]
- **`arXiv 2024`** **CR-LT-KGQA**: A Knowledge Graph Question Answering Dataset Requiring Commonsense Reasoning and Long-Tail Knowledge. [[paper](https://arxiv.org/abs/2403.01395)]
- **`arXiv 2024`** Transformer-based Language Models for Reasoning in the Description Logic ALCQ. [[paper](https://arxiv.org/abs/2410.09613)]
- **`EMNLP 2023`** A Generation-based Deductive Method for Math Word Problems. [[paper](https://aclanthology.org/2023.emnlp-main.108/)]
- **`Findings of ACL 2023`** ANALOGICAL - A Novel Benchmark for Long Text Analogy Evaluation in Large Language Models. [[paper](https://aclanthology.org/2023.findings-acl.218/)]
- **`EMNLP 2023`** Can language models learn analogical reasoning? Investigating training objectives and comparisons to human performance. [[paper](https://aclanthology.org/2023.emnlp-main.1022/)]
- **`EACL 2023`** Can Pretrained Language Models (Yet) Reason Deductively?. [[paper](https://aclanthology.org/2023.eacl-main.106/)]
- **`EMNLP 2023`** Contrastive Learning for Inference in Dialogue. [[paper](https://aclanthology.org/2023.emnlp-main.631/)]
- **`Findings of ACL 2023`** **Hence, Socrates is mortal**: A Benchmark for Natural Language Syllogistic Reasoning. [[paper](https://aclanthology.org/2023.findings-acl.148/)]
- **`ACL 2023`** In-Context Analogical Reasoning with Pre-Trained Language Models. [[paper](https://aclanthology.org/2023.acl-long.109/)]
- **`EMNLP 2023`** **MarkQA**: A large scale KBQA dataset with numerical reasoning. [[paper](https://arxiv.org/abs/2310.15517)]
- **`Machine Learning 2023`** **ROAD-R**: the autonomous driving dataset with logical requirements. [[paper](https://arxiv.org/abs/2210.01597)]
- **`EMNLP 2023`** **StoryAnalogy**: Deriving Story-level Analogies from Large Language Models to Unlock Analogical Understanding. [[paper](https://aclanthology.org/2023.emnlp-main.706/)]
- **`ACL 2023`** **ThinkSum**: Probabilistic reasoning over sets using large language models. [[paper](https://aclanthology.org/2023.acl-long.68/)]
- **`NLRSE Workshop 2023`** Deductive Additivity for Planning of Natural Language Proofs. [[paper](https://aclanthology.org/2023.nlrse-1.11/)]
- **`STARSEM Workshop 2023`** **True Detective**: A Deep Abductive Reasoning Benchmark Undoable for GPT-3 and Challenging for GPT-4. [[paper](https://aclanthology.org/2023.starsem-1.28/)]
- **`arXiv 2023`** An Approach to Solving the Abstraction and Reasoning Corpus (ARC) Challenge. [[paper](https://arxiv.org/abs/2306.03553)] [[code](https://github.com/fchollet/ARC)]
- **`Findings of EMNLP 2022`** A Neural-Symbolic Approach to Natural Language Understanding. [[paper](https://aclanthology.org/2022.findings-emnlp.158/)]
- **`EMNLP 2022`** Analogical Math Word Problems Solving with Enhanced Problem-Solution Association. [[paper](https://aclanthology.org/2022.emnlp-main.643/)]
- **`Findings of ACL 2022`** **E-KAR**: A Benchmark for Rationalizing Natural Language Analogical Reasoning. [[paper](https://aclanthology.org/2022.findings-acl.311/)]
- **`ACL 2022`** **FaiRR**: Faithful and Robust Deductive Reasoning over Natural Language. [[paper](https://aclanthology.org/2022.acl-long.77/)]
- **`EMNLP 2022`** Inductive Relation Prediction with Logical Reasoning Using Contrastive Representations. [[paper](https://aclanthology.org/2022.emnlp-main.286/)]
- **`ACL 2022`** **Learning to Reason Deductively**: Math Word Problem Solving as Complex Relation Extraction. [[paper](https://aclanthology.org/2022.acl-long.410/)]
- **`Findings of EMNLP 2022`** Natural Language Deduction through Search over Statement Compositions. [[paper](https://aclanthology.org/2022.findings-emnlp.358/)]
- **`EMNLP 2022`** Natural Language Deduction with Incomplete Information. [[paper](https://aclanthology.org/2022.emnlp-main.564/)]
- **`CogSci 2022`** **Structured, flexible, and robust**: benchmarking and improving large language models towards more human-like behavior in out-of-distribution reasoning tasks. [[paper](https://arxiv.org/abs/2205.05718)] [[code](https://github.com/collinskatie/structured_flexible_and_robust)]
- **`STARSEM Workshop 2022`** **AnaLog**: Testing Analytical and Deductive Logic Learnability in Language Models. [[paper](https://aclanthology.org/2022.starsem-1.5/)]
- **`arXiv 2022`** **A-OKVQA**: A Benchmark for Visual Question Answering using World Knowledge. [[paper](https://arxiv.org/abs/2206.01718)]
- **`EMNLP 2021`** Flexible Generation of Natural Language Deductions. [[paper](https://aclanthology.org/2021.emnlp-main.506/)]
- **`NALOMA Workshop 2021`** A (Mostly) Symbolic System for Monotonic Inference with Unscoped Episodic Logical Forms. [[paper](https://aclanthology.org/2021.naloma-1.9/)]
- **`CoNLL 2020`** Are Pretrained Language Models Symbolic Reasoners over Knowledge?. [[paper](https://aclanthology.org/2020.conll-1.45/)]
- **`CICM 2020`** First Neural Conjecturing Datasets and Experiments. [[paper](https://arxiv.org/abs/2005.14664)]
- **`Findings of EMNLP 2020`** Teaching Machine Comprehension with Compositional Explanations. [[paper](https://aclanthology.org/2020.findings-emnlp.145/)]
- **`Findings of EMNLP 2020`** **Thinking Like a Skeptic**: Defeasible Inference in Natural Language. [[paper](https://aclanthology.org/2020.findings-emnlp.418/)]
- **`CVPR 2019`** **GQA**: a new dataset for compositional question answering over real-world images. [[paper](https://arxiv.org/abs/1902.09506)]
- **`NeurIPS 2019`** **PHYRE**: A New Benchmark for Physical Reasoning. [[paper](https://arxiv.org/abs/1908.05656)]
- **`TPAMI 2018`** **IntPhys 2019**: A Benchmark for Visual Intuitive Physics Understanding. [[paper](https://arxiv.org/abs/1803.07616)]
- **`JAR 2018`** **TacticToe**: Learning to Prove with Tactics. [[paper](https://arxiv.org/abs/1804.00596)]
- **`Journal of automated reasoning 2017`** The TPTP Problem Library and Associated Infrastructure. [[paper](https://doi.org/10.1007/s10817-017-9407-7)]
- **`International Journal of Computer Vision 2017`** **Visual Genome**: Connecting Language and Vision Using Crowdsourced Dense Image Annotations. [[paper](https://arxiv.org/abs/1602.07332)]
- **`JAR 2015`** MizAR 40 for Mizar 40. [[paper](https://arxiv.org/abs/1310.2805)]
- **`arXiv 2014`** **Detect What You Can**: Detecting and Representing Objects Using Holistic Models and Body Parts. [[paper](https://arxiv.org/abs/1406.2031)]
- **`arXiv 2014`** ImageNet Large Scale Visual Recognition Challenge. [[paper](https://arxiv.org/abs/1409.0575)]
- **`RANLP 2013`** Inductive and deductive inferences in a Crowdsourced Lexical-Semantic Network. [[paper](https://aclanthology.org/R13-1096/)]
- **`Vision 2011`** Multiclass recognition and part localization with humans in the loop. [[paper](https://doi.org/10.1109/ICCV.2011.6126539)]
- **`Proceedings of the IEEE 1998`** Gradient-based learning applied to document recognition. [[paper](https://doi.org/10.1109/5.726791)]

</details>

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-t-2"></a>

### Mathematical Problem Solving and Theorem Proving

| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AutoformBench** | arXiv 2026 | Library-building formalisation of advanced mathematics | Lean 4 |  | [paper](https://arxiv.org/abs/2611.33165) [code](https://github.com/facebookresearch/autoformbench) |
| **CAM-Bench** | arXiv 2026 | Computational and applied mathematics proof targets | Lean 4 | 1,000 targets | [paper](https://arxiv.org/abs/2605.17255) |
| **Construction-Verification** | arXiv 2026 | Synthesise and verify explicit solutions in applied mathematics | Lean 4 |  | [paper](https://arxiv.org/abs/2602.01291) |
| **Faults in formal benchmarking** | ICML 2026 | Dataset defects and harness failures in Lean benchmarks | Lean 4 |  | [paper](https://arxiv.org/abs/2606.29493) [code](https://github.com/Shashi456/atp-checkers) |
| **FormalMATH** | Findings EMNLP 2026 | Large formal benchmark from olympiad to undergraduate level | Lean 4 | 5,560 problems | [paper](https://aclanthology.org/2026.findings-emnlp.579/) [code](https://github.com/Sphere-AI-Lab/FormalMATH-Bench) [project](https://spherelab.ai/FormalMATH/) |
| **FormalRewardBench** | arXiv 2026 | Evaluate reward models for formal theorem proving | Lean 4 |  | [paper](https://arxiv.org/abs/2605.10141) |
| **Lean-GAP** | arXiv 2026 | Formalised graduate algebra problems (Dummit & Foote) | Lean 4 | 430 problems | [paper](https://arxiv.org/abs/2606.02588) |
| **LeanNTBench** | arXiv 2026 | Textbook/monograph number theory | Lean 4 | 474 problems | [paper](https://arxiv.org/abs/2612.16713) |
| **MA-ProofBench** | arXiv 2026 | Theorem proving in mathematical analysis (two tiers) | Lean 4 / informal |  | [paper](https://arxiv.org/abs/2606.13782) |
| **MathAtlas** | arXiv 2026 | In-the-wild graduate-level autoformalization | Lean 4 | ~52k items | [paper](https://arxiv.org/abs/2605.14061) |
| **MathlibPR** | arXiv 2026 | Predict merge outcomes of Mathlib pull requests | Lean 4 / Mathlib |  | [paper](https://arxiv.org/abs/2605.07147) |
| **miniF2F-Dafny** | ICML 2026 | miniF2F translated to the Dafny auto-active verifier | Dafny |  | [paper](https://arxiv.org/abs/2512.10187) [code](https://github.com/dafny-lang/miniF2F) |
| **StochBench** | arXiv 2026 | Graduate stochastic-processes problems | Lean 4 | 450 problems | [paper](https://arxiv.org/abs/2609.09264) |
| **Autoformalization eval (BEq)** | EMNLP 2025 | Statement autoformalization metrics and benchmarks | Lean 4 |  | [paper](https://aclanthology.org/2025.emnlp-main.907/) [code](https://github.com/augustepoiroux/RLMEval) |
| **CombiBench** | arXiv 2025 | Formal combinatorics problems incl. fill-in-the-blank | Lean 4 | 100 problems | [paper](https://arxiv.org/abs/2505.03171) [code](https://github.com/MoonshotAI/CombiBench) |
| **FormalAlign** | ICLR 2025 | Automated alignment evaluation for autoformalization | Lean 4 |  | [paper](https://arxiv.org/abs/2410.10135) [code](https://github.com/rookie-joe/FormalAlign) |
| **FPS** | arXiv 2025 | Formal problem-solving (find-and-verify answers) beyond theorem proving | Lean 4 |  | [paper](https://arxiv.org/abs/2505.04528) |
| **GSM-Symbolic** | ICLR 2025 | Symbolic templates of GSM8K to test robustness | Symbolic templates with variables |  | [paper](https://arxiv.org/abs/2410.05229) [code](https://github.com/apple-aiml-research/ml-gsm-symbolic) |
| **Herald** | ICLR 2025 | NL-annotated Mathlib statements for autoformalization | Lean 4 |  | [paper](https://arxiv.org/abs/2410.10878) |
| **Ineq-Comp** | NeurIPS 2025 | Compositional variants of formal inequality problems | Lean 4 |  | [paper](https://arxiv.org/abs/2505.12680) [code](https://github.com/haoyuzhao123/LeanIneqComp) |
| **Lean IMO dataset** | TMLR 2025 | Formal IMO problems with decomposed lemmas | Lean 4 |  | [paper](https://arxiv.org/abs/2411.18872) |
| **LeanCat** | arXiv 2025 | Library-grounded category theory | Lean 4 | 100 problems | [paper](https://arxiv.org/abs/2512.24796) |
| **LeanComb** | arXiv 2025 | Combinatorial identities via automated theorem generation | Lean 4 |  | [paper](https://arxiv.org/abs/2502.17840) |
| **miniCTX** | ICLR 2025 | Context-dependent theorem proving from real Lean projects | Lean 4 |  | [paper](https://arxiv.org/abs/2408.03350) [code](https://github.com/cmu-l3/minictx-eval) |
| **miniF2F-Lean Revisited** | NeurIPS 2025 | Audit and correction of miniF2F formal/informal statements | Lean 4 |  | [paper](https://arxiv.org/abs/2511.03108) |
| **MSC-180** | arXiv 2025 | Formal problems spanning Mathematical Subject Classification areas | Lean 4 | 180 problems | [paper](https://arxiv.org/abs/2512.18256) |
| **Putnam-AXIOM** | ICML 2025 | Putnam problems with programmatically generated functional variations | Natural language with symbolic variations | 522 problems | [paper](https://arxiv.org/abs/2508.08292) [code](https://github.com/brando90/putnam-axiom) |
| **CoqStoq-style Coq dataset** | arXiv 2024 | Coq code dataset for training provers | Coq |  | [paper](https://arxiv.org/abs/2403.12627) |
| **FormL4** | arXiv 2024 | Autoformalization benchmark with compiler-feedback process supervision | Lean 4 |  | [paper](https://arxiv.org/abs/2406.01940) [code](https://github.com/rookie-joe/PDA) |
| **Lean Workbook** | NeurIPS 2024 | Autoformalised competition problems for prover training | Lean 4 | 57k problems | [paper](https://arxiv.org/abs/2406.03847) [code](https://github.com/InternLM/InternLM-Math) |
| **Lean4 autoformalization benchmark** | ICLR 2024 Tiny Papers | Autoformalization evaluation in Lean 4 | Lean 4 |  | [paper](https://arxiv.org/abs/2406.06555) |
| **OlympiadBench** | ACL 2024 | Olympiad-level bilingual multimodal math/physics | Natural language | 8,476 problems | [paper](https://aclanthology.org/2024.acl-long.211/) [code](https://github.com/OpenBMB/OlympiadBench) |
| **PutnamBench** | NeurIPS 2024 | Formalised Putnam competition problems | Lean 4 / Isabelle / Coq | 640+ problems (Lean) | [paper](https://arxiv.org/abs/2407.11214) [code](https://github.com/trishullab/PutnamBench) [project](https://trishullab.github.io/PutnamBench/) |
| **FIMO** | arXiv 2023 | Formalised IMO shortlist problems | Lean | 149 problems | [paper](https://arxiv.org/abs/2309.04295) |
| **FormalGeo** | arXiv 2023 | Formalised geometry problems with theorem library (FormalGeo7k) | Geometry formal language | 6,981 problems | [paper](https://arxiv.org/abs/2310.18021) [code](https://github.com/FormalGeo/FormalGeo) |
| **LeanDojo Benchmark** | NeurIPS 2023 | Premise-aware theorem proving on Mathlib with novel-premise split | Lean | ~98k theorems | [paper](https://arxiv.org/abs/2306.15626) [code](https://github.com/lean-dojo/LeanDojo) [project](https://leandojo.org) |
| **ProofNet** | arXiv 2023 | Autoformalization and proving of undergraduate textbook theorems | Lean 3 (later Lean 4) | 371 examples | [paper](https://arxiv.org/abs/2302.12433) [code](https://github.com/zhangir-azerbayev/ProofNet) |
| **TheoremQA** | EMNLP 2023 | Questions requiring application of STEM theorems (PoT evaluation) | Python programs (program-of-thought) | 800 QA | [paper](https://aclanthology.org/2023.emnlp-main.489/) [code](https://github.com/TIGER-AI-Lab/TheoremQA) |
| **TRIGO** | EMNLP 2023 | Trigonometric expression reduction with formal proofs | Lean |  | [paper](https://aclanthology.org/2023.emnlp-main.711/) [code](https://github.com/menik1126/TRIGO) |
| **Lila** | EMNLP 2022 | 23 math tasks annotated with Python programs | Python programs | ~134k | [paper](https://aclanthology.org/2022.emnlp-main.392/) [code](https://github.com/allenai/Lila) |
| **miniF2F** | ICLR 2022 | Formal Olympiad-level statements to prove | Lean / Isabelle / Metamath / HOL Light | 488 problems | [paper](https://arxiv.org/abs/2109.00110) [code](https://github.com/openai/miniF2F) |
| **UniGeo** | EMNLP 2022 | Geometry calculation + proving as unified sequences | Proof sequences / expressions |  | [paper](https://aclanthology.org/2022.emnlp-main.218/) [code](https://github.com/chen-judge/UniGeo) |
| **GeoQA** | Findings ACL 2021 | Geometry QA annotated with solving programs | Domain-specific programs | 4,998 problems | [paper](https://aclanthology.org/2021.findings-acl.46/) [code](https://github.com/chen-judge/GeoQA) |
| **GSM8K** | arXiv 2021 | Grade-school math word problems (context: PAL/PoT evaluation) | Natural language (programs in PAL/PoT) | 8.5k problems | [paper](https://arxiv.org/abs/2110.14168) [code](https://github.com/openai/grade-school-math) |
| **INT** | ICLR 2021 | Synthetic inequality theorem proving with controllable generalisation | Formal inequality axioms |  | [paper](https://arxiv.org/abs/2007.02924) |
| **Inter-GPS / Geometry3K** | ACL 2021 | Geometry problems with formal-language annotations | Geometry formal language (predicates) | 3,002 problems | [paper](https://aclanthology.org/2021.acl-long.528/) [code](https://github.com/lupantech/InterGPS) [project](https://lupantech.github.io/inter-gps/) |
| **IsarStep** | ICLR 2021 | Predict intermediate propositions in Isabelle proofs | Isabelle/Isar |  | [paper](https://arxiv.org/abs/2006.09265) [code](https://github.com/Wenda302/IsarStep) |
| **MATH** | NeurIPS 2021 | Competition math (context) | Natural language / LaTeX | 12.5k problems | [paper](https://arxiv.org/abs/2103.03874) [code](https://github.com/hendrycks/math) |
| **NaturalProofs** | NeurIPS 2021 | Reference retrieval and proof generation in natural-language mathematics | Informal proofs with references |  | [paper](https://arxiv.org/abs/2104.01112) [code](https://github.com/wellecks/naturalproofs) |
| **CoqGym** | ICML 2019 | Interactive proving environment over Coq projects | Coq | 71k proofs | [paper](https://arxiv.org/abs/1905.09381) [code](https://github.com/princeton-vl/CoqGym) |
| **HOList** | ICML 2019 | HOL Light proving environment and benchmark | HOL Light |  | [paper](https://arxiv.org/abs/1904.03241) [project](https://sites.google.com/view/holist/home) |
| **MathQA** | NAACL 2019 | Math word problems annotated with operation programs | Operation programs (DSL) | 37k problems | [paper](https://aclanthology.org/N19-1245/) [project](https://math-qa.github.io/) |
| **HolStep** | ICLR 2017 | Premise/step selection in HOL Light proofs | Higher-order logic (HOL Light) |  | [paper](https://arxiv.org/abs/1703.00426) |

<details><summary>Methods and analyses evaluated on these tasks</summary>

- **`ICML 2026`** **FormalRx**: Rectify and eXamine Semantic Failures in Autoformalization. [[paper](https://arxiv.org/abs/2607.04655)]
- **`ICML 2026`** **MathlibLemma**: Folklore Lemma Generation and Benchmark for Formal Mathematics. [[paper](https://arxiv.org/abs/2602.02561)]
- **`NeurIPS 2026`** **VeruSAGE-Bench**: A Benchmark Suite for Rust System Verification. [[paper](https://arxiv.org/abs/2512.18436)]
- **`arXiv 2026`** Evaluating the Robustness of Proof Autoformalization in Lean 4. [[paper](https://arxiv.org/abs/2606.14867)]
- **`arXiv 2026`** **FVSpec**: Real-World Property-Based Tests as Lean Challenges. [[paper](https://arxiv.org/abs/2606.01008)]
- **`arXiv 2026`** **NL2AGBench**: Benchmarking LLM Auto-Formalization for AlphaGeometry. [[paper](https://arxiv.org/abs/2608.28481)]
- **`arXiv 2026`** **The Signal-Coverage Matrix**: Stratifying Type and Semantic Errors in Statement Autoformalization. [[paper](https://arxiv.org/abs/2606.28013)]
- **`arXiv 2026`** **Verus-SpecGym**: An Agentic Environment for Evaluating Specification Autoformalization. [[paper](https://arxiv.org/abs/2605.26457)]
- **`ICLR 2025`** **Alchemy**: Amplifying Theorem-Proving Capability through Symbolic Mutation. [[paper](https://arxiv.org/abs/2410.15748)]
- **`EMNLP 2025`** **RLMEval**: Evaluating Research-Level Neural Theorem Proving. [[paper](https://arxiv.org/abs/2510.25427)] [[code](https://github.com/augustepoiroux/RLMEval)]
- **`arXiv 2025`** **MATP-BENCH**: Can MLLM Be a Good Automated Theorem Prover for Multimodal Problems?. [[paper](https://arxiv.org/abs/2506.06034)]
- **`arXiv 2025`** **VerifyThisBench**: Generating Code, Specifications, and Proofs All at Once. [[paper](https://arxiv.org/abs/2505.19271)]
- **`Findings of NAACL 2024`** **ATG**: Benchmarking Automated Theorem Generation for Generative Language Models. [[paper](https://arxiv.org/abs/2405.06677)]
- **`AAAI 2024`** **BAIT**: Benchmarking (Embedding) Architectures for Interactive Theorem-Proving. [[paper](https://arxiv.org/abs/2403.03401)]
- **`NeurIPS 2024`** **MathPile**: A Billion-Token-Scale Pretraining Corpus for Math. [[paper](https://arxiv.org/abs/2312.17120)]
- **`ICLR 2024`** **OpenWebMath**: An Open Dataset of High-Quality Mathematical Web Text. [[paper](https://arxiv.org/abs/2310.06786)]
- **`ICLR 2020`** Deep Learning for Symbolic Mathematics. [[paper](https://arxiv.org/abs/1912.01412)]
- **`CICM 2020`** The Tactician - A Seamless, Interactive Tactic Learner and Prover for Coq. [[paper](https://arxiv.org/abs/2008.00120)]
- **`JAR 2011`** Premise Selection for Mathematics by Corpus Analysis and Kernel Methods. [[paper](https://arxiv.org/abs/1108.3446)]

</details>

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-t-3"></a>

### Causal and Counterfactual Reasoning

| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ACDB** | arXiv 2026 | Agents recover causal graphs under budgeted interventions | Linear-Gaussian SCMs |  | [paper](https://arxiv.org/abs/2609.31675) |
| **CausalBench** | IEEE TAI 2026 | Correlation, causal skeleton and causality identification from datasets | Causal graphs |  | [paper](https://arxiv.org/abs/2404.06349) |
| **CausalFlip** | KDD 2026 | Causal judgement beyond semantic matching | Causal graphs |  | [paper](https://arxiv.org/abs/2602.20094) |
| **CausalGame** | arXiv 2026 | Causal thinking of LLM agents in game environments | Causal structures in games |  | [paper](https://arxiv.org/abs/2607.04293) |
| **CausalNarrative** | arXiv 2026 | Same counterfactual problem posed as rules vs narratives | Causal rules / SCMs |  | [paper](https://arxiv.org/abs/2612.07472) |
| **CausalPitfalls** | ICLR 2026 | Statistical pitfalls in causal inference (confounding, Simpson's paradox ...) | Statistical/causal analysis code |  | [paper](https://arxiv.org/abs/2505.13770) |
| **CounterBench** | AAAI 2026 | Counterfactual queries over structural causal models | Structural causal models |  | [paper](https://arxiv.org/abs/2502.11008) |
| **Linear-LLM-SCM** | arXiv 2026 | Elicit coefficients of linear-Gaussian SCMs from LLMs | Linear SCMs |  | [paper](https://arxiv.org/abs/2602.10282) |
| **NoisyCausal** | ACL 2026 | Causal reasoning under structured noise | Causal graphs |  | [paper](https://aclanthology.org/2026.acl-long.1833/) |
| **CausalGraph2LLM** | Findings NAACL 2025 | Causal queries over encoded causal graphs | Causal graphs |  | [paper](https://aclanthology.org/2025.findings-naacl.110/) [code](https://github.com/ivaxi0s/CausalGraph2LLM) |
| **CausalQuest** | Findings IJCNLP-AACL 2025 | Natural causal questions from real users | Taxonomy of causal question types |  | [paper](https://aclanthology.org/2025.findings-ijcnlp.32/) [code](https://github.com/roberto-ceraolo/quriosity) |
| **CausalVLBench** | EMNLP 2025 | Visual causal structure inference and intervention prediction | Causal graphs |  | [paper](https://aclanthology.org/2025.emnlp-main.1561/) |
| **CaLM** | arXiv 2024 | Large causal evaluation suite (causal target × adaptation × metric × error) | Causal graphs / SCMs |  | [paper](https://arxiv.org/abs/2405.00622) [project](https://opencausalab.github.io/CaLM) |
| **CaT-Bench** | EMNLP 2024 | Causal and temporal step dependencies in plans | Step dependency graphs |  | [paper](https://aclanthology.org/2024.emnlp-main.1077/) |
| **CausalProbe-2024** | NeurIPS 2024 | Fresh-corpus causal QA probing level-1 vs level-2 causal reasoning | Causal relations |  | [paper](https://arxiv.org/abs/2506.21215) |
| **COLD** | NeurIPS 2024 | Causal queries over script knowledge graphs of daily activities | Causal graphs over events |  | [paper](https://arxiv.org/abs/2411.19500) [code](https://github.com/Exploration-Lab/COLD) |
| **Corr2Cause** | ICLR 2024 | Infer causal relations from correlational statements | Causal DAGs (PC-style d-separation) | 200k+ samples | [paper](https://arxiv.org/abs/2306.05836) [code](https://github.com/causalNLP/corr2cause) |
| **QRData** | Findings ACL 2024 | Statistical and causal reasoning over real data with code | Python analysis programs | 411 questions | [paper](https://aclanthology.org/2024.findings-acl.548/) [code](https://github.com/xxxiaol/QRData) [project](https://xxxiaol.github.io/QRData/) |
| **CLadder** | NeurIPS 2023 | Rung 1-3 causal queries generated from causal graphs (CausalCoT) | Causal graphs + do-calculus | 10k questions | [paper](https://arxiv.org/abs/2312.04350) [code](https://github.com/causalNLP/cladder) |
| **CRAB** | EMNLP 2023 | Causal strength between real-world news events | Event causal graphs |  | [paper](https://aclanthology.org/2023.emnlp-main.940/) |
| **CRAFT** | Findings ACL 2022 | Video QA on physical causal interactions | Physics simulation events |  | [paper](https://aclanthology.org/2022.findings-acl.205/) [code](https://github.com/hucvl/craft) |
| **CRASS** | LREC 2022 | Questionized counterfactual conditionals | Counterfactual conditionals |  | [paper](https://aclanthology.org/2022.lrec-1.229/) [code](https://github.com/apergo-ai/CRASS-data-set) |
| **e-CARE** | ACL 2022 | Causal QA with conceptual explanations | Cause-effect pairs | 21k questions | [paper](https://aclanthology.org/2022.acl-long.33/) |
| **CausalWorld** | ICLR 2021 | Robotic manipulation with controllable causal variables | Simulator causal variables |  | [paper](https://arxiv.org/abs/2010.04296) |
| **CLEVRER** | ICLR 2020 | Descriptive, explanatory, predictive and counterfactual video QA | Executable programs over object events |  | [paper](https://arxiv.org/abs/1910.01442) [project](http://clevrer.csail.mit.edu/) |
| **COPA** | *SEM 2012 | Commonsense causal alternative choice | None (NL) | 1,000 questions | [paper](https://aclanthology.org/S12-1052/) |

<details><summary>Methods and analyses evaluated on these tasks</summary>

- **`EACL 2026`** Uncovering Hidden Correctness in LLM Causal Reasoning via Symbolic Verification. [[paper](https://aclanthology.org/2026.eacl-long.56/)] [[code](https://github.com/Hepaul7/doverifier)] 📖
- **`WACV 2024`** **Think before You Simulate**: Symbolic Reasoning to Orchestrate Neural Computation for Counterfactual Question Answering. [[paper](https://arxiv.org/abs/2506.10753)] 📖
- **`NeurIPS 2021`** **Causal3DIdent**: Self-Supervised Learning with Data Augmentations Provably Isolates Content from Style. [[paper](https://arxiv.org/abs/2106.04619)] [[code](https://github.com/ysharma1126/ssl_identifiability)] 📖
- **`arXiv 2021`** **HySTER**: A Hybrid Spatio-Temporal Event Reasoner. [[paper](https://arxiv.org/abs/2101.06644)] 📖

</details>

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-t-4"></a>

### Symbolic Regression and Scientific Law Discovery

| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ChemVerse** | arXiv 2026 | Scientific discovery in randomised chemical worlds | Simulated chemical laws |  | [paper](https://arxiv.org/abs/2612.19752) |
| **DeFAb** | arXiv 2026 | Defeasible abduction over Gene Ontology theories with symbolic verifier | Defeasible logic programs |  | [paper](https://arxiv.org/abs/2606.18557) |
| **ERBench** | arXiv 2026 | Equation discovery test suite (accuracy + formula recovery) | Closed-form equations |  | [paper](https://arxiv.org/abs/2606.09276) |
| **NewtonBench** | ICLR 2026 | Interactive scientific law discovery with metaphysical shifts | Equations / simulators |  | [paper](https://arxiv.org/abs/2510.07172) |
| **SymbolicArena** | arXiv 2026 | Benchmark distillation and dynamic evaluation for SR | Closed-form equations |  | [paper](https://arxiv.org/abs/2609.35113) |
| **SysBio-SR** | arXiv 2026 | SR for systems biology: trajectory fidelity and mechanism recovery | ODE reaction systems |  | [paper](https://arxiv.org/abs/2611.34106) |
| **DiscoveryBench** | ICLR 2025 | Data-driven hypothesis discovery via code across 6 domains | Python analysis programs + hypotheses | 264 real + 903 synthetic tasks | [paper](https://arxiv.org/abs/2407.01725) [code](https://github.com/allenai/discoverybench) |
| **LLM-SRBench** | ICML 2025 | Equation discovery resistant to memorisation (LSR-Transform, LSR-Synth) | Closed-form equations / Python programs | 239 problems | [paper](https://arxiv.org/abs/2504.10415) [code](https://github.com/deep-symbolic-mathematics/llm-srbench) |
| **PhysGym** | NeurIPS 2025 | Interactive physics discovery with controlled priors | Equations / simulators |  | [paper](https://arxiv.org/abs/2507.15550) |
| **SRBench 2.0** | GECCO 2025 | Revised SR benchmark and evaluation protocol | Closed-form equations |  | [paper](https://arxiv.org/abs/2505.03977) [code](https://github.com/cavalab/srbench) |
| **DiscoveryWorld** | NeurIPS 2024 | Simulated end-to-end scientific discovery tasks | Text-game world states |  | [paper](https://arxiv.org/abs/2406.06769) [code](https://github.com/allenai/discoveryworld) |
| **ODEBench** | ICLR 2024 | Recover ODE systems from noisy trajectories | Systems of ODEs | 63 systems | [paper](https://arxiv.org/abs/2310.05573) [code](https://github.com/sdascoli/odeformer) |
| **SRSD-Feynman** | DMLR 2024 | Feynman equations with realistic sampling ranges; dummy variables | Closed-form equations | 120 datasets | [paper](https://arxiv.org/abs/2206.10540) [code](https://github.com/omron-sinicx/srsd-benchmark) |
| **SRBench** | NeurIPS 2021 | Benchmark of SR methods on real-world and ground-truth equations | Closed-form equations (expression trees) | 252 datasets | [paper](https://arxiv.org/abs/2107.14351) [code](https://github.com/cavalab/srbench) [project](https://cavalab.org/srbench/) |
| **AI Feynman (FSReD)** | Science Advances 2020 | Feynman Symbolic Regression Database | Closed-form physics equations | 100+20 equations | [paper](https://arxiv.org/abs/1905.11481) [code](https://github.com/SJ001/AI-Feynman) [project](https://space.mit.edu/home/tegmark/aifeynman.html) |

<details><summary>Methods and analyses evaluated on these tasks</summary>

- **`ICML 2026`** **FLASH-ANSR**: Breaking the Simplification Bottleneck in Amortized Neural Symbolic Regression. [[paper](https://arxiv.org/abs/2602.08885)] [[code](https://github.com/psaegert/flash-ansr)] 📖
- **`arXiv 2023`** Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl. [[paper](https://arxiv.org/abs/2305.01582)] [[code](https://github.com/astroautomata/PySR)] 📖
- **`Genetic Programming and Evolvable Machines 2011`** **Semantically-Based Crossover in Genetic Programming**: Application to Real-Valued Symbolic Regression. [[paper](https://doi.org/10.1007/s10710-010-9121-2)] 📖
- **`MIT Press 1992`** **Genetic Programming**: On the Programming of Computers by Means of Natural Selection.  📖

</details>

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-t-5"></a>

### Program Synthesis and Coding

| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AlgoVeri** | ICML 2026 | Aligned vericoding across Dafny, Verus and Lean on classical algorithms | Dafny / Verus / Lean |  | [paper](https://arxiv.org/abs/2602.09464) [code](https://github.com/haoyuzhao123/algoveri) |
| **DafnyCOMP** | ICLR 2026 | Compositional specification generation for multi-function programs | Dafny | 300 programs | [paper](https://arxiv.org/abs/2509.23061) |
| **DeepSWE** | arXiv 2026 | Long-horizon software engineering | Repositories |  | [paper](https://arxiv.org/abs/2607.07946) [code](https://github.com/datacurve-ai/deep-swe) |
| **LogicCat** | AAAI 2026 | Text-to-SQL with complex mathematical and hypothetical reasoning | SQL |  | [paper](https://arxiv.org/abs/2505.18744) |
| **NTP4VC** | ICLR 2026 | Real-world verification conditions for neural theorem provers | Verification conditions (ITP) |  | [paper](https://arxiv.org/abs/2601.18944) |
| **Terminal-Bench** | ICLR 2026 | Command-line agent tasks | Shell |  | [paper](https://arxiv.org/abs/2601.11868) |
| **VeriContest** | NeurIPS 2026 | Competitive programming with specs and machine-checked proofs | Formal specs + proofs |  | [paper](https://arxiv.org/abs/2605.08553) |
| **Verina** | ICLR 2026 | Joint code, specification and proof generation | Lean 4 | 189 tasks | [paper](https://arxiv.org/abs/2505.23135) [code](https://github.com/sunblaze-ucb/verina) |
| **VeriSoftBench** | COLM 2026 | Repository-scale software verification proofs | Lean 4 |  | [paper](https://arxiv.org/abs/2602.18307) [code](https://github.com/utopia-group/VeriSoftBench) |
| **VerusWeave** | arXiv 2026 | Proof repair in concurrent Verus programs | Rust + Verus |  | [paper](https://arxiv.org/abs/2611.00287) |
| **BigCodeBench** | ICLR 2025 | Tool/library-call-heavy function synthesis | Python (139 libraries) | 1,140 tasks | [paper](https://arxiv.org/abs/2406.15877) [code](https://github.com/bigcode-project/bigcodebench) |
| **CASP** | AISoLA 2025 | Verified C code paired with ACSL specifications | C + ACSL (Frama-C) |  | [paper](https://arxiv.org/abs/2508.18798) |
| **CLEVER** | NeurIPS 2025 | End-to-end verified code generation (spec + implementation + proof) | Lean 4 | 161 problems | [paper](https://arxiv.org/abs/2505.13938) [code](https://github.com/trishullab/clever) |
| **CodeARC** | arXiv 2025 | Inductive program synthesis from I/O examples with differential-testing oracle | Python | 1,114 functions | [paper](https://arxiv.org/abs/2503.23145) [code](https://github.com/Anjiang-Wei/CodeARC) |
| **DafnyBench** | TMLR 2025 | Generate Dafny annotations so programs verify | Dafny | 782 programs | [paper](https://arxiv.org/abs/2406.08467) [code](https://github.com/sun-wendy/DafnyBench) |
| **Design2Code** | NAACL 2025 | Webpage screenshot to code | HTML/CSS |  | [paper](https://aclanthology.org/2025.naacl-long.199/) |
| **EquiBench** | EMNLP 2025 | Program equivalence checking | Python / C / CUDA / x86 |  | [paper](https://aclanthology.org/2025.emnlp-main.1718/) [code](https://github.com/Anjiang-Wei/equibench) |
| **FVAPPS** | LLM4Code Workshop @ ICSE 2025 | APPS problems with Lean specifications to implement and prove | Lean 4 | 4,715 samples | [paper](https://arxiv.org/abs/2502.05714) |
| **LiveCodeBench** | ICLR 2025 | Continuously updated contest problems; generation, repair, execution, test prediction | Python |  | [paper](https://arxiv.org/abs/2403.07974) [code](https://github.com/LiveCodeBench/LiveCodeBench) [project](https://livecodebench.github.io/) |
| **ScienceAgentBench** | ICLR 2025 | Scientific data-analysis tasks as self-contained Python programs | Python programs | 102 tasks | [paper](https://arxiv.org/abs/2410.05080) [code](https://github.com/OSU-NLP-Group/ScienceAgentBench) [project](https://osu-nlp-group.github.io/ScienceAgentBench/) |
| **Spider 2.0** | ICLR 2025 | Enterprise text-to-SQL workflows | SQL dialects (BigQuery, Snowflake, ...) | 632 tasks | [paper](https://arxiv.org/abs/2411.07763) [code](https://github.com/xlang-ai/Spider2) [project](https://spider2-sql.github.io/) |
| **SWE-bench-Live** | NeurIPS 2025 | Continuously updated issue-resolution benchmark | Repositories |  | [paper](https://arxiv.org/abs/2505.23419) |
| **Vericoding** | arXiv 2025 | Formally verified program synthesis from specs | Dafny / Verus / Lean |  | [paper](https://arxiv.org/abs/2509.22908) [code](https://github.com/Beneficial-AI-Foundation/vericoding-benchmark) |
| **Clover** | SAIV 2024 | Consistency checking among docstrings, annotations and Dafny code | Dafny |  | [paper](https://arxiv.org/abs/2310.17807) [code](https://github.com/ChuyueSun/Clover) |
| **CRUXEval** | ICML 2024 | Predict program input/output (execution reasoning) | Python | 800 functions | [paper](https://arxiv.org/abs/2401.03065) [code](https://github.com/facebookresearch/cruxeval) [project](https://crux-eval.github.io/) |
| **miniCodeProps** | arXiv 2024 | Prove properties of small Lean programs | Lean 4 | 201 specs | [paper](https://arxiv.org/abs/2406.11915) |
| **MMCode** | Findings EMNLP 2024 | Visual programming problems | Python |  | [paper](https://aclanthology.org/2024.findings-emnlp.42/) [code](https://github.com/likaixin2000/MMCode) |
| **SWE-bench** | ICLR 2024 | Resolve real GitHub issues with test-validated patches | Python repositories | 2,294 tasks | [paper](https://arxiv.org/abs/2310.06770) [code](https://github.com/SWE-bench/SWE-bench) [project](https://www.swebench.com/) |
| **SWE-bench Multimodal** | arXiv 2024 | Visual software issue resolution | JavaScript repositories |  | [paper](https://arxiv.org/abs/2410.03859) |
| **ToolBench** | ICLR 2024 | Multi-tool API-calling instruction data and ToolEval | REST API calls | 16k+ APIs | [paper](https://arxiv.org/abs/2307.16789) [code](https://github.com/OpenBMB/ToolBench) |
| **USACO** | COLM 2024 | USA Computing Olympiad problems | Python | 307 problems | [paper](https://arxiv.org/abs/2404.10952) [code](https://github.com/princeton-nlp/USACO) |
| **API-Bank** | EMNLP 2023 | Tool-use dialogue evaluation with executable APIs | API calls | 73 APIs | [paper](https://aclanthology.org/2023.emnlp-main.187/) |
| **BIRD** | NeurIPS 2023 | Large-scale database-grounded text-to-SQL | SQL | 12,751 pairs | [paper](https://arxiv.org/abs/2305.03111) [project](https://bird-bench.github.io/) |
| **ClassEval** | arXiv 2023 | Class-level code generation | Python | 100 classes | [paper](https://arxiv.org/abs/2308.01861) [code](https://github.com/FudanSELab/ClassEval) |
| **DS-1000** | ICML 2023 | Data-science library code generation | Python (NumPy, Pandas, ...) | 1,000 problems | [paper](https://arxiv.org/abs/2211.11501) [code](https://github.com/xlang-ai/DS-1000) [project](https://ds1000-code-gen.github.io/) |
| **EvalPlus** | NeurIPS 2023 | HumanEval+/MBPP+ with augmented tests | Python | 80x more tests | [paper](https://arxiv.org/abs/2305.01210) [code](https://github.com/evalplus/evalplus) [project](https://evalplus.github.io/) |
| **CodeContests** | Science 2022 | Codeforces-style competitive programming | C++/Python |  | [paper](https://arxiv.org/abs/2203.07814) [code](https://github.com/google-deepmind/code_contests) |
| **KQA Pro** | ACL 2022 | Complex KBQA with KoPL programs and SPARQL | KoPL programs / SPARQL | ~118k questions | [paper](https://aclanthology.org/2022.acl-long.422/) [code](https://github.com/shijx12/KQAPro_Baselines) |
| **APPS** | NeurIPS 2021 | Competitive-programming problems with tests | Python | 10k problems | [paper](https://arxiv.org/abs/2105.09938) [code](https://github.com/hendrycks/apps) |
| **GrailQA** | WWW 2021 | KBQA with i.i.d., compositional and zero-shot splits | S-expressions / SPARQL (Freebase) | 64k questions | [paper](https://arxiv.org/abs/2011.07743) [project](https://dki-lab.github.io/GrailQA/) |
| **HumanEval** | arXiv 2021 | Function synthesis from docstrings with unit tests | Python | 164 problems | [paper](https://arxiv.org/abs/2107.03374) [code](https://github.com/openai/human-eval) |
| **MBPP** | arXiv 2021 | Basic Python programming problems | Python | 974 problems | [paper](https://arxiv.org/abs/2108.07732) |
| **ComplexWebQuestions** | NAACL 2018 | Complex compositional questions over Freebase | SPARQL | 34,689 questions | [paper](https://aclanthology.org/N18-1059/) |
| **Spider** | EMNLP 2018 | Cross-domain text-to-SQL | SQL | 10,181 questions | [paper](https://aclanthology.org/D18-1425/) [project](https://yale-lily.github.io/spider) |
| **Seq2SQL/WikiSQL** | arXiv 2017 | NL to SQL over single tables | SQL | 80,654 pairs | [paper](https://arxiv.org/abs/1709.00103) |

<details><summary>Methods and analyses evaluated on these tasks</summary>

- **`AAAI 2026`** **OSVBench**: Benchmarking LLMs on Specification Generation Tasks for Operating System Verification. [[paper](https://arxiv.org/abs/2504.20964)] [[code](https://github.com/lishangyu-hkust/OSVBench)]
- **`NeurIPS 2026`** **Vero**: Can AI Agents Build Formally Verified Software Repositories?. [[paper](https://arxiv.org/abs/2608.13522)]
- **`arXiv 2026`** **1D-Bench**: A Benchmark for Iterative UI Code Generation with Visual Feedback in Real-World. [[paper](https://arxiv.org/abs/2602.18548)] 📖
- **`DATE 2025`** **FVEval**: Understanding Language Model Capabilities in Formal Verification of Digital Hardware. [[paper](https://arxiv.org/abs/2410.23299)]
- **`NeurIPS 2025`** **SWE-smith**: Scaling Data for Software Engineering Agents. [[paper](https://arxiv.org/abs/2504.21798)] [[code](https://github.com/SWE-bench/SWE-smith)] [[project](https://swesmith.com)] 📖
- **`EMNLP 2025`** **WebMMU**: A Benchmark for Multimodal Multilingual Website Understanding and Code Generation. [[paper](https://aclanthology.org/2025.emnlp-main.1276/)] [[project](https://webmmu-paper.github.io/)] 📖
- **`ISSTA 2024`** **AutoCodeRover**: Autonomous Program Improvement. [[paper](https://doi.org/10.1145/3650212.3680384)] [[code](https://github.com/AutoCodeRoverSG/auto-code-rover)] 📖
- **`GRADES-NDA 2024`** A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases. [[paper](https://arxiv.org/abs/2311.07509)]

</details>

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-t-6"></a>

### Planning, Constraint Solving and World Modelling

| Benchmark | Venue | What it tests | Symbolic form | Scale | Links |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ACPBench Hard** | ICLR 2026 | Open-ended generative versions of ACPBench tasks | PDDL |  | [paper](https://arxiv.org/abs/2503.24378) [code](https://github.com/IBM/ACPBench) [project](https://ibm.github.io/ACPBench/) |
| **ChinaTravel** | ICLR 2026 | Chinese travel planning with DSL-based constraint verification | Domain-specific constraint language |  | [paper](https://arxiv.org/abs/2412.13682) [code](https://github.com/NJUAgent/ChinaTravel) |
| **DeepPlanning** | ACL 2026 | Long-horizon agentic planning with verifiable global constraints | Programmatic constraint checks |  | [paper](https://aclanthology.org/2026.acl-long.335/) |
| **ExeWorldBench** | arXiv 2026 | Code-based executable 3D world modelling | Executable programs |  | [paper](https://arxiv.org/abs/2610.15166) |
| **JOR-Bench** | arXiv 2026 | Japanese versions of five OR modelling benchmarks | LP / MILP | 1,319 problems | [paper](https://arxiv.org/abs/2607.16777) |
| **MM-OptBench** | NeurIPS 2026 | Multimodal optimisation modelling, solver-grounded | LP / MILP solver code |  | [paper](https://arxiv.org/abs/2605.12154) [code](https://github.com/ZhongLIFR/MM-OptBench) |
| **NeSy-Route** | ECCV 2026 | Constrained route planning in remote-sensing imagery | Symbolic constraints + solver |  | [paper](https://arxiv.org/abs/2603.16307) |
| **NL2PDDL-grounded** | arXiv 2026 | Grounded evaluation and repair of NL-to-PDDL problems | PDDL |  | [paper](https://arxiv.org/abs/2609.09898) |
| **OPT-Engine** | arXiv 2026 | Optimisation modelling with controllable complexity | LP / MILP |  | [paper](https://arxiv.org/abs/2601.19924) |
| **ORLoopBench** | ICML 2026 | Solver-in-the-loop infeasibility diagnosis and repair (IIS) | MILP |  | [paper](https://arxiv.org/abs/2601.21008) |
| **REALM-Bench** | KDD 2026 | Real-world multi-agent planning and scheduling problems | Scheduling constraints |  | [paper](https://arxiv.org/abs/2502.18836) |
| **SIMMER** | COLM 2026 | Latent failures of executable LLM plans checked with a world model | Executable plans + symbolic world model |  | [paper](https://arxiv.org/abs/2606.14574) |
| **TREK** | arXiv 2026 | Complex trip planning evaluation kit | Programmatic constraint checks |  | [paper](https://arxiv.org/abs/2607.26977) [code](https://github.com/TonyQJH/TREK-A-Travel-Reasoning-and-Evaluation-Kit-for-LLM-Agents-in-Complex-Trip-Planning) |
| **VeriTrip** | arXiv 2026 | Verifiable travel planning over unstructured web corpora | Programmatic constraint checks |  | [paper](https://arxiv.org/abs/2605.28683) |
| **Video2World** | arXiv 2026 | Coding agents build interactive simulators from embodied videos | Simulator code |  | [paper](https://arxiv.org/abs/2610.04432) |
| **VoxelCodeBench** | arXiv 2026 | 3D world modelling via code generation | Executable programs (voxel API) |  | [paper](https://arxiv.org/abs/2604.02580) |
| **ACPBench** | AAAI 2025 | 7 reasoning tasks on 13 PDDL domains (applicability, progression, reachability, ...) | PDDL |  | [paper](https://arxiv.org/abs/2410.05669) [code](https://github.com/IBM/ACPBench) [project](https://ibm.github.io/ACPBench/) |
| **AutoPlanBench** | ICAPS 2025 | Auto-converted PDDL domains to NL for LLM planning | PDDL |  | [paper](https://arxiv.org/abs/2311.09830) [code](https://github.com/minecraft-saar/autoplanbench) |
| **Blocksworld-MCP** | arXiv 2025 | Blocksworld planning and control through Model Context Protocol tools | Blocksworld simulation |  | [paper](https://arxiv.org/abs/2512.03955) |
| **CP-Bench** | arXiv 2025 | Constraint modelling from NL descriptions | MiniZinc / CPMpy / OR-Tools |  | [paper](https://arxiv.org/abs/2506.06052) |
| **Flex-TravelPlanner** | arXiv 2025 | Multi-turn, changing-constraint travel planning | Programmatic constraint checks |  | [paper](https://arxiv.org/abs/2506.04649) [code](https://github.com/juhyunohh/FlexTravelBench) |
| **IndustryOR** | Operations Research 2025 | Industrial OR modelling benchmark | LP/MILP (COPT/Pyomo code) | 100 problems | [paper](https://arxiv.org/abs/2405.17743) [code](https://github.com/Cardinal-Operations/ORLM) |
| **LogiPlan** | arXiv 2025 | Logical planning and relational reasoning over generated graphs | Relational graphs |  | [paper](https://arxiv.org/abs/2506.10527) |
| **LRM-vs-Planners** | arXiv 2025 | LLM reasoning models vs classical planners on PDDL tasks | PDDL |  | [paper](https://arxiv.org/abs/2507.23589) |
| **Mamo** | Findings NAACL 2025 | Mathematical modelling evaluated by solver outputs (ODE, LP/MILP) | ODEs / LP / MILP |  | [paper](https://aclanthology.org/2025.findings-naacl.146/) [code](https://github.com/FreedomIntelligence/Mamo) |
| **OptiBench** | ICLR 2025 | Optimisation modelling incl. nonlinear and tabular problems | Pyomo/solver code | 605 problems | [paper](https://arxiv.org/abs/2407.09887) [code](https://github.com/yangzhch6/PRIVATE-RS) |
| **ORThought** | arXiv 2025 | Logistics optimisation modelling | MILP |  | [paper](https://arxiv.org/abs/2508.14410) |
| **PDDL-capabilities** | arXiv 2025 | Evaluate LLM understanding and generation of PDDL | PDDL |  | [paper](https://arxiv.org/abs/2502.20175) |
| **Planetarium** | NAACL 2025 | NL to PDDL problem translation with equivalence checking | PDDL | 145k pairs | [paper](https://aclanthology.org/2025.naacl-long.560/) [code](https://github.com/BatsResearch/planetarium) |
| **PuzzlePlex** | arXiv 2025 | 15 deterministic/stochastic puzzles and games for reasoning and planning | Puzzle rules / game states |  | [paper](https://arxiv.org/abs/2510.06475) |
| **Robotouille** | ICLR 2025 | Asynchronous long-horizon planning in a cooking simulator | Symbolic state/action simulator |  | [paper](https://arxiv.org/abs/2502.05227) [code](https://github.com/portal-cornell/robotouille) |
| **TCP** | EMNLP 2025 | Temporal constraint-based planning | Temporal constraints |  | [paper](https://aclanthology.org/2025.emnlp-main.1142/) |
| **Text2World** | Findings ACL 2025 | Generate PDDL domain models from NL descriptions | PDDL |  | [paper](https://aclanthology.org/2025.findings-acl.1337/) [code](https://github.com/Aaron617/text2world) [project](https://text-to-world.github.io/) |
| **Text2Zinc** | arXiv 2025 | NL to MiniZinc models for satisfaction and optimisation | MiniZinc |  | [paper](https://arxiv.org/abs/2503.10642) |
| **TripTailor** | Findings ACL 2025 | Personalised travel planning | Constraints |  | [paper](https://aclanthology.org/2025.findings-acl.503/) [code](https://github.com/swxkfm/TripTailor) |
| **VLTL-Bench** | arXiv 2025 | Verifiable NL-to-LTL translation with grounding of atomic propositions | Linear temporal logic |  | [paper](https://arxiv.org/abs/2507.00877) |
| **AsyncHow** | ICML 2024 | Asynchronous plan reasoning (time-optimal parallel scheduling) | Directed acyclic task graphs |  | [paper](https://arxiv.org/abs/2402.02805) [code](https://github.com/fangru-lin/graph-llm-asynchow-plan) |
| **ByteSized32-State-Prediction** | ACL 2024 | Predict state transitions of text-game simulators | JSON object states |  | [paper](https://aclanthology.org/2024.acl-short.1/) [code](https://github.com/cognitiveailab/GPT-simulator) |
| **ComplexOR** | ICLR 2024 | Complex OR modelling problems | MILP / solver code |  | [paper](https://openreview.net/forum?id=HobyL1B9CZ) [code](https://github.com/xzymustbexzy/Chain-of-Experts) |
| **CWMB** | NeurIPS 2024 | Code World Models Benchmark: write Python simulators of RL environments | Python programs | 18 environments | [paper](https://arxiv.org/abs/2405.15383) [code](https://github.com/nicoladainese96/code-world-models) |
| **Embodied Agent Interface** | NeurIPS 2024 | Goal interpretation, subgoal decomposition, action sequencing, transition modelling | LTL goals / PDDL-style transition models |  | [paper](https://arxiv.org/abs/2410.07166) [code](https://github.com/embodied-agent-interface/embodied-agent-interface) [project](https://embodied-agent-interface.github.io/) |
| **NATURAL PLAN** | arXiv 2024 | Trip, meeting and calendar planning with constraints | Constraint satisfaction (NL-specified) |  | [paper](https://arxiv.org/abs/2406.04520) [code](https://github.com/google-deepmind/natural-plan) |
| **NLP4LP / OptiMUS** | ICML 2024 | Long optimisation problem descriptions to MILP models | MILP (Gurobi code) |  | [paper](https://arxiv.org/abs/2402.10172) [code](https://github.com/teshnizi/OptiMUS) |
| **NPHardEval** | ACL 2024 | Algorithmic problems across P / NP-complete / NP-hard classes | Combinatorial problem instances | 900 problems | [paper](https://aclanthology.org/2024.acl-long.225/) [code](https://github.com/casmlab/NPHardEval) |
| **PDDL domain generation** | ICAPS 2024 | Generate PDDL domains from NL | PDDL |  | [paper](https://arxiv.org/abs/2405.06650) [code](https://github.com/IBM/NL2PDDL) |
| **Plancraft** | arXiv 2024 | Minecraft crafting planning with handcrafted planner baseline | Symbolic crafting recipes |  | [paper](https://arxiv.org/abs/2412.21033) |
| **TimeArena** | ACL 2024 | Time-aware multitasking in textual simulation | Action/time constraints |  | [paper](https://aclanthology.org/2024.acl-long.215/) |
| **TravelPlanner** | ICML 2024 | Multi-constraint travel planning with tools | Hard/commonsense constraints (programmatic evaluators) | 1,225 queries | [paper](https://arxiv.org/abs/2402.01622) [code](https://github.com/OSU-NLP-Group/TravelPlanner) [project](https://osu-nlp-group.github.io/TravelPlanner/) |
| **Blocksworld (critical investigation)** | NeurIPS 2023 | Autonomous vs heuristic-guidance planning on Blocksworld and obfuscated variants | PDDL |  | [paper](https://arxiv.org/abs/2305.15771) [code](https://github.com/karthikv792/LLMs-Planning) |
| **ByteSized32** | EMNLP 2023 | Generate text-game world models as Python programs | Python programs | 32 games | [paper](https://aclanthology.org/2023.emnlp-main.830/) [code](https://github.com/cognitiveailab/BYTESIZED32) |
| **NL2TL** | EMNLP 2023 | NL to signal/linear temporal logic translation dataset | STL / LTL | 28k pairs | [paper](https://aclanthology.org/2023.emnlp-main.985/) [code](https://github.com/yongchao98/NL2TL) |
| **PlanBench** | NeurIPS 2023 | Plan generation/verification on IPC domains incl. Mystery Blocksworld | PDDL (validated with VAL) |  | [paper](https://arxiv.org/abs/2206.10498) [code](https://github.com/karthikv792/LLMs-Planning) |
| **NL4Opt** | NeurIPS 2022 Competition Track | NL to LP formulation (entity recognition + formulation) | Linear programs |  | [paper](https://arxiv.org/abs/2303.08233) [code](https://github.com/nl4opt/nl4opt-competition) [project](https://nl4opt.github.io/) |
| **ALFWorld** | ICLR 2021 | Text-based household tasks aligned with ALFRED (PDDL-backed) | PDDL (TextWorld engine) |  | [paper](https://arxiv.org/abs/2010.03768) [code](https://github.com/alfworld/alfworld) [project](https://alfworld.github.io/) |

<details><summary>Methods and analyses evaluated on these tasks</summary>

- **`ACL 2026`** **TravelBench**: Beyond Itinerary Planning—A Real-World Benchmark for Multi-Turn and Tool-Using Travel Tasks. [[paper](https://aclanthology.org/2026.acl-long.1347/)] [[code](https://github.com/small-xiangcheng/TravelBench)] 📖
- **`ICML 2026`** **DecoVer**: A Decompose-and-Verify Neuro-Symbolic Framework for Embodied Task Planning with BC+. [[paper](https://icml.cc/virtual/2026/poster/63653)] 📖
- **`ICML 2026`** **MINT**: Minimal Information Neuro-Symbolic Tree for Objective-Driven Knowledge-Gap Reasoning and Active Elicitation. [[paper](https://arxiv.org/abs/2602.05048)] 📖
- **`TMLR 2025`** A Systematic Evaluation of the Planning and Scheduling Abilities of the Reasoning Model o1. [[paper](https://openreview.net/forum?id=FkKBxp0FhR)] 📖
- **`NAACL 2025`** Large Language Models Can Solve Real-World Planning Rigorously with Formal Verification Tools. [[paper](https://aclanthology.org/2025.naacl-long.176/)] [[code](https://github.com/yih301/LLM_Formal_Travel_Planner)] 📖
- **`ICCV 2025`** **WorldScore**: A Unified Evaluation Benchmark for World Generation. [[paper](https://arxiv.org/abs/2504.00983)] [[code](https://github.com/haoyi-duan/WorldScore)] [[project](https://haoyi-duan.github.io/WorldScore/)] 📖
- **`CLICIT Workshop 2025`** **The OuLiBench Benchmark**: Formal Constraints as a Lens into LLM Linguistic Competence. [[paper](https://aclanthology.org/2025.clicit-1.14/)]
- **`arXiv 2025`** A Roadmap to Guide the Integration of LLMs in Hierarchical Planning. [[paper](https://arxiv.org/abs/2501.08068)] [[code](https://github.com/Corkiray/HTN-LLM)]
- **`arXiv 2025`** **WorldModelBench**: Judging Video Generation Models As World Models. [[paper](https://arxiv.org/abs/2502.20694)] 📖
- **`NeurIPS 2024`** **LogiCity**: Advancing Neuro-Symbolic AI with Abstract Urban Simulation. [[paper](https://arxiv.org/abs/2411.00773)]
- **`ICLR 2024`** **LoTa-Bench**: Benchmarking Language-oriented Task Planners for Embodied Agents. [[paper](https://arxiv.org/abs/2402.08178)] [[code](https://github.com/lbaa2022/LLMTaskPlanning)]
- **`arXiv 2024`** Exploring and Benchmarking the Planning Capabilities of Large Language Models. [[paper](https://arxiv.org/abs/2406.13094)]
- **`arXiv 2024`** **FCoReBench**: Can Large Language Models Solve Challenging First-Order Combinatorial Reasoning Problems?. [[paper](https://arxiv.org/abs/2402.02611)]
- **`arXiv 2024`** Generating consistent PDDL domains with Large Language Models. [[paper](https://arxiv.org/abs/2404.07751)] 📖
- **`arXiv 2023`** Can Large Language Models be Good Path Planners? A Benchmark and Investigation on Spatial-temporal Reasoning. [[paper](https://arxiv.org/abs/2310.03249)] [[code](https://github.com/MohamedAghzal/llms-as-path-planners)]
- **`arXiv 2023`** **MinePlanner**: A Benchmark for Long-Horizon Planning in Large Minecraft Worlds. [[paper](https://arxiv.org/abs/2312.12891)] [[code](https://github.com/IretonLiu/mine-pddl)]
- **`ICLR 2020`** Making Efficient Use of Demonstrations to Solve Hard Exploration Problems. [[paper](https://arxiv.org/abs/1909.01387)] [[code](https://github.com/tensorflow/tensor2tensor)]

</details>

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p"></a>

---

## <img src="assets/nav/icon-p.png" height="30" align="top" alt=""> Applications

> Systems where several reasoning abilities must work together under real constraints on correctness, cost and human oversight.

<a id="sec-p-1"></a>

### Scientific Discovery and Formal Knowledge

- **`ICML 2026`** **AutoVSR**: Automatic Visual-to-Symbolic Reasoning for Symbolic Expression Generation from Circuit Schematic. [[paper](https://arxiv.org/abs/2607.11338)] [[code](https://github.com/LongfeiLi1/AutoVSR)] 📖
- **`ICLR 2026`** **MolecularIQ**: Characterizing Chemical Reasoning Capabilities Through Symbolic Verification on Molecular Graphs. [[paper](https://arxiv.org/abs/2601.15279)]
- **`AAAI 2026`** **Orchestrating Symbolic and Sub-Symbolic Reasoning**: A Multi-Agent LLM Framework for Complex Scientific Problem-Solving. [[paper](https://openreview.net/forum?id=CQFoyzGQra)]
- **`Anthropic 2026`** Formalizing Fermat's Last Theorem. [[paper](https://www.anthropic.com/research/formalizing-fermats-last-theorem)] 📖
- **`OpenAI 2026`** Ten Advances in Mathematics and Theoretical Computer Science. [[paper](https://cdn.openai.com/pdf/ten-proofs-oai.pdf)] 📖
- **`PNAS 2025`** Automating alloy design and discovery with physics-aware multimodal multiagent AI. [[paper](https://doi.org/10.1073/pnas.2414074122)]
- **`ICML 2025`** **CogFunSearch**: Discovering Symbolic Cognitive Models from Human and Animal Behavior. [[paper](https://doi.org/10.1101/2025.02.05.636732)]
- **`Findings of NAACL 2025`** Hypothesis Generation for Materials Discovery and Design Using Goal-Driven and Constraint-Guided LLM Agents. [[paper](https://arxiv.org/abs/2501.13299)]
- **`Nat. Mach. Intell. 2024`** **ChemCrow**: Augmenting large language models with chemistry tools. [[paper](https://arxiv.org/abs/2304.05376)]
- **`EMNLP 2024`** **SciAgent**: Tool-augmented Language Models for Scientific Reasoning. [[paper](https://arxiv.org/abs/2402.11451)]
- **`ICML 2024`** **StructChem**: Structured Chemistry Reasoning with Large Language Models. [[paper](https://arxiv.org/abs/2311.09656)] [[code](https://github.com/ozyyshr/structchem)]
- **`arXiv 2024`** **SciAgents**: Automating scientific discovery through multi-agent intelligent graph reasoning. [[paper](https://arxiv.org/abs/2409.05556)]
- **`Nature 2023`** **Coscientist**: Autonomous chemical research with large language models. [[paper](https://doi.org/10.1038/s41586-023-06792-0)]
- **`arXiv 2023`** **BioPlanner**: Automatic Evaluation of LLMs on Protocol Planning in Biology. [[paper](https://arxiv.org/abs/2310.10632)] [[code](https://github.com/bioplanner/bioplanner)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p-2"></a>

### Medicine and Healthcare

- **`COLM 2026`** **BiomedSQL**: Text-to-SQL for Scientific Reasoning on Biomedical Knowledge Bases. [[paper](https://arxiv.org/abs/2505.20321)] [[code](https://github.com/nih-card/biomedsql)]
- **`ICML 2026`** **GLEAN**: Guideline-Grounded Evidence Accumulation for High-Stakes Agent Verification. [[paper](https://arxiv.org/abs/2603.02798)]
- **`arXiv 2026`** **PolicyGuard**: From Organizational Policies to Neuro-Symbolic Compliance Review Engines. [[paper](https://arxiv.org/abs/2606.32004)] 📖
- **`ACL 2025`** **HyKGE**: A Hypothesis Knowledge Graph Enhanced RAG Framework for Accurate and Reliable Medical LLMs Responses. [[paper](https://aclanthology.org/2025.acl-long.580)]
- **`npj Digital Medicine 2025`** Large language model agents can use tools to perform clinical calculations. [[paper](https://doi.org/10.1038/s41746-025-01475-8)]
- **`JMIR AI 2025`** **DR.KNOWS**: Leveraging Medical Knowledge Graphs Into Large Language Models for Diagnosis Prediction: Design and Application Study. [[paper](https://arxiv.org/abs/2308.14321)]
- **`AAAI 2025`** **MDD-5k**: A New Diagnostic Conversation Dataset for Mental Disorders Synthesized via Neuro-Symbolic LLM Agents. [[paper](https://arxiv.org/abs/2408.12142)]
- **`EMNLP 2025`** **Med-PRM**: Medical Reasoning Models with Stepwise, Guideline-verified Process Rewards. [[paper](https://arxiv.org/abs/2506.11474)] [[code](https://github.com/eth-medical-ai-lab/Med-PRM)] [[project](https://med-prm.github.io/)]
- **`COLING 2025`** **MedEx**: Enhancing Medical Question-Answering with First-Order Logic based Reasoning and Knowledge Injection. [[paper](https://aclanthology.org/2025.coling-main.649)]
- **`WWW 2025`** **MedRAG**: Enhancing Retrieval-augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot. [[paper](https://arxiv.org/abs/2502.04413)] [[code](https://github.com/SNOWTEAM2023/MedRAG)]
- **`Communications Medicine 2025`** Neuro-symbolic AI for auditable cognitive information extraction from medical reports. [[paper](https://doi.org/10.1038/s43856-025-01194-x)]
- **`ICLR 2025`** **KARE**: Reasoning-Enhanced Healthcare Predictions with Knowledge Graph Community Retrieval. [[paper](https://arxiv.org/abs/2410.04585)]
- **`arXiv 2025`** **MedKGent**: a large language model agent framework for constructing temporally evolving medical knowledge graph. [[paper](https://arxiv.org/abs/2508.12393)]
- **`arXiv 2025`** **MedReason**: Eliciting Factual Medical Reasoning Steps in LLMs via Knowledge Graphs. [[paper](https://arxiv.org/abs/2504.00993)] [[code](https://github.com/UCSC-VLAA/MedReason)]
- **`BIBM 2024`** **ArgMed-Agents**: Explainable Clinical Decision Reasoning with LLM Disscusion via Argumentation Schemes. [[paper](https://arxiv.org/abs/2403.06294)]
- **`EMNLP 2024`** **EHRAgent**: Code Empowers Large Language Models for Few-shot Complex Tabular Reasoning on Electronic Health Records. [[paper](https://arxiv.org/abs/2401.07128)]
- **`Bioinformatics 2024`** **GeneGPT**: Augmenting Large Language Models with Domain Tools for Improved Access to Biomedical Information. [[paper](https://arxiv.org/abs/2304.09667)] [[code](https://github.com/ncbi/GeneGPT)]
- **`NeurIPS 2024 Datasets and Benchmarks 2024`** **MedCalc-Bench**: Evaluating Large Language Models for Medical Calculations. [[paper](https://arxiv.org/abs/2406.12036)] [[code](https://github.com/ncbi-nlp/medcalc-bench)]
- **`arXiv 2024`** **AgentMD**: Empowering Language Agents for Risk Prediction with Large-Scale Clinical Tool Learning. [[paper](https://arxiv.org/abs/2402.13225)]
- **`arXiv 2024`** **Medical Graph RAG**: Towards Safe Medical Large Language Model via Graph Retrieval-Augmented Generation. [[paper](https://arxiv.org/abs/2408.04187)]
- **`Scientific Data 2023`** **BioASQ-QA**: A manually curated corpus for Biomedical Question Answering. [[paper](https://doi.org/10.1038/s41597-023-02068-4)] [[project](http://bioasq.org)] 📖
- **`IEEE International Conference on Bioinformatics and Biomedicine 2023`** Integrating Automated Knowledge Extraction with Large Language Models for Explainable Medical Decision-Making. [[paper](https://doi.org/10.1109/BIBM58861.2023.10385557)]
- **`arXiv 2023`** Coupling Symbolic Reasoning with Language Modeling for Efficient Longitudinal Understanding of Unstructured Electronic Medical Records. [[paper](https://arxiv.org/abs/2308.03360)]
- **`Applied Sciences 2021`** **MedQA**: What Disease Does This Patient Have? A Large-Scale Open Domain Question Answering Dataset from Medical Exams. [[paper](https://arxiv.org/abs/2009.13081)] [[code](https://github.com/jind11/MedQA)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p-3"></a>

### Finance

- **`AAAI 2026`** Language Models and Logic Programs for Trustworthy Tax Reasoning. [[paper](https://arxiv.org/abs/2508.21051)]
- **`Scientific Reports 2026`** Neuro-symbolic constraint verification for LLM-driven internet finance transaction execution. [[paper](https://doi.org/10.1038/s41598-026-65233-w)]
- **`arXiv 2026`** **VeriFin**: A Neurosymbolic Framework for Verifying LLM-Generated Financial Claims. [[paper](https://arxiv.org/abs/2608.10213)] 📖
- **`AIware 2025`** **Neuro-Symbolic Compliance**: Integrating LLMs and SMT Solvers for Automated Financial Legal Analysis. [[paper](https://doi.org/10.1109/AIware69974.2025.00010)] 📖
- **`arXiv 2025`** **AlphaAgent**: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay. [[paper](https://arxiv.org/abs/2502.16789)]
- **`arXiv 2025`** **Navigating the Alpha Jungle**: An LLM-Powered MCTS Framework for Formulaic Factor Mining. [[paper](https://arxiv.org/abs/2505.11122)]
- **`ACL 2024`** **BizBench**: A Quantitative Reasoning Benchmark for Business and Finance. [[paper](https://arxiv.org/abs/2311.06602)]
- **`ACL 2024`** **DocMath-Eval**: Evaluating Math Reasoning Capabilities of LLMs in Understanding Long and Specialized Documents. [[paper](https://arxiv.org/abs/2311.09805)] [[code](https://github.com/yale-nlp/docmath-eval)]
- **`ACL 2024`** **FinanceMath**: Knowledge-Intensive Math Reasoning in Finance Domains. [[paper](https://arxiv.org/abs/2311.09797)] [[code](https://github.com/yale-nlp/knowledgemath)]
- **`SIGMOD 2024`** **FinSQL**: Model-Agnostic LLMs-based Text-to-SQL Framework for Financial Analysis. [[paper](https://arxiv.org/abs/2401.10506)]
- **`ICSE 2024`** **GPTScan**: Detecting Logic Vulnerabilities in Smart Contracts by Combining GPT with Program Analysis. [[paper](https://arxiv.org/abs/2308.03314)]
- **`ICAIF 2024`** **TAT-LLM**: A Specialized Language Model for Discrete Reasoning over Tabular and Textual Data. [[paper](https://arxiv.org/abs/2401.13223)]
- **`EMNLP 2021`** **FinQA**: A Dataset of Numerical Reasoning over Financial Data. [[paper](https://aclanthology.org/2021.emnlp-main.300/)] [[code](https://github.com/czyssrs/FinQA)] 📖

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p-4"></a>

### Law and Regulation

- **`FAccT 2026`** A Neuro-Symbolic Framework for Legal Accountability in Public-Sector AI. [[paper](https://doi.org/10.1145/3805689.3812335)] 📖
- **`ACL 2026`** **Accurate Legal Reasoning at Scale**: Neuro-Symbolic Offloading and Structural Auditability for Robust Legal Adjudication. [[paper](https://arxiv.org/abs/2605.02472)]
- **`AAAI 2026`** Where Do Weights Come From? Weighting and Weighing by LLMs and Formal Argumentation in Discretionary Judicial Reasoning. [[paper](https://openreview.net/forum?id=Ob9A7NusFQ)]
- **`arXiv 2026`** **Structured Four-Stage Legal Translation**: From Natural-Language Traffic Rules to PROLOG. [[paper](https://arxiv.org/abs/2609.20334)]
- **`Artificial Intelligence and Law 2025`** An LLMs-based neuro-symbolic legal judgment prediction framework for civil cases. [[paper](https://openreview.net/forum?id=4565DzcZwk)]
- **`arXiv 2025`** **Elevating Legal LLM Responses**: Harnessing Trainable Logical Structures and Semantic Knowledge with Legal Reasoning. [[paper](https://arxiv.org/abs/2502.07912)]
- **`arXiv 2025`** **Towards Robust Legal Reasoning**: Harnessing Logical LLMs in Law. [[paper](https://arxiv.org/abs/2502.17638)]
- **`arXiv 2025`** Towards Trustworthy Legal AI through LLM Agents and Formal Reasoning. [[paper](https://arxiv.org/abs/2511.21033)]
- **`LREC 2024`** Logic Rules as Explanations for Legal Case Retrieval. [[paper](https://arxiv.org/abs/2403.01457)]
- **`ICAIL 2023`** Can GPT-3 Perform Statutory Reasoning?. [[paper](https://arxiv.org/abs/2302.06100)]
- **`NeurIPS 2023 Datasets and Benchmarks 2023`** **LegalBench**: A Collaboratively Built Benchmark for Measuring Legal Reasoning in Large Language Models. [[paper](https://arxiv.org/abs/2308.11462)] [[code](https://github.com/HazyResearch/legalbench)] 📖
- **`arXiv 2023`** **Legal Syllogism Prompting**: Teaching Large Language Models for Legal Judgment Prediction. [[paper](https://arxiv.org/abs/2307.08321)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p-5"></a>

### Robotics and Embodied Agents

- **`ICRA 2026`** **As You Wish**: Mission Planning with Formal Verification using LLMs in Precision Agriculture. [[paper](https://arxiv.org/abs/2606.18519)] 📖
- **`ICML 2026`** **CaP-X**: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation. [[paper](https://arxiv.org/abs/2603.22435)]
- **`NeurIPS 2026`** **Causal-Geo**: Neuro-Symbolic Spatial Grounding for Situated Agent Planning. [[paper](https://openreview.net/forum?id=642y9PfzJm)]
- **`CVPR 2026`** Cross-Domain Demo-to-Code via Neurosymbolic Counterfactual Reasoning. [[paper](https://arxiv.org/abs/2603.18495)]
- **`ICML 2026`** **NeurVLA**: Unleashing Failure-Handling Capability of Vision-Language-Action Models via Neural-Symbolic Reasoning. [[paper](https://openreview.net/forum?id=V0OaAHqBUy)] 📖
- **`NeurIPS 2026`** **NS-VLA**: Towards Neuro-Symbolic Vision-Language-Action Models. [[paper](https://arxiv.org/abs/2603.09542)]
- **`RA-L 2026`** **RoboGuard**: Safety Guardrails for LLM-Enabled Robots. [[paper](https://arxiv.org/abs/2503.07885)]
- **`arXiv 2026`** Agentic Neuro-Symbolic Planning and Commissioning for Human-in-the-Loop Industrial Robotics with Digital Twins. [[paper](https://arxiv.org/abs/2606.08214)] 📖
- **`CVPR 2025`** **Code-as-Monitor**: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection. [[paper](https://arxiv.org/abs/2412.04455)]
- **`IROS 2025`** **Code-as-Symbolic-Planner**: Foundation Model-Based Robot Planning via Symbolic Code Generation. [[paper](https://arxiv.org/abs/2503.01700)]
- **`IJCAI 2025`** **Code-BT**: A Code-Driven Approach to Behavior Tree Generation for Robot Tasks Planning with Large Language Models. [[paper](https://doi.org/10.24963/ijcai.2025/980)]
- **`IJRR 2025`** **LLM-GROP**: Visually Grounded Robot Task and Motion Planning with Large Language Models. [[paper](https://doi.org/10.1177/02783649251378196)] 📖
- **`NeurIPS 2025`** **Towards Reliable Code-as-Policies**: A Neuro-Symbolic Framework for Embodied Task Planning. [[paper](https://arxiv.org/abs/2510.21302)]
- **`IEEE Access 2024`** **ChatGPT for Robotics**: Design Principles and Model Abilities. [[paper](https://arxiv.org/abs/2306.17582)] [[code](https://github.com/microsoft/promptcraft-robotics)]
- **`ICML 2024`** **RoboCodeX**: Multimodal Code Generation for Robotic Behavior Synthesis. [[paper](https://arxiv.org/abs/2402.16117)]
- **`IROS 2024`** **SMART-LLM**: Smart Multi-Agent Robot Task Planning using Large Language Models. [[paper](https://arxiv.org/abs/2309.10062)] [[code](https://github.com/smartlab-purdue/smart-llm)]
- **`NeurIPS 2023`** **Demo2Code**: From Summarizing Demonstrations to Synthesizing Code via Extended Chain-of-Thought. [[paper](https://arxiv.org/abs/2305.16744)] [[code](https://github.com/portal-cornell/demo2code)]
- **`ICRA 2023`** **ProgPrompt**: Generating Situated Robot Task Plans using Large Language Models. [[paper](https://arxiv.org/abs/2209.11302)] [[code](https://github.com/NVlabs/progprompt-vh)] 📖
- **`CoRL 2023`** **VoxPoser**: Composable 3D Value Maps for Robotic Manipulation with Language Models. [[paper](https://arxiv.org/abs/2307.05973)] [[code](https://github.com/huangwl18/voxposer)]
- **`arXiv 2023`** **Instruct2Act**: Mapping Multi-modality Instructions to Robotic Actions with Large Language Model. [[paper](https://arxiv.org/abs/2305.11176)] [[code](https://github.com/opengvlab/instruct2act)]
- **`IEEE RA-L 2022`** **TMOC**: Learning to Ground Objects for Robot Task and Motion Planning. [[paper](https://doi.org/10.1109/LRA.2022.3157566)] 📖
- **`arXiv 2022`** **Code as Policies**: Language Model Programs for Embodied Control. [[paper](https://arxiv.org/abs/2209.07753)] [[code](https://github.com/google-research/google-research)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p-6"></a>

### Education and Tutoring

- **`AIED 2026`** **FoundationalASSIST**: Dataset for Foundational Knowledge Tracing & Pedagogical Grounding of Large Language Models. [[paper](https://doi.org/10.1007/978-3-032-29755-6_36)] 📖
- **`Information Fusion 2026`** LLM supporting knowledge tracing leveraging global subject and student specific knowledge graphs. [[paper](https://doi.org/10.1016/j.inffus.2025.103577)]
- **`EMNLP 2025`** **MathTutorBench**: A Benchmark for Measuring Open-ended Pedagogical Capabilities of LLM Tutors. [[paper](https://aclanthology.org/2025.emnlp-main.11/)] [[code](https://github.com/eth-lre/mathtutorbench)] [[project](https://eth-lre.github.io/mathtutorbench)] 📖
- **`Findings of ACL 2025`** **Training Turn-by-Turn Verifiers for Dialogue Tutoring Agents**: The Curious Case of LLMs as Your Coding Tutors. [[paper](https://arxiv.org/abs/2502.13311)] [[code](https://github.com/iwangjian/Coding-Tutor)]
- **`arXiv 2025`** Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025. [[paper](https://arxiv.org/abs/2508.01263)] [[project](https://sites.google.com/view/trns-ai/challenge/)] 📖
- **`arXiv 2025`** **GraphMASAL**: A Graph-based Multi-Agent System for Adaptive Learning. [[paper](https://arxiv.org/abs/2511.11035)] 📖
- **`arXiv 2025`** **LeanTutor**: Towards a Verified AI Mathematical Proof Tutor. [[paper](https://arxiv.org/abs/2506.08321)]
- **`arXiv 2025`** **TutorBench**: A Benchmark To Assess Tutoring Capabilities Of Large Language Models. [[paper](https://arxiv.org/abs/2510.02663)] 📖
- **`arXiv 2024`** Stepwise Verification and Remediation of Student Reasoning Errors with Large Language Model Tutors. [[paper](https://arxiv.org/abs/2407.09136)] [[code](https://github.com/eth-lre/verify-then-generate)] [[project](https://eth-lre.github.io/verify-then-generate/)]
- **`EDM 2023`** **PyFiXV**: Generating High-Precision Feedback for Programming Syntax Errors using Large Language Models. [[paper](https://arxiv.org/abs/2302.04662)] [[code](https://github.com/machine-teaching-group/edm2023_pyfixv)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-p-7"></a>

### Enterprise Knowledge and Structured Reasoning

- **`ICML 2026`** **Beyond Text-to-SQL**: Can LLMs Really Debug Enterprise ETL SQL?. [[paper](https://arxiv.org/abs/2601.18119)]
- **`ICML 2026`** **EnterpriseOps-Gym**: Environments and Evaluations for Stateful Agentic Planning and Tool Use in Enterprise Settings. [[paper](https://arxiv.org/abs/2603.13594)] [[code](https://github.com/ServiceNow/EnterpriseOps-Gym)] [[project](https://enterpriseops-gym.github.io/)]
- **`Journal of Intelligent Manufacturing 2026`** **Natural language-driven production planning**: integrating large language models with automatic simulation model generation in manufacturing systems. [[paper](https://doi.org/10.1007/s10845-025-02732-z)]
- **`NeurIPS 2026`** **Programmatic Reasoning with Structural Schema**: A Unified Framework for Multi-Table Inference. [[paper](https://openreview.net/forum?id=lqGHZL1TSK)]
- **`Microsoft 2026`** Create a Fabric Data Agent. [[paper](https://learn.microsoft.com/en-us/fabric/data-science/how-to-create-data-agent)] 📖
- **`Databricks 2026`** Genie Ontology. [[paper](https://docs.databricks.com/aws/en/genie/genie-ontology)] 📖
- **`Palantir 2026`** **Palantir Platform Overview**: The Ontology. [[paper](https://www.palantir.com/docs/foundry/platform-overview)] 📖
- **`PVLDB 2025`** **Beyond Quacking**: Deep Integration of Language Models and RAG into DuckDB. [[paper](https://arxiv.org/abs/2504.01157)]
- **`ICML 2025`** **GuardAgent**: Safeguard LLM Agents via Knowledge-Enabled Reasoning. [[paper](https://arxiv.org/abs/2406.09187)]
- **`Findings of ACL 2025`** LLM-Symbolic Integration for Robust Temporal Tabular Reasoning. [[paper](https://arxiv.org/abs/2506.05746)]
- **`Information Fusion 2025`** **MILA**: Ontology Matching with Large Language Models and Prioritized Depth-First Search. [[paper](https://arxiv.org/abs/2501.11441)]
- **`ICLR 2025`** **R2-Guard**: Robust Reasoning Enabled LLM Guardrail via Knowledge-Enhanced Logical Reasoning. [[paper](https://arxiv.org/abs/2407.05557)] [[code](https://github.com/kangmintong/R-2-Guard)]
- **`ICML 2025`** **ShieldAgent**: Shielding Agents via Verifiable Safety Policy Reasoning. [[paper](https://arxiv.org/abs/2503.22738)] [[project](https://shieldagent-aiguard.github.io/)]
- **`Findings of NAACL 2025`** **TART**: An Open-Source Tool-Augmented Framework for Explainable Table-based Reasoning. [[paper](https://arxiv.org/abs/2409.11724)]
- **`EMNLP 2025`** **Weaver**: Interweaving SQL and LLM for Table Reasoning. [[paper](https://arxiv.org/abs/2505.18961)]
- **`arXiv 2025`** **AgentSpec**: Customizable Runtime Enforcement for Safe and Reliable LLM Agents. [[paper](https://arxiv.org/abs/2503.18666)]
- **`ICML 2024`** **InfiAgent-DABench**: Evaluating Agents on Data Analysis Tasks. [[paper](https://arxiv.org/abs/2401.05507)]
- **`Findings of EMNLP 2024`** **NormTab**: Improving Symbolic Reasoning in LLMs Through Tabular Data Normalization. [[paper](https://arxiv.org/abs/2406.17961)] [[code](https://github.com/mahadi-nahid/NormTab)]
- **`arXiv 2024`** **BEAVER**: An Enterprise Benchmark for Text-to-SQL. [[paper](https://arxiv.org/abs/2409.02038)]
- **`arXiv 2024`** Jailbreaking Large Language Models with Symbolic Mathematics. [[paper](https://arxiv.org/abs/2409.11445)]
- **`arXiv 2024`** **TabSQLify**: Enhancing Reasoning Capabilities of LLMs Through Table Decomposition. [[paper](https://arxiv.org/abs/2404.10150)] [[code](https://github.com/mahadi-nahid/TabSQLify)]
- **`ISWC 2023`** **LLMs4OL**: Large Language Models for Ontology Learning. [[paper](https://arxiv.org/abs/2307.16648)] [[code](https://github.com/hamedbabaei/llms4ol)]
- **`NeurIPS 2023`** **SheetCopilot**: Bringing Software Productivity to the Next Level through Large Language Models. [[paper](https://arxiv.org/abs/2305.19308)]
- **`ISWC 2023`** **Text2KGBench**: A Benchmark for Ontology-Driven Knowledge Graph Generation from Text. [[paper](https://arxiv.org/abs/2308.02357)]
- **`arXiv 2023`** **Data-Copilot**: Bridging Billions of Data and Humans with Autonomous Workflow. [[paper](https://arxiv.org/abs/2306.07209)] [[code](https://github.com/zwq2018/data-copilot)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

<a id="sec-f"></a>

---

## <img src="assets/nav/icon-f.png" height="30" align="top" alt=""> Faithfulness, Verification and Open Questions

> Analyses, critiques and position papers on what symbolic structure actually guarantees, when reasoning traces are faithful, and what role symbolic systems should keep as models get stronger.

- **`ICML 2026`** **A Positive Case for Faithfulness**: Explanations Help Predict Model Behavior. [[paper](https://arxiv.org/abs/2602.02639)] [[code](https://github.com/HarryMayne/faithfulness)] 📖
- **`EACL 2026`** Adaptive LLM-Symbolic Reasoning via Dynamic Logical Solver Composition. [[paper](https://arxiv.org/abs/2510.06774)] 📖
- **`ACL 2026`** **BioProAgent**: Neuro-Symbolic Grounding for Constrained Scientific Planning. [[paper](https://aclanthology.org/2026.acl-long.1981/)] [[code](https://github.com/YuyangSunshine/bioproagent)] [[project](https://yuyangsunshine.github.io/BioPro-Project)] 📖
- **`ICML 2026`** Chain-of-Thought Reasoning In The Wild Is Not Always Faithful. [[paper](https://arxiv.org/abs/2503.08679)]
- **`ICML 2026`** **DisjunctiveNet**: Neural Symbolic Learning via Differentiable Convexified Optimization Layers. [[paper](https://arxiv.org/abs/2605.30456)] [[code](https://github.com/li-group/DisjunctiveNet.jl)] 📖
- **`ICML 2026`** **APEIRIA**: Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs. [[paper](https://arxiv.org/abs/2606.01215)] [[code](https://github.com/oceanflowlab/APEIRIA)] 📖
- **`ICLR 2026`** **FaithCoT-Bench**: Benchmarking Instance-Level Faithfulness of Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2510.04040)] [[code](https://github.com/se7esx/FaithCoT-BENCH)] 📖
- **`NeurIPS 2026`** **ITPEval**: Benchmarking Formal Translation Across Interactive Theorem Provers. [[paper](https://arxiv.org/abs/2607.19407)] [[code](https://github.com/lean-dojo/ITPEval)] 📖
- **`ACL 2026`** **Logical Phase Transitions**: Understanding Collapse in LLM Logical Reasoning. [[paper](https://arxiv.org/abs/2601.02902)] [[code](https://github.com/AI4SS/Logical-Phase-Transitions)]
- **`COLM 2026`** **Meta-Harness**: End-to-End Optimization of Model Harnesses. [[paper](https://arxiv.org/abs/2603.28052)] [[project](https://yoonholee.com/meta-harness/)] 📖
- **`Findings of ACL 2026`** **NSF-CoT**: Neuro-Symbolic Formal Verification of Chain-of-Thought Faithfulness in Contextual Question Answering. [[paper](https://aclanthology.org/2026.findings-acl.516/)] 📖
- **`ICML 2026`** **Position**: Certified Correctness in Neural Constraint Reasoning Requires Symbolic Integration. [[paper](https://arxiv.org/abs/2608.14569)]
- **`NeurIPS 2026`** **Position**: Neurosymbolic AI is a strong technical foundation for trustworthy, deployable AI by design. [[paper](https://openreview.net/forum?id=oqZudlhgoi)]
- **`ICLR 2026`** Reinforcement Learning with Verifiable Rewards Implicitly Incentivizes Correct Reasoning in Base LLMs. [[paper](https://arxiv.org/abs/2506.14245)]
- **`ICML 2026`** **Spurious Rewards**: Rethinking Training Signals in RLVR. [[paper](https://arxiv.org/abs/2506.10947)] [[code](https://github.com/ruixin31/spurious_rewards)]
- **`JAIR 2026`** **Symbol Grounding in Neuro-Symbolic AI**: A Gentle Introduction to Reasoning Shortcuts. [[paper](https://arxiv.org/abs/2510.14538)]
- **`NeurIPS 2026`** The Road to Generalizable Neuro-Symbolic Learning Should be Paved with Foundation Models. [[paper](https://arxiv.org/abs/2505.24874)] [[code](https://github.com/adaminsky/nesy_prompting)]
- **`Expert Systems with Applications 2026`** Uncertainty-Aware Neural-Symbolic Task Planning with Balanced Exploration and Execution for Domestic Service Robot. [[paper](https://doi.org/10.1016/j.eswa.2026.132962)] 📖
- **`ICLR 2026`** **VeriCoT**: Neuro-symbolic Chain-of-Thought Validation via Logical Consistency Checks. [[paper](https://arxiv.org/abs/2511.04662)] 📖
- **`KDD 2026 Workshop`** **LLM-as-Code**: Agentic Programming for Agent Harness. [[paper](https://arxiv.org/abs/2606.15874)] [[code](https://github.com/FuzzyKuji/OpenProgram)] 📖
- **`arXiv 2026`** **AutoMem**: A Text-Gradient Recursive Self-Improvement Framework for Automated Memory Architectures Search. [[paper](https://arxiv.org/abs/2608.14621)] [[code](https://github.com/ECNU-ICALK/AutoMem)] 📖
- **`arXiv 2026`** **Beyond Compilation**: Evaluating Faithful Natural-Language-to-Lean Statement Formalization. [[paper](https://arxiv.org/abs/2606.31002)] [[code](https://github.com/grenadeComing/beyond-compilation)] 📖
- **`arXiv 2026`** Can Agent Memory Systems Track Evolving State?. [[paper](https://arxiv.org/abs/2608.19652)] 📖
- **`arXiv 2026`** **Delphi**: A Neuro-Symbolic Framework for Individualized, Safe and Interpretable Treatment Recommendation. [[paper](https://ojs.aaai.org/index.php/AAAI/article/view/39016)] 📖
- **`arXiv 2026`** **Don't Make Models Guess Security and Safety**: Symbolic Guardrails for Domain-Specific AI Agents. [[paper](https://arxiv.org/abs/2604.15579)] [[code](https://github.com/hyn0027/agent-symbolic-guardrails)] 📖
- **`arXiv 2026`** **EvoArena**: Tracking Memory Evolution for Robust LLM Agents in Dynamic Environments. [[paper](https://arxiv.org/abs/2606.13681)] 📖
- **`arXiv 2026`** **Harness-Bench**: Evaluating Agent Harnesses across Models and Realistic Workflows. [[paper](https://arxiv.org/abs/2605.27922)] [[code](https://github.com/Qihoo360/harness-bench)] 📖
- **`arXiv 2026`** **M2F**: Automated Formalization of Mathematical Literature at Scale. [[paper](https://arxiv.org/abs/2602.17016)] [[code](https://github.com/optsuite/M2F)] 📖
- **`arXiv 2026`** **MemoHarness**: Agent Harnesses That Learn from Experience. [[paper](https://arxiv.org/abs/2607.14159)] [[code](https://github.com/HowieHwong/MemoHarness)] 📖
- **`arXiv 2026`** **NSVIF**: Neuro-Symbolic Verification on Instruction Following of LLMs. [[paper](https://arxiv.org/abs/2601.17789)] 📖
- **`arXiv 2026`** **Position**: Logical Soundness is not a Reliable Criterion for Neurosymbolic Fact-Checking with LLMs. [[paper](https://arxiv.org/abs/2604.04177)]
- **`arXiv 2026`** **Procedural Memory for Language Agents**: A Neurosymbolic Perspective on Explicit Goal Structure. [[paper](https://arxiv.org/abs/2610.25996)]
- **`arXiv 2026`** Process-Verified Reinforcement Learning for Theorem Proving via Lean. [[paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/554a5982e26d0129f4038ad7a68fb3aa-Abstract-Conference.html)] 📖
- **`arXiv 2026`** **Recuris**: Recursive Experiential-Working Memory Evolution for Long-Horizon Agent Harnesses. [[paper](https://arxiv.org/abs/2608.24876)] [[code](https://github.com/Gen-Verse/Recuris)] 📖
- **`arXiv 2026`** **RSIAgent**: Autonomous Exploration for Recursive Self-improvement in New Environments. [[paper](https://arxiv.org/abs/2609.15364)] [[code](https://github.com/AetherLabsAI/RSIAgent)] 📖
- **`arXiv 2026`** Scaling Self-Evolving Agents via Parametric Memory. [[paper](https://arxiv.org/abs/2606.04536)] 📖
- **`arXiv 2026`** **Toward Safe LLM Agents**: A Survey of Specification, Verification, and Enforcement. [[paper](https://arxiv.org/abs/2608.14590)]
- **`PMLR 2025`** A Scalable Approach to Probabilistic Neuro-Symbolic Robustness Verification. [[paper](https://arxiv.org/abs/2502.03274)]
- **`ACM TOIS 2025`** **A Survey on Hallucination in Large Language Models**: Principles, Taxonomy, Challenges, and Open Questions. [[paper](https://arxiv.org/abs/2311.05232)]
- **`NeurIPS 2025`** Are Language Models Efficient Reasoners? A Perspective from Logic Programming. [[paper](https://arxiv.org/abs/2510.25626)]
- **`TMLR 2025`** **Comprehension Without Competence**: Architectural Limits of LLMs in Symbolic Computation and Reasoning. [[paper](https://arxiv.org/abs/2507.10624)]
- **`NeurIPS 2025`** Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?. [[paper](https://arxiv.org/abs/2504.13837)] [[code](https://github.com/LeapLabTHU/limit-of-RLVR)] [[project](https://limit-of-rlvr.github.io/)]
- **`ICML 2025`** Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models. [[paper](https://arxiv.org/abs/2502.20332)]
- **`NeurIPS 2025`** **Grammars of Formal Uncertainty**: When to Trust LLMs in Automated Reasoning Tasks. [[paper](https://arxiv.org/abs/2505.20047)]
- **`ICLR 2025`** Logical Consistency of Large Language Models in Fact-checking. [[paper](https://arxiv.org/abs/2412.16100)]
- **`NeurIPS 2025`** Multi-head Transformers Provably Learn Symbolic Multi-step Reasoning via Gradient Descent. [[paper](https://arxiv.org/abs/2508.08222)]
- **`AAAI 2025`** **NeSyCoCo**: A Neuro-Symbolic Concept Composer for Compositional Generalization. [[paper](https://arxiv.org/abs/2412.15588)] [[code](https://github.com/HLR/NeSyCoCo)]
- **`ICML 2025`** **Position**: Trustworthy AI Agents Require the Integration of Large Language Models and Formal Methods. [[paper](https://openreview.net/forum?id=gQTqS12x6K)]
- **`NeurIPS 2025`** **The Illusion of Thinking**: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity. [[paper](https://arxiv.org/abs/2506.06941)]
- **`arXiv 2025`** A Comparative Study of Neurosymbolic AI Approaches to Interpretable Logical Reasoning. [[paper](https://arxiv.org/abs/2508.03366)]
- **`arXiv 2025`** Adaptive Selection of Symbolic Languages for Improving LLM Logical Reasoning. [[paper](https://arxiv.org/abs/2510.10703)] 📖
- **`arXiv 2025`** Understanding Tool-Integrated Reasoning. [[paper](https://arxiv.org/abs/2508.19201)] [[project](https://zhongwenxu.notion.site/Understanding-Tool-Integrated-Reasoning-2551c4e140e3805489fadcc802a1ea83)]
- **`AI Review 2024`** A Survey of Safety and Trustworthiness of Large Language Models through the Lens of Verification and Validation. [[paper](https://arxiv.org/abs/2305.11391)]
- **`TACL 2024`** **Automatically Correcting Large Language Models**: Surveying the landscape of diverse self-correction strategies. [[paper](https://arxiv.org/abs/2308.03188)]
- **`Ann. NY Acad. Sci. 2024`** Can Large Language Models Reason and Plan?. [[paper](https://arxiv.org/abs/2403.04121)]
- **`IJCAI 2024`** Large Language Models Are Not Strong Abstract Reasoners. [[paper](https://arxiv.org/abs/2305.19555)]
- **`NAACL 2024`** Reasoning or Reciting? Exploring the Capabilities and Limitations of Language Models Through Counterfactual Tasks. [[paper](https://aclanthology.org/2024.naacl-long.102/)]
- **`Computational Linguistics 2024`** **Towards Faithful Model Explanation in NLP**: A Survey. [[paper](https://arxiv.org/abs/2209.11326)]
- **`TACL 2024`** When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs. [[paper](https://arxiv.org/abs/2406.01297)]
- **`arXiv 2024`** Formal Explanations for Neuro-Symbolic AI. [[paper](https://arxiv.org/abs/2410.14219)]
- **`arXiv 2024`** LLMs Still Can't Plan; Can LRMs? A Preliminary Evaluation of OpenAI's o1 on PlanBench. [[paper](https://arxiv.org/abs/2409.13373)]
- **`arXiv 2024`** **Towards Guaranteed Safe AI**: A Framework for Ensuring Robust and Reliable AI Systems. [[paper](https://arxiv.org/abs/2405.06624)]
- **`TMLR 2023`** **Causal Parrots**: Large Language Models May Talk Causality But Are Not Causal. [[paper](https://arxiv.org/abs/2308.13067)]
- **`NeurIPS 2023`** **Faith and Fate**: Limits of Transformers on Compositionality. [[paper](https://arxiv.org/abs/2305.18654)]
- **`NeurIPS 2023`** **Language Models Don't Always Say What They Think**: Unfaithful Explanations in Chain-of-Thought Prompting. [[paper](https://arxiv.org/abs/2305.04388)] [[code](https://github.com/milesaturpin/cot-unfaithfulness)] 📖
- **`ICCV 2023`** **LLM-Planner**: Few-Shot Grounded Planning for Embodied Agents with Large Language Models. [[paper](https://arxiv.org/abs/2212.04088)] [[code](https://github.com/OSU-NLP-Group/LLM-Planner)] 📖
- **`ICML 2023`** Neuro-Symbolic Continual Learning:Knowledge, Reasoning Shortcuts and Concept Rehearsal. [[paper](https://proceedings.mlr.press/v202/marconato23a/marconato23a.pdf)] [[code](https://github.com/ema-marconato/NeSy-CL)]
- **`arXiv 2023`** Compositional Program Generation for Few-Shot Systematic Generalization. [[paper](https://arxiv.org/abs/2309.16467)] [[code](https://github.com/IBM/cpg)]
- **`arXiv 2023`** Developing Multi-Agent Systems with Degrees of Neuro-Symbolic Integration [A Position Paper]. [[paper](https://arxiv.org/abs/2305.11534)]
- **`arXiv 2023`** Dissociating language and thought in large language models. [[paper](https://arxiv.org/abs/2301.06627)]
- **`arXiv 2023`** **Getting from Generative AI to Trustworthy AI**: What LLMs might learn from Cyc. [[paper](https://arxiv.org/abs/2308.04445)]
- **`arXiv 2023`** Large Language Models are In-Context Semantic Reasoners rather than Symbolic Reasoners. [[paper](https://arxiv.org/abs/2305.14825)]
- **`arXiv 2023`** Measuring Faithfulness in Chain-of-Thought Reasoning. [[paper](https://arxiv.org/abs/2307.13702)] 📖
- **`arXiv 2023`** **Provably safe systems**: the only path to controllable AGI. [[paper](https://arxiv.org/abs/2309.01933)]
- **`arXiv 2023`** Towards a Unification of Logic and Information Theory. [[paper](https://arxiv.org/abs/2301.10414)]
- **`NeurIPS 2022`** Compositional Generalization Through Abstract Representations in Human and Artificial Neural Networks. [[paper](https://doi.org/10.52202/068431-2335)]
- **`EMNLP 2022`** Enhancing Self-Consistency and Performance of Pre-Trained Language Models through Natural Language Inference. [[paper](https://aclanthology.org/2022.emnlp-main.115/)]
- **`EMNLP 2022`** **Maieutic Prompting**: Logically Consistent Reasoning with Recursive Explanations. [[paper](https://arxiv.org/abs/2205.11822)]
- **`IJCAI 2022`** Neuro-Symbolic Verification of Deep Neural Networks. [[paper](https://arxiv.org/abs/2203.00938)]
- **`TMLR 2022`** Symbolic Regression is NP-hard. [[paper](https://arxiv.org/abs/2207.01018)]
- **`arXiv 2022`** A Semantic Framework for Neuro-Symbolic Computing. [[paper](https://arxiv.org/abs/2212.12050)]
- **`AAAI 2021`** Thinking Fast and Slow in AI. [[paper](https://arxiv.org/abs/2010.06002)]
- **`ACL 2020`** **BART**: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension. [[paper](https://arxiv.org/abs/1910.13461)] [[code](https://github.com/facebookresearch/bart_ls)]
- **`arXiv 2020`** **The Next Decade in AI**: Four Steps Towards Robust Artificial Intelligence. [[paper](https://arxiv.org/abs/2002.06177)]
- **`NAACL 2019`** **BERT**: Pre-training of Deep Bidirectional Transformers for Language Understanding. [[paper](https://arxiv.org/abs/1810.04805)] [[code](https://github.com/google-research/bert)]
- **`ICML 2018`** **Generalization without Systematicity**: On the Compositional Skills of Sequence-to-Sequence Recurrent Networks. [[paper](https://proceedings.mlr.press/v80/lake18a.html)] [[code](https://github.com/brendenlake/SCAN)]
- **`arXiv 2018`** **Deep Learning**: A Critical Appraisal. [[paper](https://arxiv.org/abs/1801.00631)]
- **`arXiv 2018`** Relational inductive biases, deep learning, and graph networks. [[paper](https://arxiv.org/abs/1806.01261)]

<p align="right"><a href="#contents">back to contents ↑</a></p>

---

<a id="resources"></a>

## <img src="assets/nav/icon-resources.png" height="30" align="top" alt=""> Resources: Venues, Tutorials and Software

#### Conferences

- [AITP: Conference on Artificial Intelligence and Theorem Proving](http://aitp-conference.org) · ML + formal reasoning
- [CICM: Conference on Intelligent Computer Mathematics](https://cicm-conference.org) · Formal and computer mathematics
- [ICAPS: International Conference on Automated Planning and Scheduling](https://icaps-conference.org) · Planning venue; hosts LLM+planning workshops
- [ITP: Interactive Theorem Proving](https://itp-conference.github.io) · Proof assistants
- [KR: Principles of Knowledge Representation and Reasoning](https://kr.org) · Core KR venue
- [NeSy 2024](https://sites.google.com/view/nesy2024) · NeSy 2024, Barcelona
- [NeSy: International Conference on Neural-Symbolic Learning and Reasoning](https://sites.google.com/view/nesy2025) · Main NeSy venue (annual since 2005; conference since 2024)

#### Journals

- [Journal of Automated Reasoning](https://link.springer.com/journal/10817) · ATP and formal methods
- [Neurosymbolic Artificial Intelligence (journal)](https://neurosymbolic-ai-journal.com) · Dedicated NeSy journal (IOS Press / SAGE)
- [TGDK: Transactions on Graph Data and Knowledge](https://www.dagstuhl.de/en/publishing/series/details/tgdk) · Open-access KG/LLM journal

#### Workshops

- [AI for Math Workshop @ ICML](https://sites.google.com/view/ai4mathworkshopicml2024) · Formal and informal math with AI
- [MATH-AI Workshop @ NeurIPS](https://mathai2024.github.io) · Mathematical reasoning and AI
- [PRL: Bridging the Gap Between AI Planning and Reinforcement Learning](https://prl-theworkshop.github.io) · ICAPS/IJCAI workshop series
- [StarAI: Statistical Relational AI workshop](https://www.starai.org) · StarAI community

#### Tutorials and talks

- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) · Official Mathlib tutorial
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) · Interactive Lean intro
- [Planning.wiki](https://planning.wiki) · PDDL reference guide
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) · Lean 4 dependent type theory

#### Courses

- [Neuro-Symbolic AI Summer School (IBM)](https://ibm.github.io/neuro-symbolic-ai/) · Lectures, toolkit and LNN material
- [Neurosymbolic Programming Summer School](https://www.neurosymbolic.org) · NSF Expedition 'Understanding the World Through Code'

#### Software libraries

- [ABLkit](https://github.com/AbductiveLearning/ABLkit) · Abductive learning toolkit
- [Clingo (Potassco)](https://github.com/potassco/clingo) · Answer set programming
- [Coq / Rocq](https://github.com/rocq-prover/rocq) · Proof assistant
- [CPMpy](https://github.com/CPMpy/cpmpy) · Python constraint modelling
- [cvc5](https://github.com/cvc5/cvc5) · SMT solver
- [Dafny](https://github.com/dafny-lang/dafny) · Verification-aware language
- [Deep Symbolic Optimization](https://github.com/dso-org/deep-symbolic-optimization) · DSR / DSO framework
- [DeepProbLog](https://github.com/ML-KULeuven/deepproblog) · Neural probabilistic logic programming
- [DeepStochLog](https://github.com/ML-KULeuven/deepstochlog) · Neural stochastic logic programs
- [DomiKnowS](https://github.com/HLR/DomiKnowS) · Declarative knowledge integration with deep learning
- [Fast Downward](https://github.com/aibasel/downward) · Classical planner
- [IBM LNN](https://github.com/IBM-Labs/LNN) · Logical Neural Networks
- [Isabelle](https://isabelle.in.tum.de) · Proof assistant
- [Kimina Lean Server](https://github.com/project-numina/kimina-lean-server) · High-throughput Lean verification server
- [Lean 4](https://github.com/leanprover/lean4) · Theorem prover and programming language
- [Lean Copilot](https://github.com/lean-dojo/LeanCopilot) · LLM-in-the-loop tactics for Lean
- [Lean REPL](https://github.com/leanprover-community/repl) · JSON REPL for Lean 4
- [LeanDojo](https://github.com/lean-dojo/LeanDojo) · Data extraction and interaction with Lean
- [LLM-SR](https://github.com/deep-symbolic-mathematics/LLM-SR) · LLM-guided equation discovery
- [Logic Tensor Networks](https://github.com/logictensornetworks/logictensornetworks) · Real Logic in TensorFlow
- [Logic-LLM (Logic-LM)](https://github.com/teacherpeterpan/Logic-LLM) · LLM + symbolic solvers reference code
- [LTNtorch](https://github.com/tommasocarraro/LTNtorch) · LTN in PyTorch
- [Mathlib4](https://github.com/leanprover-community/mathlib4) · Lean mathematical library
- [MiniZinc](https://www.minizinc.org) · Constraint modelling language
- [NeurASP](https://github.com/azreasoners/NeurASP) · Neural networks + answer set programs
- [OR-Tools](https://github.com/google/or-tools) · CP-SAT and MILP solvers
- [pddl (Python)](https://github.com/AI-Planning/pddl) · PDDL parser
- [PDDLGym](https://github.com/tomsilver/pddlgym) · Gym environments from PDDL
- [planutils](https://github.com/AI-Planning/planutils) · Planner installation utilities
- [Popper](https://github.com/logic-and-learning-lab/Popper) · Inductive logic programming system
- [Portal-to-ISAbelle (PISA)](https://github.com/albertqjiang/Portal-to-ISAbelle) · Isabelle interaction environment
- [ProbLog](https://github.com/ML-KULeuven/problog) · Probabilistic logic programming
- [Prover9 / Mace4](https://www.cs.unm.edu/~mccune/prover9/) · FOL prover used for FOLIO / LINC
- [PyKEEN](https://github.com/pykeen/pykeen) · Knowledge graph embeddings
- [Pylon](https://github.com/pylon-lib/pylon) · Constraint-based deep learning in PyTorch
- [PyReason](https://github.com/lab-v2/pyreason) · Explainable temporal logic inference over graphs
- [PySR](https://github.com/astroautomata/PySR) · High-performance symbolic regression
- [Scallop](https://github.com/scallop-lang/scallop) · Differentiable Datalog with provenance semirings
- [SWI-Prolog](https://www.swi-prolog.org) · Prolog engine
- [SymPy](https://github.com/sympy/sympy) · Computer algebra
- [Tarski](https://github.com/aig-upf/tarski) · Planning problem modelling
- [Unified Planning](https://github.com/aiplan4eu/unified-planning) · Python planning framework (AIPlan4EU)
- [VAL](https://github.com/KCL-Planning/VAL) · PDDL plan validator
- [Vampire](https://github.com/vprover/vampire) · First-order ATP
- [Verus](https://github.com/verus-lang/verus) · Verified Rust
- [Z3](https://github.com/Z3Prover/z3) · SMT solver used by Logic-LM / SatLM

#### Tools and solvers

- [Planning.Domains](http://planning.domains) · PDDL editor, solver API and domain repository

#### Community

- [awesome-AI4Math](https://github.com/Starscream-11813/awesome-AI4Math) · Companion page of an AI-for-math survey (LMs, NeSy, verified reasoning)
- [Awesome-Autoformalization](https://github.com/marcusm117/Awesome-Autoformalization) · Autoformalization papers and tools
- [awesome-interactive-theorem-assistants](https://github.com/AI4Maths/awesome-interactive-theorem-assistants) · ITP frameworks
- [Awesome-LLM-Reasoning-with-NeSy](https://github.com/NJUAgent/Awesome-LLM-Reasoning-with-NeSy) · Companion list of the IJCAI 2025 NeSy-for-LLM-reasoning survey
- [Awesome-MCoT](https://github.com/yaotingwangofficial/Awesome-MCoT) · Multimodal CoT survey list
- [awesome-neurosymbolic-ai (sciknoworg)](https://github.com/sciknoworg/awesome-neurosymbolic-ai) · NeSy benchmarks and datasets
- [awesome-symbolic-regression](https://github.com/timechess/awesome-symbolic-regression) · SR papers, methods and benchmarks
- [Lean Zulip](https://leanprover.zulipchat.com) · Lean community chat

<a id="related-lists"></a>

## Related lists

Other curated lists we learned from. This list differs mainly in its organisation by integration pattern and its coverage of the foundation-model era.

- [zjukg/KG-LLM-Papers](https://github.com/zjukg/KG-LLM-Papers) · knowledge graphs and LLMs
- [NJUAgent/Awesome-LLM-Reasoning-with-NeSy](https://github.com/NJUAgent/Awesome-LLM-Reasoning-with-NeSy) · LLM reasoning with neuro-symbolic methods, organised by direction of integration
- [samkhur006/awesome-llm-planning-reasoning](https://github.com/samkhur006/awesome-llm-planning-reasoning) · LLM planning and reasoning, including critical evaluations
- [ccclyu/awesome-deeplogic](https://github.com/ccclyu/awesome-deeplogic) · deep learning with logic, mainly NLP
- [zhaoyu-li/DL4TP](https://github.com/zhaoyu-li/DL4TP) · deep learning for theorem proving
- [thuwzy/Neural-Symbolic-and-Probabilistic-Logic-Papers](https://github.com/thuwzy/Neural-Symbolic-and-Probabilistic-Logic-Papers) · classic neural-symbolic and probabilistic-logic papers
- [AI-Planning/l2p paper feed](https://ai-planning.github.io/l2p/docs/paper_feed.html) · LLMs for PDDL model generation (l2p paper feed)
- [Quester-one/Awesome-LLM-Planning](https://github.com/Quester-one/Awesome-LLM-Planning) · LLM planning methods and benchmarks
- [Ying1123/awesome-neural-symbolic](https://github.com/Ying1123/awesome-neural-symbolic) · classic neural-symbolic papers, talks and slides
- [jindongli-Ai/LLM-Symbolic-Reasoning-Survey](https://github.com/jindongli-Ai/LLM-Symbolic-Reasoning-Survey) · LLMs with formal systems: theorem proving, SAT, ASP and Prolog, planning
- [SynaLinks/neuro-symbolic-LLMs-handbook](https://github.com/SynaLinks/neuro-symbolic-LLMs-handbook) · practitioner resources for neuro-symbolic LLM systems
- [wll199566/Awesome-LLM-Planning-Capability](https://github.com/wll199566/Awesome-LLM-Planning-Capability) · planning capability of LLMs
- [Brandonio-c/NeuroAI-Cognition-Hub](https://github.com/Brandonio-c/NeuroAI-Cognition-Hub) · cognitive architectures and knowledge representation
- [mattfaltyn/awesome-neuro-symbolic-ai](https://github.com/mattfaltyn/awesome-neuro-symbolic-ai) · neuro-symbolic frameworks and software
- [anisha2102/awesome-neuro-symbolic-ai](https://github.com/anisha2102/awesome-neuro-symbolic-ai) · neuro-symbolic visual reasoning
- [JGalego/awesome-vericoding](https://github.com/JGalego/awesome-vericoding) · LLMs and formal verification of code
- [yuan247/awesome-neurosymbolic-agents](https://github.com/yuan247/awesome-neurosymbolic-agents) · recent neuro-symbolic agent papers with one-line notes
- [sciknoworg/awesome-neurosymbolic-ai](https://github.com/sciknoworg/awesome-neurosymbolic-ai) · neuro-symbolic datasets, generators and metrics
- [csitfun/Awesome-Logical-Reasoning](https://github.com/csitfun/Awesome-Logical-Reasoning) · logical-reasoning datasets and methods
- [marcusm117/Awesome-Autoformalization](https://github.com/marcusm117/Awesome-Autoformalization) · autoformalization
- [tritrang88/awesome-llm-symbolic-reasoning](https://github.com/tritrang88/awesome-llm-symbolic-reasoning) · keyword-based feed of new arXiv papers
- [Starscream-11813/awesome-AI4Math](https://github.com/Starscream-11813/awesome-AI4Math) · AI for mathematics
- [scnu-kevinkong/awesome-formal-llm-agents](https://github.com/scnu-kevinkong/awesome-formal-llm-agents) · formal methods for LLM agents
- [timechess/awesome-symbolic-regression](https://github.com/timechess/awesome-symbolic-regression) · symbolic regression
- [h0ffmann/awesome-neurosymbolic-ai](https://github.com/h0ffmann/awesome-neurosymbolic-ai) · neuro-symbolic tooling: frameworks, solvers, provers
- [marcionicolau/awesome-neurosymbolic-cv](https://github.com/marcionicolau/awesome-neurosymbolic-cv) · neuro-symbolic computer vision

<a id="contributing"></a>

## Contributing

Missing a paper, or found a wrong venue or link? Please open an issue or a pull request. All entries live in [`data/papers.json`](data/papers.json); `python3 scripts/build.py` regenerates this README, the BibTeX file and the statistics. See [CONTRIBUTING.md](CONTRIBUTING.md) for the format and the inclusion criteria.

<a id="citation"></a>

## Citation

If this list helps your work, please cite it:

```bibtex
@misc{awesome-neuro-symbolic,
  title        = {Awesome Neuro-Symbolic AI: A Reading List on Neuro-Symbolic AI in the Era of Foundation Models},
  author       = {Fei, Hao},
  year         = {2026},
  howpublished = {\url{https://github.com/LLM-Symbol/Awesome-Neuro-Symbolic}}
}
```

<a id="contact"></a>

## Contact

[Hao Fei](https://haofei.vip/) (haofei7419@gmail.com) · part of the [LLM-Symbol](https://llm-symbol.github.io/) research series.
