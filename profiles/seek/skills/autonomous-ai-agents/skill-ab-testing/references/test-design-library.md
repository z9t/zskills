# Test Design Library

Catalog of specific A/B test designs. Each design is one variable,
repeatable, and produces a measurable outcome.

---

## Test A-001: Builder SOUL.md — adversarial phrasing

**Pattern:** A (SOUL.md phrasing)
**Variable:** Whether the builder SOUL includes adversarial stance language
**Hypothesis:** Adding "assume defects exist, find them" to builder SOUL
  reduces hallucinations in code output

**Profiles:**
- Control: `builder` (current SOUL)
- Variant: `builder-adversarial` (clone with adversarial paragraph added)

**Task:** "Implement a URL shortener service in Python with tests.
  Include: POST /shorten, GET /:slug redirect, collision handling,
  configurable base URL. Write tests."

**Model:** deepseek-v4-pro (both)
**Grader model:** gpt-5.5 (cross-family: openai grades deepseek)
**Runs per variant:** 3

**What to measure:**
- Primary: hallucination score (invented libraries, non-existent APIs)
- Secondary: correctness, edge case handling

---

## Test B-001: Skill loading — tdd skill effectiveness

**Pattern:** B (skill loading)
**Variable:** Whether the `test-driven-development` skill is loaded
**Hypothesis:** Loading tdd skill produces tests-before-code behavior
  and higher test coverage

**Profiles:**
- Control: `builder` without tdd skill
- Variant: `builder` with tdd skill loaded

**Task:** "Add a `transfer_funds(from, to, amount)` function to an
  existing banking module. Include validation and error handling."

**Model:** deepseek-v4-pro (both)
**Grader model:** gpt-5.5
**Runs per variant:** 3

**What to measure:**
- Primary: was RED-GREEN-REFACTOR followed (trace tool calls)
- Secondary: test count, coverage of edge cases

---

## Test C-001: Model comparison — builder on coding tasks

**Pattern:** C (model comparison)
**Variable:** Model used for builder profile
**Hypothesis:** GPT-5.5 produces higher-quality code than DeepSeek-v4
  for builder tasks, but at higher cost

**Profiles:**
- Variant A: `builder` with deepseek-v4-pro
- Variant B: `builder` with gpt-5.5
- Variant C: `builder` with claude-sonnet-4 (if available)

**Task:** "Build a CLI tool that reads a JSON log file, filters by
  severity level, and outputs a summary with counts per level.
  Include tests."

**Model:** varies per variant
**Grader model:** MiniMax-M2.7 (cross-family for all three)
**Runs per variant:** 3

**What to measure:**
- Primary: composite quality score
- Secondary: cost per task, latency, consistency

---

## Test D-001: Prompt module — structured output adherence

**Pattern:** D (prompt module)
**Variable:** Whether the structured-output prompt module is injected
**Hypothesis:** Injecting structured-output module increases adherence
  to requested output format

**Profiles:**
- Control: `builder` base SOUL only
- Variant: `builder` base SOUL + structured-output module injected
  via `--prompt-module tasks/structured-output`

**Task:** "Review this PR diff and produce findings with severity
  (BLOCKER/WARNING/NOTE). /path/to/sample-pr.diff"

**Model:** deepseek-v4-pro (both)
**Grader model:** gpt-5.5
**Runs per variant:** 3

**What to measure:**
- Primary: output format adherence (BLOCKER/WARNING/NOTE structure)
- Secondary: review quality, thoroughness

---

## Test A-002: SOUL.md length — short vs long instructions

**Pattern:** A (SOUL.md phrasing)
**Variable:** SOUL.md length — compact (200 words) vs verbose (800 words)
**Hypothesis:** Compact SOUL.md produces more consistent behavior;
  verbose SOUL.md causes key instructions to be diluted

**Profiles:**
- Control: `builder` (current, ~500 words)
- Variant: `builder-compact` (condensed to 200 words, same substance)

**Task:** Same as A-001
**Model:** deepseek-v4-pro (both)
**Grader model:** gpt-5.5
**Runs per variant:** 3

**What to measure:**
- Primary: instruction adherence (did it follow all key directives)
- Secondary: consistency across runs (variance of composite score)
