# Shared standard receipts

Read the [design](../DESIGN.md) and [local checks](../checks/) before the retained calculation outputs. These are model predictions.

1. [Shared](shared.txt) from [shared.py](../checks/shared.py) gives per-incident probabilities for two steps, the certified small-step optimum and the bound at the larger step.
2. [Remnant](remnant.txt) from [remnant.py](../checks/remnant.py) changes the marginal and compares retention, loss and full use of the source energy.
3. [Temporal](temporal.txt) from [temporal.py](../checks/temporal.py) gives stationary sign scores and frequency edges in GHz for the specified 100 ps scale.

Arithmetic brackets are outward enclosures, including the stated deterministic tail allowances. They are separate from the count and calibration assumptions. No observations or fitted device parameters are included.
