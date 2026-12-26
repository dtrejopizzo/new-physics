# Reproducing the local tests

Read [the design](../DESIGN.md) and [definitions](../MODEL.md) first. Run each reviewed script from this phase directory with CPython 3.9.6 or later and the standard library. No seeds, packages or measured inputs. The angular and spectral templates are computed internally.

1. [separation.py](separation.py) reproduces the [two-site and three-site bounds](../SEPARATION.md) with fractions and the small complex binary64 routing examples. Run `python3 -I -S -B -W error checks/separation.py`.
2. [necessary.py](necessary.py) extends the [029 transfer](../../phase-029-finite-collection/checks/passive.py) to two clipped phase ramps. Run `python3 -I -S -B -W error checks/necessary.py`. [LN3](../NECESSITY.md) gives the integration, fixed-point precision and exclusions.
3. [filter.py](filter.py) includes the reviewed 029 input and sine transform, exact signed spectral certificate, outward pivots, fixed-point template propagation and exact rational inverses. Run `python3 -I -S -B -W error checks/filter.py`. Read [LF3–4](../FILTER.md) and [LR1–5](../REPORTS.md) for assumptions and errors.

Compare the [receipts](../experiments/). Use [the project verifier](../../../05-meta-and-planning/verify.py) for isolated replays, cross-checks and digests.
