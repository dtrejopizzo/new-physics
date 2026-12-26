# Independent checks

Read the [design](../DESIGN.md) first. This folder holds reviewed local programs testing the global comparison. Use [the outputs](../experiments/) for the retained deterministic runs. No external code is run from the reference collection.

## Reproduction

Use CPython 3.9.6 or later with its standard library. From this directory run

```sh
python3 -I -S -B -W error certificate.py
python3 -I -S -B -W error independent.py
```

1. [certificate.py](certificate.py) computes the two global intervals, a radius for the optimal graph, uniqueness test, physicality and complete word tables from the two dimensionless input profiles. Integer endpoints, 105 decimal places, deterministic. [Mathematical specification](../SPECTRAL-CHECK.md).
2. [independent.py](independent.py) starts with the analytic sinc functions. It uses binary64 midpoint integration on x from −68 to 68, frequency grid −13 to 13, full pointwise inverses and direct eigengate counts. It has no project imports. The final finite examples use Python's Random with seed 431, dimension five and covariance 0.5 I plus a positive rank-one term of norm 0.25 and a signed diagonal correction of norm 0.1. Positivity and contraction follow from these norms. The two-storage check recursively absorbs the last input first. With suffix transfer W and target column r choose u by Wu = r. The first two rows of the step consist of I − uu*/(1 + sqrt(1 − ||u||²)) and u. Their product with their adjoint is I by expansion. The code checks the outputs and final storage attenuation. This is a discrete circuit consistency test in a sampled spectral basis. It does not test the switching rate of the time-domain channel.

[Stored output](../experiments/) is compared byte-for-byte in separate temporary directories by the [verifier](../../../05-meta-and-planning/verify.py). The floating display can be platform dependent. The mathematical enclosures depend only on integer arithmetic.
