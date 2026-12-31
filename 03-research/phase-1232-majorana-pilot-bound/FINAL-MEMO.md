# CLOSED · A signed determinant law and its nonlinear boundary

## Record check

[Design](DESIGN.md), [screen](bibliography/), [open calibration](../phase-1231-open-router-calibration/FINAL-MEMO.md), [drift](../phase-1230-coherent-router-drift/FINAL-MEMO.md). Retain endpoint dephasing, the spectator memory and inaccessible external outputs. Permit arbitrary linear canonical transformations mixing annihilators and creators on the accessible and external modes. No Gaussian bath assumption. Pilot occupations are independently uniform, isolated from the bath and current scattering map. Test inputs may be correlated with the bath. Undo the commanded permutation in the notation below.

## MP1232A · PROVED · Real principal minors

Use Majoranas γ_{2j−1}=a_j+a_j* and γ_{2j}=i(a_j*−a_j), so 1−2n_j=−iγ_{2j−1}γ_{2j}. Let R be the real 2d by 2d block from input to output Majoranas. The external coordinates complete the output rows to an orthonormal family by CAR, so R is a contraction. Only finitely many external linear combinations enter this calculation. For C a subset of mode labels write [C] for both coordinates of every selected mode. For input and output occupation strings X,Y,

    E (−1)^(Σ_{j in C}(X_j+Y_j)) = det R[[C],[C]],
    f = Pr(X≠Y) = 1−2^(−d) Σ_C det R[[C],[C]].

Indeed the product of the 2|C| distinct output Majoranas equals its antisymmetrization by orthogonality. Expansion into ordered input and bath monomials has determinant coefficients. Under the signed pilot average the only surviving term must include both Majoranas at every selected input site. A single factor flips occupation and a missing site cancels by the signed average. Equivalently take the normalized input trace against the input parity monomial; distinct Majorana monomials are orthogonal by CAR. The full selected monomial exhausts the degree, leaving no bath factors. Its phase cancels against input parity. Expand the equality indicator as in OC1231A. In passive scattering the real determinant is the squared complex modulus. Inverting a single occupation instead gives a negative singleton determinant, so taking absolute values in the identity would be incorrect.

## MP1232B · PROVED · Uniform open-system bound

Write R in two-by-two blocks. Let I be the sum of off-diagonal squared Frobenius norms and E=2d−||R||_F². For L(C)=2|C|−||R[[C],[C]]||_F² and J=I/2+E we have

    0≤L≤J,    E_C L=J/2,    f≥(1−exp(−J/2))/2.

The first two claims follow by row and column cuts as in OC1231B. For the third the determinant is at most its modulus, which is bounded by exp(−L/2) by the singular values. Apply the chord bound on [0,J], with zero interpreted by continuity.

If any diagonal block has nonpositive determinant then f≥1/2 by the singleton identity, and the desired variation bound is trivial. Otherwise write the corresponding output annihilator as

    b_i=α_i a_i+β_i a_i*+r_i,

where r_i has no mode i. Suppress i below. The local real block has determinant |α|²−|β|² and squared Frobenius norm 2(|α|²+|β|²) by substitution. Thus |α|>|β|. Put t=1−|α|²−|β|². CAR gives {r,r*}=t and r²=−αβ. For every unit vector, |⟨r²⟩|≤||r*ψ|| ||rψ||≤t/2, hence |β|²≤t/2.

On an empty input bit the error probability is ⟨b* b⟩≤|β|²+t, since the two surviving terms end in orthogonal occupations of i. On a full bit use b* instead. These inequalities hold on each block after initial dephasing, even with a correlated external state. Summing over bits gives mismatch at most

    min(1, 3(I+E)/4) ≤ min(1,3J/2).

The endpoint memory argument of OC1231B converts this to half trace distance after inaccessible outputs are traced out. The ratio to the pilot lower bound is maximized at J=2/3 by monotonicity on each side. Thus, including mixtures over commands,

    worst observable variation ≤ 2 f / (1−exp(−1/3)) ≤ 7.1 f.

This constant is sufficient, not optimized. For fixed scattering with f=0 all diagonal determinants are one, forcing each diagonal block to be a rotation and all other accessible and external entries in those rows to vanish. Arbitrary local phases remain undetected, as expected for counts.

## MP1232C · PROVED · Paid drift test

Use OC1231C with 100000 launches, independent pilot probability 1/5, comparator bias cap 0.0005, endpoint and gate allowance 0.0015 and the same privacy conditions. Require at most 14 pilot failure flags and test reward divided by all launches above 0.199. For predictable average flag probability on pilot rounds at most 0.002 (the average of conditional pilot failure probabilities across all launch opportunities), the null drift is bounded by

    0.8 [0.2+0.0015+14.2(0.002+0.0005)] = 0.1896.

For power assume that average at most 0.00025 and the ideal target average triple survival at least 0.92. Then the alternative drift is at least

    0.8 [0.3·0.92−0.0015−14.2(0.00025+0.0005)] = 0.21108.

Each reward tail costs at most exp(−100000·0.009²/2). The bad-path pilot pass probability is at most exp(14 log 2−20), and the good-path rejection probability is at most exp(5(exp(1)−1)−15), by the conditional exponential argument of CR1230B. Each is below exp(−4)<1/50, giving less than 1/25 total error in either direction. See [arithmetic controls](checks/majorana.py) and [receipt](experiments/majorana.txt). These are conditional model predictions, with no calibration of the comparator cap itself.

## MP1232D · NO-GO · Unrestricted two-body control

Uniform occupation pilots cannot yield any dimension-independent linear transfer factor for all number-conserving two-body circuits. Use m≥1 control modes and two targets a,b. Write X=a* b+b* a and N_m=Π_{j=1}^m n_j. Implement U_m(θ)=exp(−i θ N_m X). For m=1 this is a two-body generator. For the next step let Z=exp(iπ n_{m+1} n_a), a density interaction with Z²=I. It changes X to (1−2n_{m+1})X by conjugation. The commuting exponents give

    U_{m+1}(θ)=U_m(θ/2) Z U_m(−θ/2) Z.

Thus only two-body gates occur, with pulse count 3·2^(m−1)−2 by recursion. At θ=π/2 precisely two input strings fail, all controls full and exactly one target full. Every such test fails with certainty. The fair pilot failure probability is 2^(−m−1), so the required ratio grows at least as 2^(m+1). For ten modes the ratio is 512 and this construction uses 382 gates. It does not refute a depth-limited bound. The proof concerns router mismatch, not an explicit spoof of the pentagon witness.

## MP1232E · CONDITIONAL · Integrated perturbation allowance

Assume the actual route differs from a reference linear canonical evolution by a bounded self-adjoint interaction with norm integral divided by ℏ at most κ, uniformly on pilots and tests. In the interaction picture the integral equation for the propagator bounds its operator distance from identity by κ. This assumes a common unitary implementation with a well-defined integrable interaction picture. Applied to a purification, half trace distance is at most κ and cannot increase on discarding modes. Thus the reference pilot mismatch is at most the actual mismatch plus κ, and test variation from the commanded route is bounded by 7.1 f_actual+8.1κ. This residual cost is separate from gate and sign errors. For example κ≤1/40000 adds at most 0.8·2·8.1/40000=0.000324 to each drift allowance above, leaving both margins above 0.009. No bound on a real material interaction is inferred.

## OPEN

Determine how spatial locality and finite circuit depth restrict rare conditional failures, and compare the model assumptions with accessible physical packet controls. Priority and all four program gates remain open.
