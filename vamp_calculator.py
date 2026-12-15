#!/usr/bin/env python3
"""Visa VAMP 2026 Combined Ratio & Dispute Fine Exposure Calculator.
Formula: VAMP Ratio = (TC40 Fraud Reports + TC15 Non-Fraud Disputes) / Settled Visa Transactions.
Usage: python vamp_calculator.py --settled 25000 --tc40 180 --tc15 140
"""
import argparse
import json


def calc_vamp(settled: int, tc40: int, tc15: int) -> dict:
    total = tc40 + tc15
    ratio_pct = (total / max(1, settled)) * 100.0
    bps = round(ratio_pct * 100, 1)
    if bps >= 220 and total >= 1500:
        tier = "EXCESSIVE (Acquirer & Merchant Enforcement — $8/dispute)"
        est_fine = total * 8
    elif bps >= 150 and total >= 1500:
        tier = "ABOVE_2026_THRESHOLD (Post-Apr 2026 Excessive — $8/dispute)"
        est_fine = total * 8
    elif bps >= 90:
        tier = "WARNING_WATCHLIST (Pre-enforcement remediation required)"
        est_fine = 0
    else:
        tier = "SAFE_ZONE"
        est_fine = 0
    return {
        "settled_tx": settled,
        "tc40_fraud": tc40,
        "tc15_disputes": tc15,
        "combined_count": total,
        "vamp_ratio_pct": round(ratio_pct, 3),
        "vamp_bps": bps,
        "status": tier,
        "estimated_monthly_visa_fee_usd": est_fine,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--settled", type=int, default=25000)
    ap.add_argument("--tc40", type=int, default=180)
    ap.add_argument("--tc15", type=int, default=140)
    args = ap.parse_args()
    print(json.dumps(calc_vamp(args.settled, args.tc40, args.tc15), indent=2))
