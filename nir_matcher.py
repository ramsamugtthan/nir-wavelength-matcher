#!/usr/bin/env python3
"""Match measured NIR peaks (nm) against simplified polymer reference bands."""

from __future__ import annotations

import argparse
import json
from typing import Sequence

SIGNATURES: dict[str, list[int]] = {
    "PET": [1130, 1410, 1660, 1950, 2130],
    "HDPE": [1215, 1395, 1730, 1765, 2310],
    "LDPE": [1215, 1400, 1730, 1760, 2310],
    "PP": [1195, 1395, 1700, 1730, 2275],
    "PVC": [1185, 1430, 1715, 2265],
    "PS": [1145, 1680, 2150, 2300],
}


def match_peaks(observed: Sequence[float], tolerance_nm: float = 20.0) -> list[dict[str, object]]:
    results: list[dict[str, object]] = []
    for resin, ref_peaks in SIGNATURES.items():
        matched = [r for r in ref_peaks if any(abs(o - r) <= tolerance_nm for o in observed)]
        score = round(len(matched) / len(ref_peaks), 3)
        results.append({"resin": resin, "score": score, "matched_nm": matched})
    results.sort(key=lambda x: float(x["score"]), reverse=True)
    return results


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Match NIR peaks (nm) to candidate polymers.")
    parser.add_argument("peaks", nargs="+", type=float, help="Observed wavelengths in nm.")
    parser.add_argument("--tol", type=float, default=20.0, help="Match tolerance in nm.")
    args = parser.parse_args(argv)
    print(json.dumps(match_peaks(args.peaks, args.tol), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
