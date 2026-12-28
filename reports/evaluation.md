# Reproducible evaluation report

**Synthetic simulation only. Not a real-world performance claim.**

Seed `7312026` · 480 records · 360 training, 120 held out.

## Decision threshold comparison

| Threshold | Review queue | Accuracy | Precision | Recall | False alerts | Missed late |
|---:|---:|---:|---:|---:|---:|---:|
| 35% | 49 | 75.8% | 65.3% | 72.7% | 17 | 12 |
| 50% | 33 | 74.2% | 69.7% | 52.3% | 10 | 21 |
| 70% | 14 | 70.0% | 78.6% | 25.0% | 3 | 33 |

Majority-class baseline accuracy: **63.3%**. This baseline does not rank risk; accuracy alone is not sufficient.

## Decision support

A lower threshold usually identifies more potential misses but raises analyst review workload. Select a threshold with operations using the costs of incorrectly escalating versus overlooking a late shipment, rather than optimizing one score in isolation.

The synthetic label includes controlled signal and independent noise. We learn only from pre-outcome fields and evaluate against unseen rows. This experiment is a methodology demonstration, not causal inference or a measured operational improvement.

## Prioritised example shipments

| ID | Region | Score | Observed outcome | Leading contributions | Suggested human follow-up |
|---|---|---:|---|---|---|
| SIM-0161 | France | 96.0% | Late | dispatch_age_hours; missing_first_scan | Verify handover and request physical scan. |
| SIM-0185 | Germany | 88.7% | Late | dispatch_age_hours; missing_first_scan | Verify handover and request physical scan. |
| SIM-0341 | Germany | 87.3% | Late | dispatch_age_hours; missing_first_scan | Verify handover and request physical scan. |
| SIM-0385 | Germany | 85.1% | Late | dispatch_age_hours; missing_first_scan | Verify handover and request physical scan. |
| SIM-0209 | Germany | 81.3% | Late | dispatch_age_hours; missing_first_scan | Verify handover and request physical scan. |
| SIM-0133 | Belgium | 81.0% | Late | dispatch_age_hours; failed_attempt | Review failed delivery and confirm next delivery option. |
| SIM-0257 | Germany | 74.1% | On time | dispatch_age_hours; missing_first_scan | Verify handover and request physical scan. |
| SIM-0217 | Germany | 73.7% | Late | dispatch_age_hours; prior_partner_delay_pct | Request latest event and verify estimated arrival. |

Explore [the scored hold-out dataset](scored_holdout.csv), [the operational SQL KPI output](operational_kpis.csv) and [machine-readable metrics](metrics.json).

Generated from `src/report.py`; rerun on input or model changes. No manual result edits.
