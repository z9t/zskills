# Agentic ads / AI advertising research quick bank

Use this reference when the user asks for scientific or data-backed research on agentic advertising, ad authoring, ad management, ad analysis, or platform-specific Google/Meta/LinkedIn/Reddit advertising automation.

## Search pattern that worked

When normal web search is thin or noisy, query academic indexes directly:

- OpenAlex search terms: `generative AI advertising creative effectiveness`, `AI generated advertising copy field experiment`, `computational advertising creative generation`, `reinforcement learning online advertising bid optimization`, `multi touch attribution advertising causal inference`, `incrementality advertising experiment`, `Google Ads automated bidding`, `Facebook ads algorithm academic`, `LinkedIn advertising auction`, `Reddit advertising`.
- arXiv search terms: `advertising AND generative AI`, `advertising AND large language model`, `online advertising AND reinforcement learning`, `real time bidding AND reinforcement learning`, `multi touch attribution advertising`.
- Semantic Scholar can rate-limit quickly; use short 2-4 term queries and fall back to OpenAlex/arXiv rather than hammering retries.

## Strong papers by subdomain

### Ad authoring / creative generation

- Vakratsas & Wang (2020), "Artificial Intelligence in Advertising Creativity", Journal of Advertising, DOI `10.1080/00913367.2020.1843090`. Frames advertising creativity as a search + rule-evaluation process; useful basis for generate-many, score, test workflows.
- Huh, Nelson & Russell (2023), "ChatGPT, AI Advertising, and Advertising Research and Education", Journal of Advertising, DOI `10.1080/00913367.2023.2227013`. Conceptual/research agenda for ChatGPT in advertising.
- Matz et al. (2024), "The potential of generative AI for personalized persuasion at scale", Scientific Reports, DOI `10.1038/s41598-024-53755-0`. Four studies / seven sub-studies, N=1,788; ChatGPT-personalized messages were more persuasive than non-personalized messages across domains.
- Guo & Jiang (2023), "Influence of personalised advertising copy on consumer engagement: a field experiment approach", Electronic Commerce Research, DOI `10.1007/s10660-023-09721-5`. Field-experiment evidence around personalized copy and engagement.
- Zelch, Hagen & Potthast (2023), "Commercialized Generative AI... Native Advertising Using Large Language Models in Conversational Web Search", arXiv `2310.04892`. Useful trust/disclosure guardrails for native/conversational ads.
- Qiu & Mei (2026), "Generative AI Advertising as a Problem of Trustworthy Commercial Intervention", arXiv `2605.18673`. Recent framing for trustworthy generative AI advertising: visible commercial boundaries, intervention, disclosure, control.
- Karnatak et al. (2025), "Expanding the Generative AI Design Space through Structured Prompting and Multimodal Interfaces", arXiv `2504.14320`. Structured prompting/multimodal interfaces help small-business/non-expert users articulate advertising creative goals.

### Ad management / bidding / pacing

- Cai et al. (2017), "Real-Time Bidding by Reinforcement Learning in Display Advertising", DOI `10.1145/3018661.3018702`, arXiv `1701.02490`. Treats RTB as sequential decision-making under budget constraints.
- Wu et al. (2018), "Budget Constrained Bidding by Model-free Reinforcement Learning in Display Advertising", DOI `10.1145/3269206.3271748`. Shows immediate rewards can be misleading under critical budget constraints.
- Jin et al. (2018), "Real-Time Bidding with Multi-Agent Reinforcement Learning in Display Advertising", DOI `10.1145/3269206.3272021`, arXiv `1802.09756`. Closest paper family to agentic ad management: advertisers as competing/cooperating agents in auction markets.
- Agarwal et al. (2014), "Budget pacing for targeted online advertisements at LinkedIn", DOI `10.1145/2623330.2623366`. Platform-specific LinkedIn pacing evidence; greedy serving burns budgets too fast and pacing can improve advertiser and publisher outcomes.
- Liu et al. (2025), "Multi-task Offline Reinforcement Learning for Online Advertising in Recommender Systems", arXiv `2506.23090`. Newer offline-RL direction for ad channel recommendation and budget allocation.

