# Yu Chen | Applied AI & Supply Chain

**Fulfillment performance · Business analysis · Digital transformation · Applied AI**
Paris region, France | [LinkedIn](https://www.linkedin.com/in/yu-chen-yc/)

[![Portfolio evaluation](https://github.com/citrus-13/ai-supply-chain-portfolio/actions/workflows/evaluate.yml/badge.svg)](https://github.com/citrus-13/ai-supply-chain-portfolio/actions/workflows/evaluate.yml)

I work at the intersection of supply chain operations, data and digital solutions. My professional background includes carrier performance, operational issue analysis, requirements, functional acceptance testing, workflow improvement and industrial supply chain. This portfolio demonstrates practical, independent projects and reproducible experiments rather than confidential employer work.

## Featured project · Fulfillment risk intelligence

**Business question:** How can an operations team identify which shipments may miss their delivery promise, and prioritise review while controlling false alerts?

The repository runs a complete, lightweight data-to-decision pipeline on a generated, reproducible shipment dataset. **No real customer, company or carrier records are used.**

```mermaid
flowchart LR
    A[Synthetic shipment events] --> B[Validation]
    B --> C[SQLite operational KPIs]
    B --> D[Separate training and evaluation sets]
    D --> E[Python logistic regression]
    E --> F[Risk scoring and explanation]
    F --> G[Threshold comparison]
    C --> H[Operations report]
    G --> H
    H --> I[Human review]
```

![Generated threshold trade-off report](reports/thresholds.svg)

**Explore the actual output:** [evaluation report](reports/evaluation.md) · [metrics JSON](reports/metrics.json) · [scored hold-out CSV](reports/scored_holdout.csv) · [SQL KPIs](reports/operational_kpis.csv)

At the default configuration, 480 simulated shipments are generated with a fixed seed; 360 are used to fit a logistic regression and 120 are reserved for evaluation. The report compares review workload, precision, recall and accuracy at three probability thresholds with a majority-class baseline. The numerical results are **simulation results, not commercial impact**. The model learns from pre-outcome inputs only. Action recommendations are transparent business rules, not an LLM.

| Engineering step | Evidence |
|---|---|
| Data schema, validation, split and model | [`src/fulfillment.py`](src/fulfillment.py) |
| SQL operational analytics | [`sql/operational_kpis.sql`](sql/operational_kpis.sql) |
| Report generation | [`src/report.py`](src/report.py) |
| Automated tests & CI | [`tests/`](tests/) · [workflow](.github/workflows/evaluate.yml) |

## More case studies

| Project | Demonstrates | Verified status |
|---|---|---|
| [NileLink — voice-to-catalog](cases/nilelink.md) | Speech-to-structured fields, ambiguity controls, multilingual commerce | 107 offline mocked-provider voice tests and 21 separate storefront tests passed |
| [Connected devices — integration explorer](cases/connected-devices.md) | Device API integration, permission boundaries, state verification | Local device status observed, physical movement and video remain unverified |

## Run and refresh the analysis

Python 3.10+; no third-party packages, API keys, live credentials or external data downloads.

```bash
python3 -B -m unittest discover -s tests -v
python3 -B src/report.py
# Run another synthetic scenario without overwriting the checked-in evidence:
python3 -B src/report.py --seed 7312027 --records 1000 --out /tmp/fulfillment-scenario
```

CI checks tests and regenerates the outputs from source on code changes. The workflow can also be started manually with a different seed or record count; its job summary displays computed metrics and decisions. No fake live business feeds or private data. The committed demo is reproducible and CI fails when the checked-in outputs drift from the default regeneration.

Read the [data dictionary and model card](cases/fulfillment-model-card.md).

## What I would validate before production

- Time-based train/validation/test splits over authorised, event-time-correct data; measure calibration, costs, selection bias and drift.
- SLA definitions, event coverage and late-label integrity; review the operational meaning of each feature.
- Analyst testing and explicit sign-off. Measure review workload and economic impact before rollout. Never automatically contact a carrier or alter a shipment without human approval.
- Extend the analysis with authorised public data, more realistic scenarios, and a BI integration. Keep simulation and observed evidence separate.

## References and design decisions

I used published portfolio examples as **structural references**, not copied implementations or performance claims:
- [DataCo Supply Chain Late Delivery](https://github.com/Shrey2503/DataCo-Supply-Chain-Late-Delivery) — data quality, leakage-aware feature design, model validation and a business-facing report.
- [SwiftRoute Analytics Pipeline](https://github.com/simrankirtania/SwiftRoute-Analytics-Pipeline) — separate data, SQL, analytical modeling and recommendations.
- [Data Science Portfolio](https://github.com/0227lia/data-science-portfolio) — reproducibility, evidence links and explicit limitations.

## About

Master's in Transport and Logistics, Sorbonne Université; fulfillment performance and industrial supply chain experience. Working knowledge of Excel, SQL, Power BI, SAP, functional testing and automation workflows. Mandarin native, French C1, English B2.

Independent portfolio project, built with AI coding assistance and reviewed through reproducible tests. No claims of employer endorsement, deployment, or personal responsibility for unverified results.
