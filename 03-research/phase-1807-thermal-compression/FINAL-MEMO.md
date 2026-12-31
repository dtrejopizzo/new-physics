# CLOSED · Thermal distinguishability depends on which modes return
## Record check
[Screen](bibliography/). Reopen [1806 A](../phase-1806-intermittent-memory/FINAL-MEMO.md) by changing the state comparison, not the hardware. Full polynomial compression was tested first. The split by visit count, inverse temperature 9/4 and entropy comparison were added during analysis. Priority OPEN.

## TC1807A · PROVED · Three restrictions of one preparation
Use the exact two-chain spectrum, staggered 100000 calls, M=99968 residue spaces per chain and B=32 revisited residues of 1806. In the units of [1802](../phase-1802-passive-reset/FINAL-MEMO.md) write β for inverse auxiliary temperature and use chemical potential zero. Compare sharp filling with gauge-invariant quasifree thermal filling. Keep the contact projection of 1806, including its separate norm error.

For any one-particle subspace that splits into positive and negative band parts, the sharp restriction is a pure filled-negative Slater state. The thermal restriction has covariance equal to its compression by Wick determinants. This covariance is block diagonal between bands. Diagonalize it in each part. In that basis the occupation law is independent by the principal minors, and all off-diagonal matrix elements vanish by invariance under separate mode phases. If p_i denote particle probabilities above zero and hole probabilities below, the half trace distance d and relative entropy in nats obey
    d=1−∏(1−p_i),     D(sharp || thermal)=−log(1−d).
These follow directly by comparison to the sharp atom. With E=Σ p_i one has E/(1+E)≤d≤E by the product bound and union bound. No independence of the physical time slots is assumed. The defects are traces of the compressed positive operator Fβ(|H|) with Fβ(u)=1/(1+exp(βu)).

At β=9/4 the full-chain distance exceeds 1−10^−12. Even one positive band has 10000 distinct levels 1+(16+2j)/M below 2 for 0≤j<10000. Each has occupation at least exp(−2β)/2>1/200. The probability of no such defect is below exp(−50), so global relative entropy exceeds 50. We next restrict first to the polynomial spaces, then to the smaller algebra sufficient for these contacts.

## TC1807B · PROVED · Exact polynomial trace and moment bounds
In one band let Y be the sum of sixteen independent uniform digits (2i+1)/M, 0≤i<M, so |ω|=1+Y. Let K(y)=Σ_{j=0}^7 P_j(y)² where the real P_j are orthonormal polynomials for Y. The slot-center phase does not affect squared moduli. Normalizing within each band, the defect trace for all projected spaces is
    E_poly=4M E[K(Y) Fβ(1+Y)].
This uses orthogonality across residues separately in each band. It counts a returning space only once. The polynomial is nonnegative even outside the support. The [check](checks/local.py) computes its coefficients by rational Gram–Schmidt from digit power sums through degree 14, using telescoping powers for integer sums and binomial convolution for independence. It checks E K=8.

Here are details for avoiding a sum over M^16 inputs. Put q=exp(−2β/M), d=β(1+16/M). For r in (0,1), let A(r,z) be the sum over all sixteen nonnegative digit indices, with no upper cutoff, of
    M^(−16) r^(Σ i) K((Σ(2i+1)+16z)/M).
Since K≥0, A is increasing in r for each z. Restricting to the original digit box removes at most 16 q^M A(q,M/8), by translating one index by M and using a union bound. The total shift of the numerator is 2M. Using (1−exp(−β))exp(−βu)≤Fβ(u)≤exp(−βu) for u≥1 gives
    E_poly ≤ 4M exp(−d) A(q,0),
    E_poly ≥ 4M exp(−d)(1−exp(−β))[A(q,0)−16 exp(−2β) A(q,M/8)].
For the infinite weighted sum the digit moment v_k=Σ_{i≥0} r^i(2i+1+z)^k satisfies
    (1−r)v_k=(1+z)^k+r Σ_{j<k} binom(k,j)2^(k−j)v_j
