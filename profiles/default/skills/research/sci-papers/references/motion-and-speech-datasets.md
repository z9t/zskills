# Motion Capture & Speech Corpora — Download Sources

Research-grade datasets for animation timing reference. These are raw data archives, not papers — download directly from the source, not via Anna's Archive or sci-papers.

---

## CMU Motion Capture Database

**URL:** http://mocap.cs.cmu.edu  
**Format:** ASF/AMC text format, BVH export available  
**Contents:** 2,605 human motion sequences (walking, running, dancing, sports, etc.)

```
# Direct download example for a specific sequence
curl -O http://mocap.cs.cmu.edu/text/feet.tar.gz
curl -O http://mocap.cs.cmu.edu/text/Subject10/10_03.amc
```

Categories: Object motion, Wall motion, Camera data, Full body, Face, Hands  
License: CMU license (academic use)  
Note: Website has raw HTML browsing — find sequence ID then download by subject/trial

---

## AMASS (Archive of Motion Capture as Surface Shapes)

**Paper:** https://arxiv.org/abs/1909.12974  
**Data:** https://amass.is.tue.mpg.de/  
**Format:** SMPL/SMPLH mesh sequences (NPZ), BVH  
**Contents:** 40+ hours of motion from 11 datasets unified into SMPL format

```
# Register and download from:
# https://amass.is.tue.mpg.de/
# 9 datasets: ACCAD, BioMotionLab, BMLmovi, CMU, Eyes, HDM05, KIT, MPI_Limits, MPI_Mosh
```

License: Various per-source dataset licenses  
Note: Requires registration; dataset is large (~10GB+)

---

## TIMIT (TIMIT Acoustic-Phonetic Continuous Speech Corpus)

**Source:** NIST/LDC (Linguistic Data Consortium)  
**Catalog:** https://catalog.ldc.upenn.edu/LDC93S1  
**Format:** .wav audio + .phn phonetic transcripts + .wrd word transcripts  
**Contents:** 630 speakers, 8 dialects, 10 sentences each, ~24k utterances

Note: Requires LDC membership or purchase. Academic institutions often have licenses.  
Alternative: Use `speech_commands` dataset (open) as free alternative.

---

## CMU Arctic Speech Databases

**URL:** https://www.speech.cs.cmu.edu/african/data/  
**Format:** .wav + .txt (phonetic transcription)  
**Contents:** African American English speakers (US), multi-speaker speech synthesis data

Additional Arctic databases:
- `http://www.speech.cs.cmu.edu/priortone/african/` — prior work on tone
- `http://www.speech.cs.cmu.edu/speech/synthesis/ arctic_data/` — main collection

License: CMU usage terms  
Note: Used for speech synthesis research and voice cloning

---

## Key Insight for Animation Research

These datasets are primarily useful for:
- **CMU MoCap**: Walk cycle timing, weight shifts, overlapping action reference
- **AMASS**: Unified format for ML motion models, SMPL mesh data
- **TIMIT**: Speech gesture timing, mouth shape reference for sync
- **CMU Arctic**: Voice synthesis timing benchmarks

None of these should be sought through Anna's Archive or paper search tools — they are data downloads, not documents.