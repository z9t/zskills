# Design + Development Department Scientific Research Bank

Initial paper bank for building a rigorous design department and development department that work hand-in-hand with marketing. Focus: agentic specialties; web design, app/mobile design, UI/UX, design systems, program design, software architecture, requirements engineering, code generation, Swift/iOS/Android/mobile, and GUI/computer-use agents.

## Design / UX / HCI foundations

- Myers & Rosson (1992), "Survey on user interface programming", DOI: 10.1145/142750.142789. Found that UI is a huge fraction of software work: ~48% of code, ~45-50% of design/implementation time in surveyed systems. Supports a dedicated UI/design specialty rather than treating UI as a small wrapper.
- Lewis et al. (1990), "Testing a walkthrough methodology for theory-based design of walk-up-and-use interfaces", DOI: 10.1145/97243.97279. Cognitive walkthrough method for systematically evaluating whether users can understand and complete interface tasks.
- John & Kieras (1996), "The GOMS family of user interface analysis techniques", DOI: 10.1145/235833.236054. Predictive HCI task-analysis family useful for efficient interaction design.
- Lewis (1995), "IBM computer usability satisfaction questionnaires", DOI: 10.1080/10447319509526110. Validated usability satisfaction questionnaires; supports measurement discipline.
- Kujala et al. (2011), "UX Curve: A method for evaluating long-term user experience", DOI: 10.1016/j.intcom.2011.06.005. Longitudinal UX evaluation; users' relationships with products evolve over time.
- O'Brien et al. (2018), "A practical approach to measuring user engagement with the refined user engagement scale", DOI: 10.1016/j.ijhcs.2018.01.004. Engagement measurement: aesthetic appeal, attention, usability, involvement, endurance.
- Hornbæk & Hertzum (2017), "Technology Acceptance and User Experience", DOI: 10.1145/3127358. Reviews TAM/UX overlap and adoption constructs.
- Liao, Gruen & Miller (2020), "Questioning the AI: Informing Design Practices for Explainable AI User Experiences", DOI: 10.1145/3313831.3376590. XAI question bank from UX practitioners; useful for AI product design.
- Wu, Terry & Cai (2022), "AI Chains: Transparent and Controllable Human-AI Interaction by Chaining Large Language Model Prompts", DOI: 10.1145/3491102.3517582. Chain decomposition makes LLM interactions more transparent and controllable; highly relevant to agentic design workflows.

## Computational / agentic UI design

- Oulasvirta et al. (2020), "Combinatorial Optimization of Graphical User Interface Designs", DOI: 10.1109/JPROC.2020.2969687. GUI design is a large constrained optimization problem over layout, human factors, and technical objectives.
- Takagi (2001), "Interactive evolutionary computation: fusion of the capabilities of EC optimization and human evaluation", DOI: 10.1109/5.949485. Human-in-the-loop subjective optimization for graphic arts, editorial design, product/industrial design, etc.; strong basis for design variant evolution.
- Chen et al. (2025), "APD-Agents: A Large Language Model-Driven Multi-Agents Collaborative Framework for Automated Page Design", arXiv:2511.14101. Multi-agent mobile page design; suggests separate agents for layout, content, style consistency, and review.
- Hong et al. (2023), "CogAgent: A Visual Language Model for GUI Agents", arXiv:2312.08914. VLM for GUI understanding/navigation; useful for visual QA and design-to-action agents.
- Zhang et al. (2024), "Large Language Model-Brained GUI Agents: A Survey", arXiv:2411.18279. Survey of LLM/VLM GUI agents for desktop/mobile/web automation.

## Web and app/mobile design / mobile GUI agents

- Li et al. (2025), "MobileUse: A GUI Agent with Hierarchical Reflection for Autonomous Mobile Operation", arXiv:2507.16853. Mobile GUI agent with hierarchical reflection for long-horizon mobile tasks and error recovery.
- Tang et al. (2025), "MagicGUI: A Foundational Mobile GUI Agent with Scalable Data Pipeline and Reinforcement Fine-tuning", arXiv:2508.03700. Large mobile GUI agent/data pipeline; perception, grounding, reasoning, RL fine-tuning.
- Dai et al. (2025), "Advancing Mobile GUI Agents: A Verifier-Driven Approach to Practical Deployment", arXiv:2503.15937. V-Droid uses LLMs as verifiers over candidate mobile actions rather than direct generators; useful for safe mobile automation.
- Zhao et al. (2025), "LLM-Explorer: Towards Efficient and Affordable LLM-based Exploration for Mobile Apps", arXiv:2505.10593. Efficient mobile app exploration; not every UI exploration step should require a full LLM call.
- Firmenich et al. (2026), "Exploring LLMs for User Story Extraction from Mockups", arXiv:2602.16997. Extracting user stories from high-fidelity mockups; bridges design and requirements.

## Requirements engineering / product design to program design

- Vogelsang & Fischbach (2024), "Using Large Language Models for Natural Language Processing Tasks in Requirements Engineering: A Systematic Guideline", arXiv:2402.13823. Systematic guideline for selecting/adapting LLMs to requirements-engineering NLP tasks.
- Zadenoori et al. (2025), "Large Language Models (LLMs) for Requirements Engineering (RE): A Systematic Literature Review", arXiv:2509.11446. SLR over 74 primary studies; categories include RE activities, prompting, evaluation.
- Oriol et al. (2025), "Multi-Agent Debate Strategies to Enhance Requirements Engineering with Large Language Models", arXiv:2507.05981. Multi-agent debate/collaboration can improve robustness of requirements tasks.
- Firmenich et al. (2026), "Exploring LLMs for User Story Extraction from Mockups", arXiv:2602.16997. Mockup-to-user-story bridge; important for design-to-dev handoff.

