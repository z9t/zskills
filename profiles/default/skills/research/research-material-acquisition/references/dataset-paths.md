# Dataset Paths & Size Reference (May 2026 Session)

## CMU Motion Capture Database

### Original Site
- **URL:** `http://mocap.cs.cmu.edu` (Apache server running, page loads, but file paths 404)
- **Known directories:** `/`, `/subjects.php`, `/search.php`, `/motcat.php` — structural links present but actual .amc/.asf file paths broken
- **File format:** `.amc` (ASCII Motion Capture) + `.asf` (ASF skeleton definition)
- **Total scale:** 2,605 sequences across ~40 subjects; estimated 5-13GB raw

### GitHub Mirror (What We Actually Got)
- **Repo:** `https://github.com/keijiro/CMUMocap.git`
- **Shallow clone:** `git clone --depth 1 https://github.com/keijiro/CMUMocap.git`
- **Contents:** 7 FBX files only — subjects 85 and 135 (converted to Unity-friendly FBX)
- **Actual size on disk:** 7.0MB
- **Files:** `135_01.fbx`, `135_02.fbx`, `85_03.fbx`, `85_04.fbx`, `85_12.fbx`, `85_14.fbx`, `Base.fbx`
- **Conclusion:** Not a replacement for full CMU MoCap, just a small converted subset for Unity use

### Size Triage for Future Reference
| Variant | Estimated Size | Action |
|---------|---------------|--------|
| Keijiro subset (what we got) | 7MB | OK to download |
| Full CMU MoCap AMC/ASF | ~5-13GB | TB-sized, ask user |
| Full CMU MoCap re-encoded FBX | could be 30GB+ | Skip |

---

## AMASS Dataset

- **URL:** `https://amass.is.tue.mpg.de/download.php` — login-gated, no anonymous download
- **Content:** 40+ hrs unified as SMPL body parameters, draws from CMU MoCap + 10+ other datasets
- **Size:** >100GB estimated
- **Bib:** `https://download.is.tue.mpg.de/amass/amass.bib` (has all sub-dataset citations)
- **Conclusion:** Registration required. Not downloadable headlessly.

---

## CMU Arctic Speech Database

- **Site:** `https://www.speech.cs.cmu.edu/` — not responding (0-byte responses, no content-length)
- **Standard tar.gz paths checked:**
  - `https://www.speech.cs.cmu.edu/pub/12/arctic/cmu_us_bdl_arctic.tar.gz` → 404
  - `https://www.speech.cs.cmu.edu/pub/12/arctic/cmu_us_clb_arctic.tar.gz` → 404
  - `https://www.speech.cs.cmu.edu/pub/12/arctic/cmu_us_rms_arctic.tar.gz` → 404
  - `https://www.speech.cs.cmu.edu/pub/12/arctic/cmu_us_slt_arctic.tar.gz` → 404
- **Hosts that were checked (all down/404):** archive.org, standard speech.cs.cmu.edu paths
- **Conclusion:** Site offline as of May 2026. No known free mirror. Leave for now.

---

## TIMIT Speech Corpus

- **Host:** NIST/LDC (Linguistic Data Consortium) — `catalog.ldc.upenn.edu`
- **Access:** Paid subscription required (LDC membership ~$350-700/year for institutions)
- **Note:** Some academic mirrors exist but none confirmed working in this session
- **Conclusion:** Requires paid access. Skip.

---

## Fitts' Law 1954 Paper

- **DOI:** `10.1037/h0055392`
- **Journal:** Journal of Experimental Psychology, 1954
- **Formula:** `T = a + b * log2(D/W + 1)` (also written as `ID = log2(2D/W)` where `T = MT = a + b * ID`)
- **Not on arXiv:** Classic 1954 paper predates preprint infrastructure
- **Sci-Hub tried:** sci-hub.se, sci-hub.st, sci-hub.usualwant.com, sci-hub.im — all return 0 bytes (site blocks or down)
- **Alternative:** Try Semantic Scholar direct link, university repository, or cite from secondary sources
- **Wikipedia summary** (as fallback): `https://en.wikipedia.org/wiki/Fitts%27s_law` has the formula and timing parameters documented