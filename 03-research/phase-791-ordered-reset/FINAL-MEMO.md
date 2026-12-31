# CLOSED · Adapt to a hidden ordered channel without estimating its strength

## Record check

[790](../phase-790-clock-transfer/FINAL-MEMO.md) CKT4 knows the rail reset, while [788](../phase-788-adaptive-harmonic-readout/FINAL-MEMO.md) AHR2–3 learns one downstream basis. Combine them with [787](../phase-787-harmonic-information/FINAL-MEMO.md) HIN1–3 and [789](../phase-789-finite-control-synthesis/FINAL-MEMO.md) FCS1–2. [Search limits](bibliography/README.md), [check](checks/order.py), [receipt](experiments/order.txt). The geometric validation allocation was chosen in analysis. No priority or experimental claim.

## ORS1 · PROVED · Order replaces a polarization reference

Use CKT4's assumptions including a slot unmasked with probability at least κ>0, known control laws, stationary independent attempts, the specified phase shifts and twirling, equal-endpoint pilots, vacuum pilots and unrestricted downstream bases. Allow unknown common rail reset probability e anywhere in [0,1], applied independently on actual survivors before mixed fills. The value is fixed across controls. Let R_a(e) be the HIN2 root score for program a and B=sup_a R_a(e)² at the true parameters. Then without knowing the loss rate, mask probabilities or reset strength the minimax order at those parameters remains

    min(1, (NB)^(−2β/(2β+1)) + 1/(NB h²)).

At B=0 use the constant-risk convention. The oracle lower bound is HIN2. The upper constants can depend on κ and output dimension but neither the continuous control library size nor a lower bound on a nonzero eigenvalue. This is a risk-order result. No claim about a small finite-shot constant is implied.

On each reported block further reset of every reported rail by g=(f−e)/(1−e) maps the e output to the f output when e≤f and e<1. False bits are already maximally mixed. At e=f=1 use identity. This simulation needs no hidden true labels. Pulling any downstream POVM back gives R_a(f)≤R_a(e) by HIN1. This order survives arbitrary correlations in the mask law. It does not require that the same program maximize both scores.

The scores are continuous even at rank changes. Couple the four reset coins by common uniforms. With probability at most 4|f−e| the two patterns differ. Purifications flagged by the common random seed have squared distance at most 16|f−e| by the unit-vector diameter bound. Thus FCS1 gives root change ≤8√|f−e|. This also holds for the fitted model.

## ORS2 · PROVED · One modeled program per dyadic target

Spend floor(N/5) attempts each on vacuum and occupied flags as in CKT4. Neither flag law depends on e. The same modeled clock and mask fit gives

    sup_{a,f} |R_a(f)−R̂_a(f)| ≤ Z,      E Z² ≤ C_κ/N.

Indeed CKT1 couples before reset and applying any common downstream channel preserves the bound. In changing the mask law, the common conditional purification uses the same histogram distance for every f. No union bound is needed.

Use the FCS2 library with root approximation error ≤1/√N as in CKT4. On the grid f=j/(64N) from zero through one evaluate the modeled root scores of all library programs with absolute error ≤1/√N. For each b=2^(−j) with Nb≥1 take the largest grid value admitting a program whose evaluated score is at least √b. Nominate any such program, or skip that level if there is none. This assumes forward-model evaluation at the stated tolerance. It is a finite existence construction, not an efficient enumeration.

Suppose NB≥1024 and Z≤√B/32. There is a dyadic b₀ in [B/16,B/8]. At the grid point directly above the true e (or e itself), the best true library root is at least √B−2/√N by mesh and continuity. After modeling and evaluation the point qualifies at b₀. Hence its nominee was selected at some f≥e. Monotonicity of the true channel gives

    R_nominee(e) ≥ √b₀ − Z − 1/√N ≥ (3/4)√b₀.

The good fit event fails with probability O_κ(1/(NB)). At earlier, higher levels the nominee may be useless because its qualifying f could lie below e. The next step protects against accepting such a program. This argument is why a uniform grid of laboratory trials over the nuisance is unnecessary.

