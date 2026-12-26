# Reproducibility

Read the [design](../DESIGN.md) and the phase analysis before the local calculations. This directory holds self-contained independent checks. The [results](../experiments/) are theoretical, with no external code or laboratory data.

Run from the root with Python 3.9.6, using `python3 -I -S -B -W error 03-research/phase-003-fermionic-readout/checks/readout.py`. [readout.py](readout.py) was inspected before running. It uses only the standard library. No seed or input file. All frequencies are in cycles per gate duration. The angle is fixed analytically, without a fit. Compare with [readout.txt](../experiments/readout.txt).

1. Enumerate all 20 subsets of three occupied orbitals among six by expanding each Slater determinant with permutations. Square, divide by 18 and independently thin each measured particle with probability of retention 4/5. Exact rational arithmetic bypasses the covariance formula.
2. Integrate the three raw mode overlaps and nine sea elements with binary64 Gauss–Legendre rules of orders 64 and 96. Antisymmetrize the double Cauchy integral before quadrature. The diagonal uses half the derivative difference. Use a small-argument sinc series below 0.0001.
3. Independently Taylor-expand the spectral cosines with 35 terms and the time exponent through degree 72 in twice the dimensionless time, with 70-digit decimal arithmetic. Integrate the monomials and divided differences algebraically, then convert to binary64. Compare with each grid to absolute tolerance 1e-8. The two methods share the kernel convention. No interval enclosure is claimed.
4. Form occupancies from the midpoint-independent input amplitudes, test orthogonality, probability mass and agreement with M2 and M9 to 1e-10. Print eight decimal places. The independent finite example checks the physical counting convention.

Run `python3 -I -S -B -W error 03-research/phase-003-fermionic-readout/checks/enclose.py` from the root. The inspected [rational check](enclose.py) uses only fractions, integer square roots and factorials in Python 3.9.6. Its deterministic inputs are in [the bound](../ENCLOSURE.md). It checks truncation bounds and positivity before reporting [outward endpoints](../experiments/enclosure.txt). It computes the increment by a Gram inverse, independently of rotations in readout.py. Both moment computations share the divided-difference identity.
