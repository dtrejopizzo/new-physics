# CLOSED · Local distinguishability at a gapless fermionic port

## Record check

[641-1](../phase-641-additive-port-leakage/FINAL-MEMO.md) reopens without a gap. [Search limits](bibliography/README.md). The constant-mode refinement and second logarithm followed an initial three-band estimate. [Rational check](checks/window.py), [receipt](experiments/window.txt). No priority claim.

## GWL1 · PROVED · Two leading terms of the one-use diameter

Take one positive-frequency chiral channel in empty Fock vacuum. Angular frequency ω>0 has energy ℏω. The positive Hamiltonian is second quantization of this multiplication operator, with maximal square-integrable multiplier domain on each sector (multiply by the sum) and square-summable graph norms across sectors. Use its quadratic form for expectations. Allow all normal number-invariant states with mean energy ≤E per preparation, including correlated many-particle states. No mean number cap. The receiver gets the field restricted to an interval of duration T: Fourier embed by zero extension to the full frequency line, add vacuum on the complement, factor Fock space into the time interval and its exterior and discard the exterior. Use the even local algebra or the reduced density matrix; the number-invariant difference has a number-preserving optimal test. This is a passive time-gate channel, not a postselection or a filled-sea local algebra.

Set e=ET/ℏ and L=log(1/e). Let D(e) be the supremum of trace distance between any two resulting outputs. For L≥10,

    D(e) = e/(2π) [L + log L + O(1)].

Explicit bounds follow below. Thus even the coefficient of the second logarithm is fixed. This is distinguishability of labels, not the variance of a time operator.

### Upper bound

Scale x=ωT and u=t/T with the interval centered; time translations preserve energy. Write W for Fourier restriction with kernel exp(−ixu)/√(2π), |u|≤1/2. It is a contraction by Plancherel. The one-body density γ satisfies 0≤γ≤1 by the CAR and tr(√x γ √x)≤e by second quantization (positive form trace, obtained by summing occupied quadratic forms, or monotone finite-rank tests). The output mean number is tr(WγW*), by summing mode expectations. All trace bounds below also apply by positive partial sums.

Let P project onto the unit constant on the window. Its incoming vector g=W*1 is sinc(x/2)/√(2π), sinc y=sin(y)/y. Write v=γg/√⟨g,γg⟩ if the denominator is positive; the zero case needs no estimate. Cauchy–Schwarz for γ gives |v⟩⟨v|≤γ. Thus ||v||≤1 and ∫x|v|²≤e. For any a>0 weighted Cauchy–Schwarz gives

    ⟨g,γg⟩ = |⟨g,v⟩|² ≤ (e+a)/(2π) [log((1+a)/a)+2].

Indeed use sinc²≤1 up to one and ≤4/x² above, integrating 4/x³. This step uses the exclusion bound on one extracted direction even if tr γ is infinite.

For Q=1−P the low-frequency part of QW x^(−1/2) has squared Hilbert–Schmidt norm

    ∫₀¹ (1−sinc²(x/2))/(2πx) dx ≤ 1/(48π).

Projection minimizes error; replacing the plane wave by one bounds its squared error by x²∫u²du=x²/12. On x>1 the operator has norm ≤1 by contraction. The input bands are orthogonal, so the squared norm of the row operator is at most the sum of the squared bounds. Factoring through √x γ^(1/2) gives tr(QWγW*Q)≤e(1+1/(48π)).

Each output is block diagonal between vacuum and nonvacuum. If the latter weights are p,q, trace distance is at most (|p−q|+p+q)/2=max(p,q), each controlled by mean number. Comparing with vacuum attains the nonvacuum weight for every individual input. Hence the sum of the two upper bounds controls D. Choose a=e/L. The logarithm is L+log L+log(1+a), and the prefactor correction after dividing by e is bounded since log L≤L. No interchange of optimization and limit is needed.

### Matching preparation

Let B=L+log L, b=e/(B+2), R=log(1/b). Then B≤R≤B+1 for L≥10 since (B+2)/L≤2. Prepare a one-particle component with unnormalized amplitude

    f(x)=√(e/R) · 1_{[b,1]}(x)/x

and fill the remaining probability with vacuum. Energy is exactly e; squared norm is (B+2−e)/R. **This exceeds one** for the stated range, so this first cutoff fails normalization. Retain the failure and use instead b=e/B and R=log(1/b)=L+log B≥B. Now squared norm (B−e)/R≤1. The time-window constant mode clicks with probability

    |⟨g,f⟩|² ≥ e/(2πR) (R−1/48)² ≥ e/(2π)(B−1/24),

since 1−sinc(x/2)≤x²/24 by averaging 1−cos(xu). This proves the claimed expansion by comparison with vacuum. The corrected cutoff is used throughout the conclusions.

## GWL2 · PROVED · Transfer to the causal audit

At e≤1/40000 monotonicity and the upper bound at e₀=1/40000 with a=e₀/11 give D<0.000094616 using the receipt. It also checks a conservative lower bound at e₀ using L>10. The receipt uses alternating Machin bounds on π and exponential series with a geometric remainder. This supplies the conditional distance hypothesis of APL1 if every type at every history is a fresh independent register of this form with no access outside the gate. All remaining APL conditions, including service, still apply. Neither the energy budget nor isolation is measured here. Correlated successive windows of one source do not automatically satisfy freshness.

## GWL3 · NO-GO · Statistics and access matter

In bosonic Fock space with exactly the same input energy and gate, fix any e>0. Normalize x^(−1) on [b,1], R=log(1/b), normalization squared factor c²=1/(1/b−1). Put n=floor(e/(c²R)) bosons in this mode. Energy ≤e. Its one-particle constant-mode capture probability p is at least c²(R−1/48)²/(2π). By expanding the normalized nth power of the creation operator into the constant mode and its orthogonal complement, the zero-count probability is (1−p)^n≤exp(−np). As b decreases to zero, c²R tends to zero and np diverges. Thus the diameter is one as a supremum, even for number-invariant states of finite number at each cutoff. For fermions with full-line access a single normalized packet below e is already orthogonal to vacuum. Neither a positive spectrum alone nor a finite time aperture alone yields the fermionic bound above.

## OPEN

Does the same law hold for the actual local CAR algebra above a filled Fermi sea, where empty-window projection is no longer a vacuum test? Determine the effect of holes, pairing and memory shared across windows.
