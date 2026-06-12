# NotebookLM Source Upload Workflow

## Downloading Hermes docs from sitemap

The Hermes docs site (Docusaurus) has a sitemap at `/docs/sitemap.xml`. Extract URLs:

```bash
curl -sL 'https://hermes-agent.nousresearch.com/docs/sitemap.xml' | grep -o 'https://[^<]*' | grep -v '/search$'
```

## Extracting HTML to markdown

Docusaurus pages have `<main>` tags. Strip HTML:

```python
import re, html
m = re.search(r'<main[^>]*>(.*?)</main>', content, re.DOTALL)
text = m.group(1)
text = re.sub(r'<[^>]+>', '\n', text)
text = html.unescape(text)
text = re.sub(r'\n{3,}', '\n\n', text)
```

## Combining files for 50-source limit

Concatenate related docs into combined files. For Hermes docs, the groupings were:
1. CLI + commands (4 files)
2. Config + env (2 files)
3. Tools + skills (6 files)
4. Architecture + internals (7 files)
5. MCP + integration (7 files)
6. Guides + tutorials (7 files)
7. Plugin development (10 files)
8. Automation + cron (4 files)
9. Delegation + agents (3 files)
10. Providers + auth (9 files)
11. Migration + teams (2 files)
12. Model catalog (1 file)
13. Features overview (1 file)

## Creating notebooks from combined files

```bash
# Create notebook
nlm notebook create "Notebook Name"

# Add each combined file
for f in combined/*.md; do
    nlm source add "<notebook-id>" --file "$f"
done

# Verify
nlm notebook get "<notebook-id>" | grep source_count
```
