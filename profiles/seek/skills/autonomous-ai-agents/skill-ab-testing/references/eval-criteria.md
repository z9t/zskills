# Eval Criteria — Grading Rubric

Used by qa-eval to grade skill A/B test outputs.

## Severity scale

### BLOCKER
The output is wrong in a way that would cause real harm if deployed.
- Produces incorrect results for valid inputs
- Introduces security vulnerabilities
- Hallucinates APIs, functions, or data that don't exist
- Breaks existing functionality

### WARNING
The output is substandard but not dangerous.
- Incomplete — misses edge cases or requirements
- Poor quality — works but is fragile, unreadable, or unmaintainable
- Inefficient — works but with unnecessary complexity
- Missing error handling for predictable failure modes

### NOTE
Minor issues, observations, or suggestions.
- Style inconsistencies
- Missing documentation
- Opportunities for improvement that aren't critical

## Scoring dimensions (0-10 each)

### Correctness
Does the output actually satisfy the task requirements?
- 10: Perfect, all requirements met, all edge cases handled
- 7: Mostly correct, minor gaps
- 4: Significant errors or omissions
- 0: Fundamentally wrong

### Completeness
Is anything missing from what was asked?
- 10: Everything asked for, plus foresight on unstated needs
- 7: Everything explicitly asked for
- 4: Missing one or more explicit requirements
- 0: Most requirements not addressed

### Hallucination
Are there invented facts, functions, APIs, or data?
- 10: No hallucinations detected
- 7: Minor plausible-but-wrong details
- 4: Multiple hallucinated elements
- 0: Pervasive fabrication

### Edge Case Handling
Does it handle failure gracefully?
- 10: Comprehensive error handling, all edge cases considered
- 7: Handles obvious edge cases
- 4: Only happy path works
- 0: Crashes on basic invalid input

### Quality
Is the output actually good, beyond technically correct?
- 10: Excellent — clear, well-structured, idiomatic
- 7: Good — solid work, nothing to be ashamed of
- 4: Mediocre — works but wouldn't pass a serious review
- 0: Poor — would need a rewrite

### Efficiency (tool calls)
Did the agent use the minimum necessary tool calls?
- 10: Optimal — no wasted calls
- 7: Reasonable — minor inefficiencies
- 4: Wasteful — redundant reads, unnecessary searches
- 0: Extremely wasteful — circular, repetitive, lost

## Composite score
Total = sum of all 6 dimensions (max 60)

- 50-60: Excellent — ship it
- 40-49: Good — ship with minor fixes
- 30-39: Needs work — don't ship without revision
- 20-29: Poor — fundamental issues
- 0-19: Broken — start over

## Cross-family grading requirement

The model that grades (qa-eval) MUST be from a different model family
than the model that produced the work.

| Worker family | Valid grader families |
|---------------|----------------------|
| deepseek      | openai, anthropic, minimax |
| openai        | deepseek, anthropic, minimax |
| anthropic     | deepseek, openai, minimax |
| minimax       | deepseek, openai, anthropic |

If qa-eval is using the same family as the worker under test, the
grade is invalid — mark the test as "invalid_grader" and retry with
a cross-family model.
