# Checks for the modular measurement

Self-contained deterministic local checks of the [design](../DESIGN.md). Read source before [results](../experiments/).

Run `python3 -I -S -B -W error modular.py` in this directory. [modular.py](modular.py) integrates the two translated lobe masses and first angular harmonic directly, then recovers scores by antipodal differences. Standard library, binary64, no external inputs or random seed. See [the evaluation](../TRANSFER-TEST.md).