by removing the first term and shifting the remainder. Four squarings of the moment sequence by binomial convolution give A after scaling and contraction with K. Degree 7 and 8 Taylor sums bracket q, and degree 59 lower sums for exponentials or their reciprocals bound the other factors by Taylor remainder. Rounding is applied to the positive sums, not individual signed polynomial coefficients.

## TC1807C · PROVED · Discarding inactive directions before comparing states
For a residue contacted twice retain its entire polynomial space. In a singly contacted space the projected passive dot row at the end of the pulse is αd+√(1−r) a(u), up to sign, with r=|α|² bounded by 1806 A and u normalized. Keep only the two band components of u, each normalized separately. The row is independent of the private sign up to its overall bath phase. This smaller input algebra suffices: in the interaction picture no later operation uses any remaining direction of that space. Pullback of the dot generators and all other retained generators involves only the row and its adjoint and untouched spectator generators. Multiplication and linearity extend this to all effects, including subsequent joint measurements. This reasoning allows arbitrary correlations with the revisited spaces. It does not discard any of their directions. Pulse magnitudes and jitter are fixed independently of the chain state and the bound is uniform over them.

By reflection-conjugation as in 1802 C each band has half the unnormalized incident norm squared (1−r)/2. For a fixed band write e(t) for the endpoint vector normalized in that band and P for the corresponding slot projection. For the single-visit row, integrating the one-particle propagator backwards from the final dot gives its band part as an integral of P e(t)/√2 times the coupling and a dot amplitude of modulus ≤1. This follows from the bath component of the Schrödinger equation in the interaction picture. The pulse absolute area is ≤1.6. With δ=.24⁸/8! from 1806 A, the norm after applying Fβ(|H|)^(1/2) to P e(t) is at most √W+δ, where
    W=exp(−β)/(2β)^16.
Indeed the squared weighted norm before projection is ≤exp(−β) E exp(−βY). Each midpoint digit average is bounded by the uniform integral on [0,2] by convexity, at most 1/(2β). The projection costs at most δ in norm, also after the positive contraction. Normalizing the band part and summing gives
    E_used ≤ 4(M−B)·1.6²(√W+δ)²/(1−r) + (B/M) E_poly.
Here r may be replaced by its upper bound. The thermal distance on this smaller algebra is at most E_used. In particular it does not require controlling the probability of any excitation in every site. For β larger than the tested value use monotonicity of Fβ for fixed pulse geometry, rather than extrapolating a numerical fit.

## TC1807D · CONDITIONAL · What the receiver can distinguish
Under the 1806 measurement and control assumptions, the projected train's outputs differ by at most E_used in half trace distance between thermal and sharp auxiliary preparations, by pulling back effects into the preceding algebra. For the physical train the corresponding bound is E_used+2D_p with D_p=2N·1.6δ, paying projection once per preparation. For risk transfer from the sharp projected experiment only one D_p is needed. The 1806 bounds already contain this and a nonnegative cold-chain allowance. Conservatively add 4E_used to its joint upper bound and subtract 4E_used from its separate lower bound. This preserves both the calibration cost and the collective separated comparator. It does not assume independent draws of the auxiliary occupations at finite temperature.

## TC1807E · NUMERICAL · A strict separation of state distances
At β=9/4 the [output](experiments/local.txt) gives d_poly≥.149029103118 but d_used≤.000066913441. In particular the restricted relative entropy is ≤.000067 by −log(1−d)≤d/(1−d), compared to more than 50 nats globally. The polynomial-space lower bound rules out using that whole state's trace distance as a small additive budget at this temperature. It does not rule out the apparatus. No claim that the retained algebra is minimal is needed.

The joint squared chord risk is ≤.009239565 and the separate risk ≥1.234360593 for auxiliary temperature through 4/9 instead of 1/28. These are dimensionless auxiliary temperatures. The chiral signal range remains [0,.01]. The schedule, 32 intermittent returns, 199936 pitches and high site count remain unchanged. This argument exploits a specific band symmetry and a specified input-output algebra. It gives neither a universal uncertainty law nor an experimental validation. Next determine which input directions of a twice-used space can influence later measurements, and whether the restriction can be computed for general causal passive contact networks. All gates OPEN.