## ORS3 · PROVED · A test of downstream quality

Given a fixed nominee, m fresh pilot attempts and target b, there is a binary test with both of the following guarantees for constants depending only on dimension.

* If R²≥b/4 it accepts except with probability ≤C/(mb).
* If R²≤c b it rejects except with probability ≤C/(mb), for some fixed c>0.

To see this, use half the sample for AHR2 bases with δ a sufficiently small dimension-dependent multiple of b. Except with probability C/(mb), the learned diagonal penalty is bounded by twice the midpoint plus C_d δ I. When R²≥b/4 the AHR3 bounded maximizing score then gives an available directional value at least R²/3 across the basis and pair measurements combined. Hence the largest classical harmonic trace K among those settings is at least a b for some a>0, for example a=1/[12(1+d(d−1))] for one full d-dimensional block. Use block versions or merge simultaneous settings across classical blocks. On the other hand every single measurement has K≤2R² by HIN1, independently of training.

Use the other half for fresh equal-endpoint quarter-shift pilots as in HIN3. With failure probability ≤C/(mb), the maximum empirical square root of K is within √(ab)/4 of its population counterpart by the histogram bound and the HIN3 Lipschitz estimate. Accept at threshold √(ab)/2. Taking c=a/64 separates both cases. For too few shots to populate the finite settings an arbitrary test is covered by enlarging C. This is a test for actual response, not a determination of e.

## ORS4 · PROVED · Total cost and continuum transfer

Inspect levels from largest b downwards. For each nominee take the majority of five independent ORS3 tests with

    m_b=floor(N/(100√(Nb)))

attempts each. Skip levels with no nominee. If m_b=0 use a fixed rejection. Stop at the first accepted level. The total validation budget is bounded by

    (5N/100) sum_{j≥0} 2^(−j/2) < N/5

by summing backwards from the smallest tested level. Two flag pilot groups and a fresh final group of floor(N/3) therefore fit. The number of levels grows logarithmically, while the validation cost bound has no logarithmic factor.

Condition on the fit pilots. Each decisive majority error has probability ≤C'(Nb)^(−3/2): when m_b≥1 use m_b≥N/(200√(Nb)), independence and a union over ten triples. If m_b=0 then Nb is bounded by an absolute constant and the same statement holds by enlarging C'. The constants are conservative. Conceptually pregenerate tests even for levels never reached. Sum this bound over b≥b₀ for accepting programs with R²≤cb and rejecting the sufficient nominee at b₀. The geometric sum is O((NB)^(−3/2)). Apart from these errors or a bad fit, some accepted program has R²≥cB/16.

Apply AHR3 with fresh attempts to just that program, conditional on all preceding data. The oracle continuum order follows. All exceptional events cost at most the diameter squared times their probability, absorbed by the clipped rate. Use a fixed fallback if no program passes. The bounded NB case follows directly by enlarging constants. The check verifies reset composition and shot accounting, not a useful numerical power guarantee at N=100000. No control library was enumerated.

## ORS5 · NO-GO · Flags alone do not rank general harmonic outputs

As a stress test on the broader ordered experiment, take two four-qubit outputs with all flags fixed. Use densities (I+cos θ Z⊗4)/16 and (I+a cos θ Z⊗I⊗I⊗I)/16, where Z⊗4 means the tensor product of four Pauli Z matrices and 0<a<1. Positivity follows from eigenvalues ±1 of the products. Under independent resets with retention t=1−e their harmonic energies are t⁸ and a²t² by direct diagonal substitution. At t=1 choosing the second loses a factor a². At t=a choosing the first loses a factor a⁴. Thus no deterministic single-program choice from identical occupancy laws can guarantee a uniform fraction here. This does not forbid randomized mixtures or assert synthesis of both channels by the rail Hamiltonian. The occupied rail data in ORS3 are essential to the presented validation argument.

Next replace the common ordered reset by distinct slot strengths. Componentwise order remains but the qualifying parameter set need not have a greatest point. Determine whether the physical masking model permits a bounded validation list or forces extra calibration cost. The four Grand Goal gates remain open.