## Software architecture / program design

- Parnas (1972), "On the criteria to be used in decomposing systems into modules", DOI: 10.1145/361598.361623. Information-hiding modularization; still foundational for program design.
- Brooks (1987), "No Silver Bullet Essence and Accidents of Software Engineering", DOI: 10.1109/MC.1987.1663532. Complexity of software has essential/accidental parts; warns against expecting any single AI tool to solve design complexity.
- Gamma et al. (1994), "Design Patterns: Elements of Reusable Object-Oriented Software". Reusable OO design patterns; useful for program-design skill but should not be cargo-culted.
- Chidamber & Kemerer (1994), "A metrics suite for object oriented design", DOI: 10.1109/32.295895. OO design metrics; supports code/design quality analysis.
- Schmid et al. (2025), "Software Architecture Meets LLMs: A Systematic Literature Review", arXiv:2505.16697. LLMs used for architecture decisions, pattern detection, architecture generation; evidence still early.
- Adnan et al. (2026), "ArchBench: Benchmarking Generative-AI for Software Architecture Tasks", arXiv:2603.17833. Benchmarking LLM architecture tasks.
- De Luca et al. (2026), "CIAO - Code In Architecture Out", arXiv:2604.08293. Generates system-level architecture documentation from repositories using ISO/IEC/IEEE 42010-inspired templates.
- Ouyang et al. (2026), "Benchmarking and Evaluating VLMs for Software Architecture Diagram Understanding", arXiv:2604.04009. VLMs for architecture diagram understanding; supports architecture-diagram QA agents.

## Code generation / program synthesis / software agents

- Nijkamp et al. (2022), "CodeGen: An Open Large Language Model for Code with Multi-Turn Program Synthesis", arXiv:2203.13474. Multi-turn program synthesis from natural language.
- Gandhi et al. (2023), "Natural Language Commanding via Program Synthesis", arXiv:2306.03460. Semantic Interpreter uses a domain-specific language plus LLM intent understanding to safely execute user intent in Office apps.
- Bednarek et al. (2018), "Ain't Nobody Got Time For Coding: Structure-Aware Program Synthesis From Natural Language", arXiv:1810.09717. Structure-aware NL-to-code synthesis.
- Ye et al. (2020), "Optimal Neural Program Synthesis from Multimodal Specifications", arXiv:2010.01678. Program synthesis from natural language plus input-output examples; useful for spec-to-code workflows.
- Bouzenia & Pradel (2025), "Understanding Software Engineering Agents: A Study of Thought-Action-Result Trajectories", arXiv:2506.18824. Empirical study of SWE agent trajectories/failure modes.
- Zhang et al. (2024), "Diversity Empowers Intelligence: Integrating Expertise of Software Engineering Agents", arXiv:2408.07060. Diversity of specialized SWE agents improves problem solving; supports department-style agent specialization.
- Mastropaolo et al. (2023), "On the Robustness of Code Generation Techniques: An Empirical Study on GitHub Copilot", DOI: 10.1109/ICSE48619.2023.00181. Robustness issues from semantic-preserving prompt changes; guardrail for code-generation skills.

## Practical implications for department/skill design

Design department should split into:
- UX research and usability measurement: cognitive walkthroughs, GOMS/task analysis, SUS/IBM-style satisfaction, UES engagement, longitudinal UX curve.
- Visual/UI design systems: typography, layout, tokens, component systems, responsive design, consistency, accessibility.
- Web design and landing/product pages: page hierarchy, interaction states, content/design handoff with marketing, conversion/SEO accessibility coordination.
- App/mobile design: iOS/SwiftUI/HIG, Android/Material, mobile navigation, screen flows, gestures, permissions, empty/error states.
- AI product/XAI design: explainability, user control, transparency, AI chains, confidence/error communication.
- Agentic design QA: visual QA, GUI agents, screenshot comparison, accessibility/screen-reader checks, cross-device behavior.

Development department should split into:
- requirements/product engineering: briefs, user stories, acceptance criteria, mockup-to-user-story, multi-agent debate for requirements.
- software architecture/program design: decomposition, design decisions, diagrams, patterns, tradeoffs, architecture docs.
- frontend/web implementation: HTML/CSS/JS/React/etc., design-system implementation, accessibility, performance.
- mobile implementation: Swift/iOS, Android/Kotlin, cross-platform when appropriate, app-store/platform constraints.
- backend/API/platform engineering: services, data models, auth, integrations, infrastructure.
- QA/testing/reliability: TDD, visual regression, accessibility testing, mobile exploration, E2E, performance.
- code generation/agentic implementation: spec-to-code, program synthesis, SWE agents, subagent review, robust verification.

Key consensus:
- UI/design is a large fraction of software work, not a garnish.
- Design is constrained optimization under human factors, not pure taste.
- Agentic design should be multi-role: researcher, interaction designer, visual designer, accessibility auditor, implementation reviewer.
- Mockups can bridge to requirements, but need structured language/glossaries and human review.
- LLMs are useful in requirements, architecture, and code, but require evaluation, tests, and independent review.
- Mobile/native needs distinct specialties because GUI agents, platform rules, interaction models, and QA differ from web.
