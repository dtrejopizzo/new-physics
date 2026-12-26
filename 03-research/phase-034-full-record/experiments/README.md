# Full-record receipts

Exact outputs of the [local checks](../checks/) for the single-shot question. Read in check order. These are computations, with no device data.

1. [Response states and correction](channel.txt). Gram entries in units of 1e-14. Rejection entries in units of 1e-12. The order of the response rows follows [QN1](../../phase-032-three-packets/NINE.md). Residual, cutoffs, witness and score scales are printed next to the values. [The trial](../TRIAL.md) specifies packing, units and error allowances.
2. [Upper bounds](upper.txt). Each trial lists its number of actions, nominal raw value, target intercept, slope and calibration weight. Ceilings are in millionths, nominal then recalibrated, as in [RU2–3](../UPPER.md). Exploratory results are not used as bounds.
