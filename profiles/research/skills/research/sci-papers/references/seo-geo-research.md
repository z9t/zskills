# SEO / GEO / AEO Scientific Research Bank

Quick reference for building marketing-department skills around SEO, technical SEO, on-page/content SEO, and GEO/AEO/AI-search optimization.

## Classical SEO / technical SEO / on-page SEO

- Ziakis et al. (2019), "Important Factors for Improving Google Search Rank", Future Internet. DOI: 10.3390/fi11020032. Broad SEO factor review and ranking-factor synthesis.
- Luh, Yang & Huang (2016), "Estimating Google’s search engine ranking function from a search engine optimization perspective", Online Information Review. DOI: 10.1108/OIR-04-2015-0112. Attempts to estimate a query-match ranking function from observable factors.
- Mavridis & Symeonidis (2015), "Identifying valid search engine ranking factors in a Web 2.0 and Web 3.0 context for building efficient SEO mechanisms", Engineering Applications of Artificial Intelligence. DOI: 10.1016/j.engappai.2015.02.002.
- Tsuei et al. (2018), "Improving search engine optimization (SEO) by using hybrid modified MCDM models", Artificial Intelligence Review. DOI: 10.1007/s10462-018-9644-0.
- Matošević, Dobša & Mladenić (2021), "Using Machine Learning for Web Page Classification in Search Engine Optimization", Future Internet. DOI: 10.3390/fi13010009. Uses ML to classify web pages by adjustment to SEO recommendations.
- Moreno & Martínez (2013), "Overlapping factors in search engine optimization and web accessibility", Online Information Review. DOI: 10.1108/OIR-04-2012-0063. Shows overlap between accessibility and SEO characteristics.
- Drivas et al. (2021), "Content Management Systems Performance and Compliance Assessment Based on a Data-Driven Search Engine Optimization Methodology", Information. DOI: 10.3390/info12070259. Data-driven SEO schema for CMS/site assessment.
- Giomelakis & Veglis (2015), "Investigating Search Engine Optimization Factors in Media Websites", Digital Journalism. DOI: 10.1080/21670811.2015.1046992. News/media SEO factors.
- Giomelakis & Veglis (2015), "Employing Search Engine Optimization Techniques in Online News Articles", Studies in Media and Communication. DOI: 10.11114/smc.v3i1.683.
- Beel, Gipp & Wilde (2009), "Academic Search Engine Optimization (ASEO)", Journal of Scholarly Publishing. DOI: 10.3138/jsp.41.2.176. Scholar/discoverability optimization; useful analogy for content discoverability.
- Strzelecki (2020), "Google Medical Update: Why Is the Search Engine Decreasing Visibility of Health and Medical Information Websites?", IJERPH. DOI: 10.3390/ijerph17041160. Visibility study around health/YMYL-like search shifts.

## GEO / AEO / AI-search optimization

- Aggarwal et al. (2024), "GEO: Generative Engine Optimization", DOI: 10.1145/3637528.3671900, arXiv:2311.09735. Foundational GEO paper; formalizes generative engines and optimization methods for cited/visible content.
- Bardas et al. (2025), "White Hat Search Engine Optimization using Large Language Models", arXiv:2502.07315. Empirical white-hat GenAI-assisted SEO methods.
- Nestaas, Debenedetti & Tramèr (2024), "Adversarial Search Engine Optimization for Large Language Models", arXiv:2406.18382. Preference manipulation attacks for LLM-powered search/recommendation contexts; important guardrail source.
- Kumar & Lakkaraju (2024), "Manipulating Large Language Models to Increase Product Visibility", arXiv:2404.07981. Strategic text sequence manipulation of product visibility in LLM recommendations; guardrail source.
- Yu, Yang & Ding (2026), "Structural Feature Engineering for Generative Engine Optimization: How Content Structure Shapes Citation Behavior", arXiv:2603.29979. Studies structure/citation behavior in GEO.
- Tian et al. (2026), "Diagnosing and Repairing Citation Failures in Generative Engine Optimization", arXiv:2603.09296. Citation-failure taxonomy and AgentGEO repair approach.
- Zhou et al. (2026), "IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query Generative Engine Optimization", arXiv:2601.13938. Multi-query GEO as constrained/conflicting optimization.
- Yu et al. (2026), "SCI-Defense: Defending Manipulation Attacks from Generative Engine Optimization", arXiv:2605.21948. Defense against GEO manipulation attacks.
- Watanabe & Nakayashiki (2026), "Disentangling Answer Engine Optimization from Platform Growth: A Log-Based Natural Experiment on ChatGPT Referral Traffic", arXiv:2606.04362. AEO referral-traffic measurement; separates optimization impact from platform growth.
- Chen, Wang & Chen (2026), "Navigating the Shift: A Comparative Analysis of Web Search and Generative AI Response Generation", arXiv:2601.16858. Compares web search vs generative AI answer sources.
- Gao et al. (2023), "Enabling Large Language Models to Generate Text with Citations", EMNLP. DOI: 10.18653/v1/2023.emnlp-main.398. Citation-grounded generation benchmark; useful for understanding how sources get cited.

## Practical implications for skills

SEO sub-department should split into:
- technical SEO: crawlability, rendering, sitemap/robots, structured data, page speed/Core Web Vitals, accessibility overlap, indexability, canonicalization, redirects, internal linking.
- on-page SEO: titles, headings, metadata, semantic coverage, entity consistency, intent match, snippets, structured content.
- SEO content: topic clusters, search intent, information gain, E-E-A-T/proof, editorial workflow, refresh cadence.
- SEO analytics: GSC/GA4/log-file analysis, rankings/visibility, crawl/index data, SERP feature tracking.

GEO/AEO sub-department should split into:
- AI-search visibility: measuring citations/mentions in ChatGPT/Perplexity/Gemini/AI Overviews.
- GEO content structure: source-citable chunks, evidence, definitions, tables, summaries, factual consistency, entity clarity.
- citation diagnostics: why content was retrieved but not cited; query/source/citation failure modes.
- AI-search safety/ethics: avoid adversarial manipulation, fake authority, spammy strategic text sequences, and hidden instructions.

Useful Hermes/plugin infrastructure from repo reconnaissance:
- raulvidis/hermes-cloudflare: Cloudflare Browser Rendering plugin for crawling, scraping, screenshots, rendered HTML, Markdown, links, structured extraction. High value for technical SEO/GEO audits.
- anpicasso/hermes-plugin-chrome-profiles: switches Hermes browser tools across authenticated Chrome/Edge profiles. Useful for GSC/GA4/CMS/client accounts.
- NousResearch/hermes-agent-self-evolution: DSPy/GEPA evolutionary skill/prompt optimization. Useful for improving SEO/GEO skills against benchmark tasks.
- pingchesu/hermes-curator-evolver: evidence-driven skill maintenance with reports, dry-run proposals, guarded apply, rollback. Useful governance layer for a growing marketing department.
