# Australian Case Law Search Patterns

Quick-reference search patterns for finding Australian case law via AustLII.

## Common Legal Questions → Search Terms

### Copyright / Fair Dealing
```
site:austlii.edu.au "fair dealing" AND "Copyright Act"
site:austlii.edu.au "s41" AND copyright AND "criticism or review"
```
Key cases: IceTV v Nine Network [2009] HCA 14, Copyright Agency v NSW [2007] FCA

### Defamation
```
site:austlii.edu.au defamation AND "defamatory imputation"
site:austlii.edu.au "serious harm" AND defamation
```
Key cases: Dow Jones v Gutnick [2002] HCA 56, Hockey v Fairfax [2015] FCA

### Consumer Law / ACL
```
site:austlii.edu.au "misleading or deceptive" AND "s18"
site:austlii.edu.au "unconscionable conduct" AND ACL
```
Key cases: ACCC v TPG Internet [2013] HCA 54, ASIC v Kobelt [2019] HCA 18

### Software / Tech Copyright
```
site:austlii.edu.au "computer program" AND copyright
site:austlii.edu.au "s47D" AND "computer program"
```
Key cases: Data Access v Powerflex [1999] HCA 49

### Privacy
```
site:austlii.edu.au "APP" AND "Privacy Act"
site:austlii.edu.au "notifiable data breach"
```

### Traffic / Everyday
```
site:austlii.edu.au "Road Safety Act" AND sentencing
site:austlii.edu.au self-defence AND assault
```

## Federal Court Registry Search

For party litigation history (not judgment text):
```bash
comcourts-search --name "[PARTY]" --partial --json
```
See `references/comcourts-search-reference.md` for full usage.

## Citation Verification

Pattern: `https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/{COURT}/{YEAR}/{NUMBER}.html`

Example: `https://www.austlii.edu.au/cgi-bin/viewdoc/au/cases/cth/HCA/2009/14.html`
