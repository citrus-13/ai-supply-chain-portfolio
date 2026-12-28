# Fulfillment risk intelligence — model card

**Intended use:** a learning and demonstration tool for prioritising human follow-up on simulated shipments. Not a tool for real dispatch, customer decisions, automated escalation, or claims of production accuracy.

## Data dictionary

| Field | Type | Meaning and known limit |
|---|---|---|
| `shipment_id` | String | Unique fictional ID; never a model feature |
| `region`, `partner` | Category | Fictional operational groups; used in SQL segmentation only |
| `dispatch_age_hours` | Integer | Hours since simulated dispatch |
| `last_event_age_hours` | Integer | Hours since the last simulated event; cannot exceed dispatch age |
| `missing_first_scan` | 0/1 | No physical first scan observed as of the simulated review point |
| `failed_attempt` | 0/1 | A prior simulated delivery attempt failed; excluded when first scan is missing |
| `prior_partner_delay_pct` | Percent | Synthetic historical indicator, independent of the current item's observed outcome |
| `actual_late` | 0/1 | Synthetic binary eventual lateness outcome; **never a predictor** |

## Evaluation and constraints
One fixed seeded simulation, deterministic train/hold-out separation, logistic model, accuracy, precision, recall and confusion counts. Thresholds illustrate business trade-offs and are not optimised for this test set. Comparisons are against the training-set majority class, not an actual carrier process. A small synthetic experiment cannot validate deployment or causal effects. Neither the simulated data nor the model is trained on employer records.

A production version would require real event-time definitions, chronological validation, calibration, cross-region reliability, review thresholds agreed with operations, PII handling, human authorisation, monitoring and a rollback plan. Model coefficients describe associations within the experiment only; the rule-based follow-up text is not LLM output.
