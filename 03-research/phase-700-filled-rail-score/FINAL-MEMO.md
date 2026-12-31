# CLOSED · Exchange-resolved balanced counting on a driven sea

## Record check

[699-1](../phase-699-moving-spill/FINAL-MEMO.md) permits scored sea statistics. [Search](bibliography/README.md). The improved alignment constant and carrier grid were chosen after evaluating the bounds. [Exact checker](checks/sea.py), [receipt](experiments/sea.txt). Wick counting and Fredholm determinants are established methods. No priority verdict.

## FRSQ1 · CONDITIONAL · Continuum law with multiple arrivals

Use the full-line zero-temperature, noninteracting chiral model of MSP3 in two independent rails, with the filled negative projection Q on each. Write P=I−Q and M for multiplication by the actual unit phase of CPL1 with the sign appropriate to FRS1. Insert one balanced electron with normalized positive-frequency components f,g including relative phase. The undriven component is f. Apply I ⊕ M and retain all particles above the original Fermi level in both rails. In exit-time coordinates the detected covariance on the full two-rail space, extended by vacuum on discarded modes, is

    K = B + |v><v|,    B = 0 ⊕ S,    S = P M Q M* P,
    v = (f, P M g)/sqrt(2).

This follows by unitary transport and compression of the occupied projection Q ⊕ Q plus the incoming rank-one projector. Thus 0≤K≤I even though v need not be orthogonal to the range of B. Restriction preserves gauge-invariant Wick determinants because all retained field arguments belong to the retained subspace. MSP3 gives trace class S. The sharp positive-energy filter is an ideal asymptotic resource with no finite latency guarantee. Counts below refer to the time POVM after this filter, using the full-line vacuum extension. The analyzer is balanced with fixed quadrature and time-bin projections on that extension.

Let D_j denote the four mutually orthogonal output projections (two signs in each of the two edge bins). For counts n_j the probability generating function is

    E product z_j^(n_j) = det(I + K^(1/2) [sum (z_j−1)D_j] K^(1/2)).

Indeed diagonalize K. Independent Bernoulli occupations of its eigenmodes reproduce the diagonal Wick minors and thus the state by multilinearity. The sum of the occupation means is finite, so only finitely many particles occur almost surely. For an occupied list the Slater overlap with the tensor power of I+sum(z_j−1)D_j is the determinant of its occupied compression by antisymmetrization. Expanding in principal minors and averaging multiplies each minor by its occupation product, giving the displayed determinant. Absolute convergence follows by bounding order-n sums by (max|z_j−1| tr K)^n/n!. Consequently multiple counts and empty shots are included without conditioning.

## FRSQ2 · PROVED · Exact noise law for any real score direction

For unit direction l write h(t)=l·y_s on bin s and zero elsewhere, y_s=(1,3s/4) as in FCL2. The signed rail difference weighted by h has one-body observable A with zero diagonal and off-diagonal h times a constant unit phase and its conjugate. Let Z be the sum of its single-particle scores. Differentiating the preceding generating function at z_j=exp(t score_j) twice gives

    E Z = tr KA,     Var Z = tr KA² − tr KAKA.

Indeed the linear and quadratic log-determinant terms are tr X and −tr X²/2 for perturbation X, by the convergent series near zero. Both tr BA and tr BABA vanish by rail support. Thus the mean equals the lone compressed packet mean, and

    E Z² = <v,A²v> + tr S h² − <hf,S hf>.

The two cross terms each subtract half the last term. The squared packet mean cancels the rank-one quadratic contribution. Compared to the same compressed packet in vacuum, the variance increment is exactly

    tr [(I−|f><f|) h S h] ≥ (1−||1_bins f||²) tr S h² ≥ 0.

For the inequality apply Cauchy–Schwarz to each column of h sqrt(S), supported on the bins. The exchange subtraction can only reduce the independent additive noise estimate. It does not provide a variance advantage over vacuum for this statistic.

