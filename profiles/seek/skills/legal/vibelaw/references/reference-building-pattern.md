# Building Structured Legal References from Source Docs

Pattern from building the VibeLaw reference corpus (2026-05-20). Takes messy source
documents and produces clean, structured reference files wired into the SOUL.

## Source Shape (What You Start With)

Source docs are typically:
- Notes dumps with embedded links wrapped in Google search redirects
- Mixed formatting: markdown, plain text, HTML fragments
- Multiple practice areas interleaved
- Links in format: `++[real-url](https://www.google.com/search?q=real-url)++`

## Target Shape (What You Build)

```
au/reference/
├── README.md                    # Index with one-line per file
├── PRACTICE_AREA_ONE.md         # Per-area: legislation + cases + practical context
├── PRACTICE_AREA_TWO.md         # Same structure
└── ...
```

Each file has:
- Clean direct AustLII links (no Google wrappers, no redirects)
- Case party name + citation + one-line relevance statement
- Practical context (litigation strategy, checklist steps)
- Links to legislation (AustLII for history, gov sites for current)

## Step-by-Step

### 1. Scan source docs for links
```bash
rg -n 'http|austlii|legislation|gov\.au' source-docs/
```

### 2. Clean URLs
The Google-wrapped format is:
```
++[http://www8.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2001/29.html](https://www.google.com/search?q=http://www8.austlii.edu.au/cgi-bin/viewdoc/...)++
```

Extract the REAL URL from inside the `++[...]()` wrapper. Discard the Google search URL.
Convert `http://www8.austlii.edu.au` to `https://www.austlii.edu.au`.

### 3. Group by practice area
Read the source, identify which practice area each case/statute belongs to.
Create one file per area. If a source doc covers multiple areas, split it.

### 4. Write structured reference files
Template:
```markdown
# Topic Name — Australian/Victorian Law

Brief context (1-2 sentences).

## Key Legislation

- **Statute Name (Year)** — what it covers
  - Key section: what it says
  - Full Act: https://austlii.edu.au/...

## Key Cases

1. **Party v Party [YEAR] COURT NUMBER**
   One-line relevance statement.
   https://austlii.edu.au/cgi-bin/viewdoc/...

## Practical Steps / Strategy

- Bullet points
- Checklist items
- What to do next
```

### 5. Wire into SOUL.md
Add a reference table so the agent loads the right file per topic:
```markdown
| `FILE_NAME.md` | When to load — what it covers |
```

### 6. AU localisation
Run user-facing text through Regionaliser CLI. Review for false positives:
"practice areas" (correct noun), "check defences" (correct verb), "program" (correct),
legal terms of art — don't touch these.

### 7. Trim overlap
If you split a big overview file into per-area files, keep only the unique
bits in the overview. Delete content that now lives in the per-area files.
