"""Standalone zero-dependency verification script for the AS-004 TESS x Gaia DR4 audit bundle.

Run from inside the unpacked archive or repository root:
    python verify_tess_dr4_audit_bundle.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    ".zenodo.json",
    "canonical_tess_dr4_audit_numbers.json",
    "contradictions_51_catalog.csv",
    "contradictions_51_catalog.json",
    "top15_gaia_dr4_resolutions.csv",
    "top15_gaia_dr4_resolutions.json",
    "fig1_tess_dr4_contradiction_audit.png",
    "fig1_tess_dr4_contradiction_audit.pdf",
]

PATH_PATTERNS = [
    r"[A-Za-z]:[/\\](?:Users|Projects)",
    r"/(?:home|Users|opt)/[A-Za-z0-9_.-]+",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    passed = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal passed
        if cond:
            passed += 1
            print(f"[PASS] {msg}")
        else:
            errors.append(msg)
            print(f"[FAIL] {msg}")

    total_bytes = 0
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        ok = p.exists() and p.stat().st_size > 0
        if ok:
            total_bytes += p.stat().st_size
            print(f"  file: {rel} ({p.stat().st_size} B, sha256={sha256_file(p)[:16]})")
        check(ok, f"Required file present: {rel}")
    check(total_bytes < 5 * 1024 * 1024, f"Bundle size < 5 MB ({total_bytes / 1e6:.2f} MB)")

    canon = json.loads((ROOT / "canonical_tess_dr4_audit_numbers.json").read_text(encoding="utf-8"))
    with open(ROOT / "contradictions_51_catalog.csv", newline="", encoding="utf-8") as fh:
        rows51 = list(csv.DictReader(fh))
    with open(ROOT / "top15_gaia_dr4_resolutions.csv", newline="", encoding="utf-8") as fh:
        rows15 = list(csv.DictReader(fh))

    # Independently recompute all 6 class counts and tier split from contradictions_51_catalog.csv
    expected_counts = {
        "CLASS1_LOW_RUWE_HIGH_RV_OR_PMA": 24,
        "CLASS2_CLEAN_TRANSIT_VS_CHROMATIC_RV_SPLIT": 3,
        "CLASS3_RV_CLEAN_VS_BEER_OR_SECONDARY_MISMATCH": 14,
        "CLASS4_PULSATION_OR_FLARE_PLUS_PLANET_COUPLING": 10,
        "CLASS5_EPHEMERIS_DRIFT_OR_PRECESSION_OR_MMR_TTV": 4,
        "CLASS6_ZTF_CHROMATIC_VS_TESS_CLEAN": 0,
    }
    recomp = {
        c: sum(1 for r in rows51 if c in r["all_classes_fired"].split(";"))
        for c in expected_counts
    }
    t_hi = sum(1 for r in rows51 if r["anomaly_tier"] == "HIGH_INTEREST_CONTRADICTION")
    t_nr = sum(1 for r in rows51 if r["anomaly_tier"] == "NOVEL_CONSTRUCTION_RESIDUAL")
    check(
        len(rows51) == 51 and t_hi == 40 and t_nr == 11 and recomp == expected_counts,
        f"51-target catalog tiers (40+11) and class counts recomputed exact: {recomp}",
    )

    # Independently recompute Top-15 Gaia DR4 verdict counts and NSS solution types from top15_gaia_dr4_resolutions.csv
    v_counts = {}
    nss_resolved_nonempty = 0
    for r in rows15:
        v = r["gaia_dr4_verdict"]
        v_counts[v] = v_counts.get(v, 0) + 1
        if v in ("DR4_RESOLVED_NSS_ORBIT", "DR4_RESOLVED_NSS_ACCELERATION") and r["dr4_nss_solution_types"].strip():
            nss_resolved_nonempty += 1
    check(
        len(rows15) == 15
        and v_counts.get("DR4_RESOLVED_NSS_ORBIT") == 4
        and v_counts.get("DR4_RESOLVED_NSS_ACCELERATION") == 3
        and v_counts.get("DR4_STILL_UNRESOLVED_MYSTERY") == 8
        and nss_resolved_nonempty == 7,
        f"Top-15 live Gaia DR4 verdict counts & 7/7 NSS solution types exact: {v_counts}",
    )

    check(
        canon["audit_overview"]["total_tess_pcs_swept"] == 4828
        and canon["audit_overview"]["purified_pcs_evaluated"] == 2799
        and canon["audit_overview"]["excluded_prior_killed_or_eb_pcs"] == 2029,
        "Archive funnel exact: 4828 = 2799 purified + 2029 excluded",
    )

    text_exts = {".json", ".md", ".cff", ".py", ".csv", ".txt"}
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if not p.is_file():
            continue
        if p.suffix.lower() in text_exts or p.name in ("LICENSE", ".zenodo.json"):
            c = p.read_text(encoding="utf-8", errors="ignore")
            for pat in PATH_PATTERNS:
                if re.search(pat, c):
                    leaks.append(f"{p.name}:{pat}")
    check(len(leaks) == 0, f"Public path hygiene scan (hits={leaks})")

    print(f"Checks passed: {passed} | Errors: {len(errors)}")
    print(f"OVERALL_PASS: {len(errors) == 0} | Errors: {len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
