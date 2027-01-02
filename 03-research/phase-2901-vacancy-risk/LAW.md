# Attempt risk is linear in inverse vacancy
## Record check
[Design](DESIGN.md), [screen](bibliography/), [paid affine design](../phase-2900-attempt-frame/LAW.md), [sector estimates](../phase-2764-sector-frame/LAW.md), [accepted comparator](../phase-2765-interacting-drift/LAW.md). Reopen 2900-7 with a uniform risk bound. Priority open.

## VR2901A · CONDITIONAL · Experiment and result
Keep AF2900A on a single chiral line with private labels, ideal counters, fresh baths chosen predictably, no offsets, and the two-addition success operator of SS2734. Failures supply only a flag. No access to a purification or the source before injection. Write v_t for pre-label four-mode vacancy, v_t≥a>0. Extend the earlier floor 1/64 by the same sector estimates, requiring operator mismatch e≤a/96 at every trial. Smooth compact positive-band columns can be approximated to each such tolerance by restricting to a sufficiently long finite interval and polar normalizing, since the restricted Gram tends to identity. This is a joint regime, not a fixed aperture claim as a tends to zero.

For squared Euclidean loss in the fixed unit disk, minimax risk over the specified backgrounds and targets, allowing any target or known-standard schedule and measurement of the delivered systems, satisfies

    min(1,1/(Na))/32 ≤ risk ≤ min(1,13000/(Na)).

The upper bound uses only compatible counts on each copy. The constants are deliberately loose. The rate concerns N attempted pairs and no throughput guarantee.

## VR2901B · PROVED · Predictable normalization
Let A_t=Σ_{s≤t}v_s and c=Na. For martingale increments ξ_t in a real Euclidean space with conditional squared norm expectation ≤K v_t let M_t denote their sum. Then

    E ||M_N||²/A_N² ≤ 2K/c

where the expectation covers the entire ratio. Indeed B_t=max(c,A_t) is predictable and increasing. Divide the conditional second moment recursion by B_t² and replace the preceding squared norm denominator by B_{t−1}² to upper bound it. Iterate and use Σ v_t/B_t² ≤ ∫₀^∞ max(c,u)⁻² du=2/c pathwise. This avoids treating an adaptive total as independent of its errors.

## VR2901C · PROVED · Paid frame upper bound
Use p=2/5, q=1/5. For z in the disk append a leading one to form h(z). Before normalization by N the per-attempt residual of AF2900C is a matrix times h(z). The matrix is R times row (1,0,0)/p on target, or −R times (1,2u_iᵀ)/(3q) on standard i. Its conditional mean applied to h(z) is L_t(x−z). Write M_N for the sum of centered matrices. By SF2764C the nonzero probability at each label is at most v_t+16e≤7v_t/6. Hence the conditional squared Frobenius expectation of a centered increment is at most

    K v_t,   K=16(7/6)[1/p+3·5/(9q)].

Minimize the observed residual norm on the closed disk, taking the minimum norm minimizer in a tie. The sum of L_t has least singular value ≥A_N−48Ne≥A_N/2. At the minimizer the observed norm is at most that at x. Removing both errors costs at most 2√2 ||M_N||_F since ||h||≤√2. Thus squared loss is at most 32 ||M_N||_F²/A_N². Part B gives 64K/(Na). A zero estimate gives one if preferred using the specified floor. The residual estimator itself needs no v_t.

## VR2901D · PROVED · Lower family even with collective measurement
Use the same four continuum U modes and a fresh bath equal to vacuum with probability a and the Slater filling all four modes otherwise. Other modes are vacuum. The full component blocks every attempted addition by CAR. On vacuum both additions succeed and yield the input density tensored with the fixed reference under the one-particle-per-arm isometry. Give the observer even the full successful output before aperture compression. Known controls can be simulated by replacing the signal on success, as the flag law is independent of label. Thus N raw target outputs dominate adaptive use of standards and subsequent instruments.

Take target coordinates (±h,0) with h²=1/[4 max(1,Na)]. These two delivered states commute, so every collective measurement is a stochastic map of the common eigenbasis string. Single-attempt classical affinity is 1−a+a√(1−h²)≥1−ah². Product affinity is at least 1−Nah²≥3/4. Cauchy applied to the difference of square roots times their sum bounds TV by √7/4<3/4. Equal-prior testing error exceeds 1/8. A wrong nearest-sign decision costs at least h² in squared loss, proving A. The binary restriction supplies a lower bound only. C estimates the entire continuous disk.

## VR2901E · PROVED · Trusted sector comparator
Use only target attempts. Let D_t denote one particle per arm on success and zero on failure. Minimize ||Σ(R_t−D_t z)|| on the disk, choosing zero when all D vanish. The deterministic comparison gives

    (Σ D_t) ||estimate−x|| ≤ 2 ||Σ(R_t−D_t x)||.

For a bound without a random denominator write R_t=v_t x+b_t+noise and D_t=v_t+d_t+noise. By SF2764C ||b_t||,|d_t|≤16e. Treat [R_t,−D_t I₂] as a matrix with conditional squared Frobenius moment at most 18·7v_t/6 since ||R_t||²=16D_t. Thus, using the weaker 25·7/6, the same minimizer comparison with unperturbed A_N I gives

    A_N ||estimate−x|| ≤ 2√2 ||M_N||_F + 64Ne.

Squaring with (s+t)²≤2s²+2t² and applying B gives risk ≤1900/(Na)+32768(e/a)². This upper bound does not establish an unavoidable bias. The calibrated method avoids this remainder under common drift.

## VR2901F · NUMERICAL · Arithmetic audit
[Rational replay](checks/control.py) checks constants and finite paths in [output](experiments/control.txt). The path integral and all-N testing claims rely on the proofs, not enumeration.

## VR2901G · OPEN · Physical boundary
Number losses can turn higher occupancies into false one-per-arm events. Does fixed nonunit efficiency change the inverse-vacancy exponent if all count sectors are kept? Compare a corrected count estimator with a background that hides rare useful events in common records. No bandwidth-independent claim or experimental certification.
