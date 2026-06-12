# Comparative Analysis Pattern

After parsing external session files, pull equivalent stats from the local ledger
(`agentlog_active/ledger.sqlite`) to build a side-by-side comparison. This pattern
turned up actionable insights (Google Workspace gap, memory architecture superiority,
business-ops use case) that a solo external parse would have missed.

## Workflow

### 1. Parse external data

Use `scripts/parse_external_sessions.py` (copy, configure DATA_BASE + OUT_DIR).
Collect: session count, tool profile, project list, token totals, classification buckets,
MCP servers detected, models, session size distribution.

### 2. Pull local comparison data

Query the local ledger for the same provider only (apples-to-apples):

```sql
-- Session counts by classification
SELECT provider, COUNT(*), 
  SUM(CASE WHEN soop_flag='soop' THEN 1 ELSE 0 END) as soop,
  SUM(CASE WHEN soop_flag='no_soop' THEN 1 ELSE 0 END) as no_soop,
  SUM(CASE WHEN soop_flag='unknown' THEN 1 ELSE 0 END) as unknown
FROM sessions WHERE provider='claude_code';

-- Top tools for same provider
SELECT tc.tool_name, COUNT(*) as cnt
FROM tool_calls tc JOIN sessions s ON tc.session_id = s.session_id
WHERE s.provider = 'claude_code' GROUP BY tc.tool_name ORDER BY cnt DESC LIMIT 30;

-- Token/cost totals
SELECT SUM(total_tokens), SUM(input_tokens), SUM(output_tokens), SUM(estimated_cost_usd)
FROM costs c JOIN sessions s ON c.session_id = s.session_id
WHERE s.provider = 'claude_code';

-- Model diversity
SELECT c.model, COUNT(DISTINCT c.session_id), SUM(c.total_tokens)
FROM costs c JOIN sessions s ON c.session_id = s.session_id
WHERE s.provider = 'claude_code' AND c.model IS NOT NULL
GROUP BY c.model ORDER BY tokens DESC;

-- Specific tool categories for gap analysis
-- Browser testing
SELECT COUNT(*) FROM tool_calls tc JOIN sessions s ON tc.session_id = s.session_id
WHERE s.provider = 'claude_code' AND tc.tool_name LIKE '%playwright%';
-- Email/Workspace
SELECT COUNT(*) FROM tool_calls tc JOIN sessions s ON tc.session_id = s.session_id
WHERE s.provider = 'claude_code' AND (tc.tool_name LIKE '%google_workspace%' OR tc.tool_name LIKE '%gmail%');
-- Task orchestration
SELECT COUNT(*) FROM tool_calls tc JOIN sessions s ON tc.session_id = s.session_id
WHERE s.provider = 'claude_code' AND tc.tool_name IN ('Agent','TaskCreate','TaskUpdate','TaskList');
```

### 3. Scan external memory files

Read the external user's `memory/MEMORY.md` index files. Key signals:
- `type` taxonomy usage
- `originSessionId` provenance
- Wikilink cross-references
- Status markers ("Complete", "In progress")
- Business ops integration depth (Google Workspace, email, Drive)
- Personal/health dimension (NDIS, medical, family)

### 4. Write the comparative report

Structure:
1. **What THEY can learn from US** — gaps in their tooling vs ours
2. **What WE can learn from THEM** — gaps in our tooling vs theirs
3. **What jumps out** — novel patterns, surprising usage, structural insights
4. **Recommendations** — actionable for both sides
5. **Raw parse notes** — reproducibility record

### 5. Output shape

```
analysis/
  <name>/
    know.md         — knowledge digest (who, what, projects, tools)
    eval.md         — evaluation digest (buckets, throughput, comparison table)
    summary.json    — structured data
  comparative-analysis.md  — the main report
```

## When to use this pattern

- Cross-user agent usage comparison (different domains, different tool profiles)
- Fleet audit (multiple agents/machines, same provider)
- "What does good look like?" — studying a more advanced user's patterns
- Pre-migration analysis (what will we lose/gain switching approaches)

## When NOT to use

- Single-session inspection (just run the parse script)
- Live monitoring (use `session_files_parse run`)
- Your own sessions (use the cron pipeline)
