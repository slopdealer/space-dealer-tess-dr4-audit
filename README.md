# Cross-survey consistency screen of 4,828 TESS planet candidates, with a Gaia DR4 check of the 15 top-ranked hosts (AS-004)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

[![Paper ID](https://img.shields.io/badge/Paper%20ID-AS--004-111827?style=flat-square)](https://slopdealer.com/research/programs/astronomy/)
[![Program](https://img.shields.io/badge/Program-Space%20Dealer%20Astronomy-0f4c81?style=flat-square)](https://slopdealer.com/research/programs/astronomy/)
[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)](LICENSE)

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-004` | **Version:** `1.0.0` (2026-12-06)

---

## What We Found & Why It Matters

Rather than hunting routine transits, we cross-examined **`4,828` NASA TESS Planet Candidates (`PC`s)** (`4,692` unique TIC stars) across **7 independent astronomical domains** - TESS light curves, Gaia DR3/DR4 astrometry and RVS radial velocities, APOGEE DR17, HARPS `SERVAL` vs `DRS` chromatic pipelines, Hipparcos-Gaia proper-motion anomalies (`PMa`), BEER phase-curve tides, stellar pulsations/flares, transit timing variations (`TTV`s), and a 22-star ZTF chromatic pilot - specifically to isolate systems where independent instruments **directly contradict each other**.

- **`51` clean multi-instrument contradictions (`1.82%`):** After scrubbing `2,029` prior-killed or eclipsing-binary artifacts from the `4,828` PCs, **`51` clean contradictions** (`40` `HIGH_INTEREST_CONTRADICTION` + `11` `NOVEL_CONSTRUCTION_RESIDUAL`) survive across `2,799` purified candidates.
- **Gaia DR4 lists an orbit or acceleration for `7 of the Top 15` (no matched control yet):** Cross-matching all `15/15` top finalists against live 66-month ESA Gaia DR4 resolves **`4` newly published binary orbits** (`TOI-1139.01`, `TOI-7053.01`, `TOI-4416.01`, `TOI-1982.01`) and **`3` nonlinear astrometric accelerations** (`TOI-6246.01`, `TOI-201.02`, `TOI-6650.02`).
- **`8` finalists with quiet Gaia DR4 astrometry (3 are velocity variable in DR4):** The remaining **`8` finalists** stay astrometrically quiet even in 66-month Gaia DR4 despite strong multi-domain tensions, providing a clean, prioritized observational follow-up catalog (`TOI-4588.01`, `TOI-196.01`, `TOI-3185.01`, `TOI-5380.01`, `TOI-4597.01`, `TOI-6798.01`, `TOI-7235.01`, `TOI-4768.01`).
- **Honest null published alongside positives:** Our 22-star ZTF multi-color chromatic pilot returned **`0 / 22`** detections at `>= 5 sigma` (max `2.77 sigma` on `TOI-7024.01`), documented transparently as Class `C6`.

![Cross-Domain Contradiction Audit of 4,828 TESS Planet Candidates Against Gaia DR4](fig1_tess_dr4_contradiction_audit.png)
*Figure 1: Attrition funnel from `4,828` TESS Planet Candidates to `51` clean cross-domain contradictions, class breakdown across `C1-C6`, and live ESA Gaia DR4 resolution of the Top 15 finalists (`7` solved by DR4 orbits/accelerations, `8` open mysteries).*

---

## Contradiction Class Breakdown (Multi-Label Counts)

| Class | In 51-Target Catalog | All Purified Triggers (61)* | Physical Signature |
| --- | ---: | ---: | --- |
| **C1: Low RUWE vs High RV/PMa** | `24` | `24` | Quiet DR3 RUWE (`<1.2`) + clean transit vs `>=5 sigma` RVS/APOGEE/PMa |
| **C2: Transit vs Chromatic RV Split** | `3` | `3` | Clean on-target transit vs `>=30 m/s` HARPS SERVAL-vs-DRS split |
| **C3: Clean Transit/RV vs BEER/Sec./PMa** | `14` | `15` | Planetary transit/RV vs calibrated BEER, secondary eclipse, or PMa |
| **C4: Pulsation/Flare + Planet Coupling** | `10` | `14` | Clean transiting PC coupled to delta Scuti pulsations or superflares |
| **C5: Ephemeris Drift / MMR TTV** | `4` | `9` | Ephemeris drift, precession, or resonant multi-planet TTVs |
| **C6: ZTF Chromatic Divergence** | `0` | `0` | Honest null: `0/22` pilot stars `>= 5 sigma` (max `2.77 sigma`) |

*\*Note: Ten additional purified PCs triggered a single-domain flag with `T_conflict = 0.0 nats` (`CONSISTENT_STANDARD`: 1 in C3, 4 in C4, 5 in C5) and are excluded from the 51-target contradiction catalog.*

## Live ESA Gaia DR4 Resolution (Top 15 Finalists, `15/15` Matched)

| Gaia DR4 Resolution Category | Count | Systems |
| --- | ---: | --- |
| **Resolved: Gaia DR4 NSS Orbit** | `4` | `TOI-1139.01`, `TOI-7053.01`, `TOI-4416.01`, `TOI-1982.01` |
| **Resolved: Gaia DR4 NSS Acceleration** | `3` | `TOI-6246.01`, `TOI-201.02`, `TOI-6650.02` |
| **Open Mystery: Quiet in 66-month DR4** | `8` | `TOI-4588.01`, `TOI-196.01`, `TOI-3185.01`, `TOI-5380.01`, `TOI-4597.01`, `TOI-6798.01`, `TOI-7235.01`, `TOI-4768.01` |

---

## Archive Contents

- `contradictions_51_catalog.csv` & `.json`: Complete 51-target clean cross-domain contradiction catalog.
- `top15_gaia_dr4_resolutions.csv` & `.json`: Live ESA Gaia DR4 NSS resolution table for all Top 15 finalists.
- `canonical_tess_dr4_audit_numbers.json`: Canonical counts, class tallies, source SHA-256s, and limits.
- `fig1_tess_dr4_contradiction_audit.png` & `.pdf`: 300-DPI white-background overview figure.
- `verify_tess_dr4_audit_bundle.py`: Zero-dependency Python 3 verifier (`OVERALL_PASS: True | Errors: 0`).
- `.zenodo.json`, `CITATION.cff`, `LICENSE`: Zenodo metadata, citation file, and MIT license.

---

## Quick Verification

Requires only standard-library Python 3.9+ (pure CPU, no external downloads):

```bash
python verify_tess_dr4_audit_bundle.py
```

Expected final line:

```text
OVERALL_PASS: True | Errors: 0
```

---

## Explicit Scope and Citation

1. **Follow-up targets, not premature claims:** The `8` open mysteries are prioritized observational follow-up targets (high-resolution spectroscopy, adaptive optics, or multi-color transit checks), not claimed confirmed planets or compact objects.
2. **Honest null preserved:** Class `C6` (ZTF chromatic pilot) yielded `0/22` stars above `5 sigma` and is kept explicitly in the archive.

If you use this catalog or follow up any target, please cite `CITATION.cff` (Sean Russell, 2026, Space Dealer, Slop Dealer Research Institute).

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the Zwicky Transient Facility; the Hipparcos mission; the APOGEE survey. Earlier designations and papers for individual objects are credited in the tables and notes above.