For the extreme slopes MSP3 gives S nonzero. Every nonzero eigenvector of S lies in P and cannot vanish on an open interval: for a positive-frequency L² vector its Fourier integral continued to the lower half-plane is proportional to the Cauchy integral of its boundary values. This follows by integrating the decaying exponential kernel first on compact frequency packets and extending by L² continuity at fixed nonreal argument. In the upper half-plane the same Cauchy integral is zero by the opposite frequency support. If boundary values vanish on an interval, the remaining integral is analytic across its interior by Cauchy–Schwarz away from the support, so continuation forces zero below too. Taking the L² boundary limit yields the zero vector. Thus tr S h²>0 for every nonzero direction since the two y_s span the plane. The compact-band f has nonzero outside mass by analyticity. The added variance is therefore strict at these slopes.

## FRSQ3 · PROVED · Uniform noise budget

Summing the second moment formula over the two coordinate directions gives E||score||²≤(25/16)(1+tr S) before signed interpolation since ||y_s||²=25/16, ||v||≤1. By MSP3 with H=M−1 understood as a scalar function,

    tr S ≤ ||H||₂ ||H′||₂ /(4π) ≤ g₀² ||r||₂ ||r′||₂ /(4π).

The first step uses equal crossing means and Fourier Cauchy–Schwarz. The second uses |H|≤|φ|, |H′|=|φ′|, unit-mass transit averaging and CPL1's causal convolution formula with g₀=2×.25/.24996−1. Here r is the target waveform including both resets. The checker integrates each polynomial and its derivative squared by monomial moments. A segment of duration h multiplies squared norms by h and derivative norms squared by 1/h. Simultaneous sign reversal leaves both unchanged. All ten commands give tr S<.14. This is an expected count, not a cap on the observed count.

## FRSQ4 · CONDITIONAL · Transfer to two-stream risk

Use fresh independent filled inputs for each choice, no thermal particles, the same high-capture pre-gate class, known lock box and stable drift assumptions of [696](../phase-696-finite-clock-lock/FINAL-MEMO.md). Require the driven component on both streams above b in units ℏ/L after frequency translations. Here b refers to the band floor, not a command. Projection at the output costs at most C/b³ in driven-packet norm with C=.801×(15/(4×.19996))+3×.801²+.801³ by the final part of MSP1. No transient positive-sector approximation is needed in this full-line model. The mean argument of MSP2 and FRSQ2 therefore gives effective phase error ε=.000048+C/b³. Retain the ten-setting weights of [697](../phase-697-finite-ramp-synthesis/FINAL-MEMO.md), W≤40/31.

For clarity we sharpen the noiseless alignment constant independent of any sea advantage. With τ=|t|/L in [.5,1], the ideal alignment integrand in bin s is the quadratic form with entries

    k × [ 1, s(.75+τ)/2 ; s(.75+τ)/2, .75 τ ],

where k is the sine ratio in [5/6,1] from FCL2. Each bin's normalized average matrix lies in the convex hull of the four endpoint choices by separate affinity. The bin masses are in the triangle with vertices (.3,.3), (.3,.7), (.7,.3). For each pair of endpoint matrices and each mass vertex, subtract μI with μ=.187 from their weighted sum. The checker verifies both diagonals and determinant nonnegative in all 48 cases. Convexity proves uniform alignment. This improves the step choice for vacuum too.

Use the projected recursion of FRS2 with step 1/[μ(n+1)] and all counts in the score. Its proof uses only conditional first and second moments, with

    bias bound = (5/4)(3/32768 + W_max ε),
    second moment bound = (25/16) W_max² × 1.14,   W_max=40/31.

For b≥25 the resulting joint normalized mean square error is below .009933 with 50000 signal and 50000 reference shots. In particular the root mean square energy-shift error is below .10 ℏ/L. No sea excitation is charged as a fresh injected signal, and there is no cap on the number of individual counter events. These are emission budgets only. Comparing 25 to the earlier 550 would conflate full-line drive followed by filtering with Hamiltonian compression at every time. The estimate is not a statement that the sea improves precision.

## OPEN

Replace the asymptotic sharp filter by a causal finite-time instrument, check leakage from the occupied continuum and include detector saturation. Higher count statistics could contain phase information absent in the linear score. Neither a Fisher optimum nor a non-Gaussian witness is established here.