### Analysis / incrementality / attribution

- Gordon et al. (2019), "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science, DOI `10.1287/mksc.2018.1135`. Key conclusion: observational methods often fail to recover randomized Facebook experiment treatment effects.
- Lewis & Reiley (2008), "Does Retail Advertising Work? Measuring the Effects of Advertising on Sales Via a Controlled Experiment on Yahoo!", DOI `10.2139/ssrn.1865943`. Classic large controlled experiment for display ad sales impact.
- Geyik, Saxena & Dasdan (2014), "Multi-Touch Attribution Based Budget Allocation in Online Advertising", DOI `10.1145/2648584.2648586`. Connects attribution methodology to budget allocation.
- Ren et al. (2018), "Learning Multi-touch Conversion Attribution with Dual-attention Mechanisms for Online Advertising", arXiv `1808.03737`. Sequential touchpoint modeling; useful but not a causal substitute for experiments.
- Yao et al. (2022), "CausalMTA: Eliminating the User Confounding Bias for Causal Multi-touch Attribution", KDD, DOI `10.1145/3534678.3539108`. Important warning: user preferences confound exposure and conversion, causing biased attribution.

### Platform delivery audits / safety

- Lambrecht & Tucker (2019), "Algorithmic Bias? An Empirical Study of Apparent Gender-Based Discrimination in the Display of STEM Career Ads", Management Science, DOI `10.1287/mnsc.2018.3093`. Ad delivery optimization can create demographic skew even without explicit discriminatory targeting.
- Imana, Korolova & Heidemann (2021), "Auditing for Discrimination in Algorithms Delivering Job Ads", DOI `10.1145/3442381.3450077`. Black-box audit methods across Facebook, Google, and LinkedIn ad delivery.
- Veale & Zuiderveen Borgesius (2022), "Adtech and Real-Time Bidding under European Data Protection Law", German Law Journal, DOI `10.1017/glj.2022.18`. RTB/data-protection legal risk reference.

## Synthesis for future answers

- Do not imply that complete closed-loop "agentic ads" is scientifically settled. The evidence supports components: creative generation/personalization, RL bidding/pacing, causal measurement, and algorithmic delivery audits.
- Authoring consensus: use LLMs to generate structured creative variants, but ground them in hypotheses, rules, brand/claims constraints, and experiments.
- Management consensus: bidding/budgeting is sequential and resource-constrained. Avoid naive "increase budget on winner" logic; consider pacing, delayed conversions, learning windows, and competition.
- Analysis consensus: platform attribution and observational dashboards are evidence, not truth. Prefer randomized lift, holdouts, geo tests, or causal designs where possible.
- Platform consensus: delivery algorithms can create skew. Include demographic/delivery audits where regulated categories, employment, housing, credit, or sensitive audiences may be involved.
- Reddit caveat: there is much more research on Reddit community dynamics than Reddit Ads optimization. Treat Reddit ads as community/context fit + experimentation, not as a mature platform-optimization literature.

## Profile-design takeaway

For specialized agent profiles, recommend separate roles instead of one omni-agent:

1. `ads-author`: creative brief, copy/asset variants, claims/brand/policy checks, test matrix.
2. `ads-manager`: campaign setup, budget pacing, change logs, platform operations, learning-window discipline.
3. `ads-analyst`: incrementality, attribution sanity, MMM/MTA/lift tests, dashboards, causality labels.
4. `platform-ads-operator`: Google/Meta/LinkedIn/Reddit UI/API execution, screenshots/QA, exports, anomaly monitoring.

Potential class-level skills to create later if this work recurs: `ad-creative-testing`, `incrementality-testing`, `ads-data-model`, `platform-delivery-audit`, plus platform API skills for Google Ads, Meta Marketing API, LinkedIn Marketing API, and Reddit Ads API.
