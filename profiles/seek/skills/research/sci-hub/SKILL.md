---
name: sci-hub
description: Access paywalled scientific papers via Sci-Hub. Use when you need full-text of papers behind publisher paywalls — Nature, Elsevier, Springer, etc.
---

# Sci-Hub — Scientific Paper Access

## When to use
- Paper behind a paywall and Max needs the full text
- Building reference libraries for academic research
- DOI in hand but no institutional access
- Max says "get me this paper" and it's behind Elsevier/Springer/Nature/etc.

## How it works

Sci-Hub proxies through institutional access to retrieve papers. You need a DOI or direct URL.

### Method 1: DOI
```
https://sci-hub.se/{DOI}
```

### Method 2: Publisher URL
```
https://sci-hub.se/{full-article-url}
```

## Workflow

1. Get the DOI or direct URL of the paper
2. Navigate to Sci-Hub with the DOI appended
3. The PDF should load directly, or you'll get a captcha
4. If captcha: solve it, then the PDF loads
5. Save the PDF to `~/know/max_knowall/AI_Research/Papers/{topic}/`

## Current active domains
Sci-Hub domains rotate. Try in order:
- `sci-hub.se`
- `sci-hub.st`
- `sci-hub.ru`

Use web search `"sci-hub current domain 2026"` if all fail.

## Captcha handling
Sci-Hub occasionally shows a captcha before serving the PDF. You'll need to:
1. Screenshot the captcha
2. Solve it (or ask Max)
3. Submit and proceed

## File naming
Save papers with a clean filename:
`{first_author}_{year}_{short_title}.pdf`

Example: `Vaswani_2017_Attention_Is_All_You_Need.pdf`

## Combining with Anna's Archive
- Search Anna's Archive first for books and older papers
- Use Sci-Hub for DOIs and recent journal articles
- They complement each other — Anna's is stronger for books, Sci-Hub for papers
