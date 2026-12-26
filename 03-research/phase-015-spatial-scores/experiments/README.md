# Spatial calculations

Deterministic output from the [local checks](../checks/), in their reading order. No measured data.

1. [spatial.txt](spatial.txt) contains outward intervals, signs, costs, one-shot predictions and firmware thresholds. Source [spatial.py](../checks/spatial.py).
2. [direct.txt](direct.txt) gives the independent numerical branches, ray thresholds and load samples. Source [direct.py](../checks/direct.py).
3. [Interactive cost curve](frontier.html) is a self-contained offline illustration using the rounded analytic solution and the single-score break. It draws the extra price relative to matching only the total, and shows the load per word. The underlying [analytic formulas](../ALLOCATION.md) and the two runs above govern all near-boundary decisions. Its JavaScript logic was exercised at eleven inputs with a simulated document in V8. The initial display was later rendered and reviewed in WebKit at a width of 940 pixels during phase 016.
