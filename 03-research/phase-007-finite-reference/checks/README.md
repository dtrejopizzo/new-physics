# Finite-reference checks

Self-contained standard-library programs written for this phase. Read [design](../DESIGN.md) before the code and [saved outputs](../experiments/) afterwards. No third-party programs or empirical inputs.

1. [reference.py](reference.py) checks twirling, mixtures, counting, angular quadrature and inversion in binary64. See [the independent protocol](../INDEPENDENT.md).
2. [bounds.py](bounds.py) brackets the ladder thresholds from G7 and pulse C and tests the optimized counterexample at d = 25.
3. [retention.py](retention.py) encloses the critical recording rate and tests a finite geometric ladder. Both latter programs use exact fractions with analytic remainders.

From the phase directory, after source review, run

```sh
python3 -I -S -B -W error checks/reference.py
python3 -I -S -B -W error checks/bounds.py
python3 -I -S -B -W error checks/retention.py
```

CPython 3.9.6, no random inputs. All probabilities, angles in radians, Fisher entries and indices use the conventions of [the test](../ELECTRONIC-TEST.md). [Project verification](../../../05-meta-and-planning/verify.py) checks the embedded source intervals, authenticates scripts and compares clean standard output byte for byte.
