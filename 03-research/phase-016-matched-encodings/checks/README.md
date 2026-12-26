# Reproducibility

Read the [design](../DESIGN.md) before the local programs. Their inputs and [outputs](../experiments/) belong to this phase.

Both programs use Python 3.9.6 in the recorded runs, only the standard library and deterministic inputs. No package or network access is needed. Run in the phase folder.

1. [matched.py](matched.py) starts from the BR2 rows in units of $10^{-19}$ and repeats the source-off optimization, energy bound and digital thresholds with intervals. [Analysis](../CROSSING.md).
2. [azimuth.py](azimuth.py) reuses those rounded rows and the five previous dual vectors. It performs a binary64 quadrature on other coordinates and computes an independent numerical crossing. [Scope](../CROSSING.md).

```sh
python3 -I -S -B -W error checks/matched.py
python3 -I -S -B -W error checks/azimuth.py
```

Compare stdout with the retained files in [experiments](../experiments/). A range of grid orders checks sensitivity. The [project verifier](../../../05-meta-and-planning/verify.py) also checks input identity, event tables and the display.
