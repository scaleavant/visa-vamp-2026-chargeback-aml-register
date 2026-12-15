# Visa VAMP 2026 Chargeback Matrix & iGaming AML Enforcement Register

Open regulatory and dispute telemetry dataset covering **14 Visa/Mastercard iGaming chargeback reason codes** (with CE 3.0 compelling evidence rules) and **37 audited AML / RG regulatory fines** across major gambling jurisdictions.

- Visa VAMP 2026 Ratios & Playbooks: [iGaming Chargebacks & VAMP 2026 Desk](https://igamingchargebacks.com/)
- Live AML Enforcement Ledger: [iGaming AML Fine Tracker (17 Jurisdictions)](https://igamingamltracker.com/)
- Regional Acquiring & NL KSA Compliance: [Worldpay Netherlands & iDEAL MCC 7995](https://casinopspindex.com/providers/worldpay-netherlands/) | [Germany GGL Casino Payment Methods](https://casinopspindex.com/markets/de/)
- Enterprise Risk Framework: [ScaleAvant iGaming Risk Management Framework](https://scaleavant.com/risk-management/framework/)

## Files Included

| File | Description | Records |
|---|---|---:|
| `vamp_reason_codes_2026.csv` | Visa/Mastercard reason codes, gambling fraud patterns, and CE 3.0 evidence checklists | 14 |
| `aml_enforcement_fines_2026.csv` | Audited UKGC, MGA, AUSTRAC, KSA, Spelinspektionen & state fines with EUR equivalents | 37 |
| `vamp_calculator.py` | Zero-dependency Python CLI computing VAMP bps ratio and `$8/dispute` exposure | CLI |

## Largest Audited Regulatory Enforcement Actions (Top 10 of 37)

| Date | Regulator | Operator | Penalty | Category |
|---|---|---|---|---|
| 2024-12-16 | AUSTRAC (AU) | Entain Australia (Ladbrokes/Neds) | AUD 100M Provision (Court Nov 2026) | ['AML', 'EDD', 'High-Risk Players'] |
| 2024-06-07 | AUSTRAC (AU) | SkyCity Adelaide | AUD 67,000,000 | ['AML/CTF'] |
| 2023-03-28 | UKGC (UK) | William Hill Group (3 entities, incl. Mr Green) | GBP 19,200,000 (UK Record) | ['Social Responsibility', 'AML'] |
| 2025-10-22 | UKGC (UK) | Platinum Gaming (unibet.co.uk) | GBP 10,000,000 | ['Social Responsibility', 'AML', 'Repeat Offence'] |
| 2023-03-23 | UKGC (UK) | 32Red + Platinum Gaming (Kindred) | GBP 7,100,000 | ['Social Responsibility', 'AML'] |
| 2023-01-25 | UKGC (UK) | In Touch Games | GBP 6,100,000 | ['Social Responsibility', 'AML'] |
| 2024-01-10 | UKGC (UK) | Gamesys (Jackpotjoy) | GBP 6,000,000 | ['Social Responsibility', 'AML', 'CDD'] |
| 2026-10-07 | UKGC (UK) | Grosvenor / Rank Group (51 venues) | GBP 5,000,000 | ['AML', 'EDD'] |
| 2026-07-23 | UKGC (UK) | Evolution Malta Holding (B2B) | GBP 4,750,000 | ['AML/CTF', 'Third-Party Due Diligence'] |
| 2025-07-15 | GSC Isle of Man (IM) | Celton Manx | GBP 3,937,500 | ['AML'] |

## Quick CLI Usage

```bash
python vamp_calculator.py --settled 25000 --tc40 180 --tc15 140
```

## Citation & Provenance

Maintained by **ScaleAvant Research** (ORCID `0009-0002-1750-3723`). See `CITATION.cff`.
