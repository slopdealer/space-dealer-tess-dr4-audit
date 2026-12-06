# Cross-Domain Contradiction Audit of 4,828 TESS Planet Candidates Against Live Gaia DR4

**Brand:** Space Dealer · Slop Dealer Research Institute  
**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-004` (`https://slopdealer.com/research/papers/as-004/`)  
**Version:** `1.0.0` (2026-12-06)

---

## Overview

This public dataset audits **`4,828` NASA TESS Planet Candidates (PCs)** (`4,692` unique TIC stars) across TESS light curves, Gaia DR3 astrometry and RVS radial velocities, APOGEE DR17, HARPS SERVAL vs DRS reductions, HGCA/Kervella proper-motion anomalies (`PMa`), BEER/secondary-eclipse checks, stellar pulsations/flares, transit timing variations (`TTVs`), and a 22-star ZTF chromatic pilot. After excluding `2,029` prior-killed or eclipsing-binary artifacts, **`51` clean multi-domain contradictions** (`40` `HIGH_INTEREST_CONTRADICTION` + `11` `NOVEL_CONSTRUCTION_RESIDUAL`) emerge inside the `2,799` purified PCs (`1.82%`).

### Contradiction Class Breakdown (Multi-Label Counts)

| Class | In 51-Target Catalog | All Purified Triggers (61)* | Physical Signature |
| --- | ---: | ---: | --- |
| **C1: Low RUWE vs High RV/PMa** | `24` | `24` | Quiet DR3 RUWE (`<1.2`) + clean transit vs `>=5 sigma` RVS/APOGEE/PMa |
| **C2: Transit vs Chromatic RV Split** | `3` | `3` | Clean on-target transit vs `>=30 m/s` HARPS SERVAL-vs-DRS split |
| **C3: Clean Transit/RV vs BEER/Sec./PMa** | `14` | `15` | Planetary transit/RV vs calibrated BEER, secondary eclipse, or PMa |
| **C4: Pulsation/Flare + Planet Coupling** | `10` | `14` | Clean transiting PC coupled to delta Scuti pulsations or superflares |
| **C5: Ephemeris Drift / MMR TTV** | `4` | `9` | Ephemeris drift, precession, or resonant multi-planet TTVs |
| **C6: ZTF Chromatic Divergence** | `0` | `0` | Honest null: `0/22` pilot stars `>= 5 sigma` (max `2.77 sigma`) |

*Note: Ten additional purified PCs triggered a single-domain flag with `T_conflict = 0.0 nats` (`CONSISTENT_STANDARD`: 1 in C3, 4 in C4, 5 in C5) and are excluded from the 51-target contradiction catalog.*

### Live ESA Gaia DR4 Resolution (Top 15 Finalists, `15/15` Matched)

| Gaia DR4 Resolution Category | Count | Systems |
| --- | ---: | --- |
| **Resolved: Gaia DR4 NSS Orbit** | `4` | `TOI-1139.01`, `TOI-7053.01`, `TOI-4416.01`, `TOI-1982.01` |
| **Resolved: Gaia DR4 NSS Acceleration** | `3` | `TOI-6246.01`, `TOI-201.02`, `TOI-6650.02` |
| **Open Mystery: Quiet in 66-month DR4** | `8` | `TOI-4588.01`, `TOI-196.01`, `TOI-3185.01`, `TOI-5380.01`, `TOI-4597.01`, `TOI-6798.01`, `TOI-7235.01`, `TOI-4768.01` |

- **Honest Null (Class 6 ZTF Chromatic Pilot):** `0 / 22` stars crossed `|z_chrom| >= 5 sigma` (max `2.77 sigma` on `TOI-7024.01`).
- **Explicit Scope:** The `8` open mysteries are high-priority observational follow-up targets (NOT claimed confirmed planets or compact objects).

## Archive Contents

- `contradictions_51_catalog.csv` & `.json`: Complete 51-target clean cross-domain contradiction catalog.
- `top15_gaia_dr4_resolutions.csv` & `.json`: Live ESA Gaia DR4 NSS resolution table for all Top 15 finalists.
- `canonical_tess_dr4_audit_numbers.json`: Canonical counts, class tallies, source SHA-256s, and limits.
- `fig1_tess_dr4_contradiction_audit.png` & `.pdf`: 300-DPI white-background overview figure.
- `verify_tess_dr4_audit_bundle.py`: Zero-dependency Python 3 verifier (`OVERALL_PASS: True | Errors: 0`).
- `.zenodo.json`, `CITATION.cff`, `LICENSE`: Zenodo metadata, citation file, and MIT license.

## Quick Verification

```bash
python verify_tess_dr4_audit_bundle.py
```
