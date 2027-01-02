# Four-mode vacancy controls relative phase after two additions
## Record check
[Screen](bibliography/), [RR2733](../phase-2733-relative-reference/LAW.md), [SC2724](../phase-2724-sector-calibration/LAW.md). Reopen 2733-6 without conditional product states. The sector proof below extends the planned quasifree test to arbitrary backgrounds with a vacancy floor.

## SS2734A · CONDITIONAL · Common preparation
Choose a four-column isometry U of smooth compact positive-band orbitals on a single chiral line, two per arm. One choice is the polar normalization of four delayed copies of a smooth packet (independent by exponential polynomial uniqueness). In each round a fresh possibly history-dependent background on the CAR algebra is chosen before private labels. Let v be the probability that all four incident modes are empty, assumed ≥1/64. No independence across modes. For a pure signal spinor f and reference r=+X in their respective arms use addition operator K_f=a*(Uf)a*(Ur), with spinors embedded in their arms. Mix unnormalized K_f preparations linearly with density ρ(x)=(I+x₁X+x₂Y)/2 in the signal arm, and normalize once by the joint success d(x). Count two accepted additions per round. The standard and target labels are private at this accepted-trial interface, with no herald side record.

Use the RR2733 local axes and gains with conditional relative harmonic real ≥γ>0 given the current background, independent local readout noise, offsets ≤δ. Quantum outcomes may be correlated. Between rounds no retained quantum bath memory is assumed.

## SS2734B · PROVED · Exact vacancy identity
In the incident modes let X_j,Y_j be the second quantizations of the Pauli matrices in arm j, zero locally on zero and double occupancy. Define O=(X₁+iY₁)(X₂−iY₂). Independent random selection of local measurement axes as in RR2733B gives the expectation of O by expansion of the four joint moments, without factoring them. A common rotation cancels and detector gains multiply the joint moment.

For perfect mode matching, K_f* O K_f vanishes outside the four-mode vacuum on both sides. Each creation raises its arm number by one and O acts only on one particle in each arm. On the vacuum the matrix element is the product of the two injected spinor means, since the two local operators are even. Hence the exact accepted mean before detector gain is

    M(x)=v(x₁+i x₂)/d(x).

In particular this uses neither Wick factorization nor a one-body determination of v. Success is the prior joint vacancy of f and r, so v≤d(x)≤1. For a quasifree sea with compressed vacancy L=U*(I−F)U, Wick gives v=det L and d(f)=L_ff L_rr−|L_fr|². For a non-Gaussian sea the corresponding joint occupancies are needed.

## SS2734C · PROVED · Slope and aperture
Write d(x)=d₀(1+t·x). Positivity on the full unit disk implies ||t||≤1. On the original square ||x||≤b=0.213. Differentiating x/d(x) shows the symmetric derivative of M is bounded below by v(1−b/(1−b))I since d≤1. This exceeds 0.011 I at the vacancy floor.

Truncate U in a finite time interval and polar normalize to P with ||P−U||≤e=10⁻⁹; squared tail mass summed over columns ≤e²/4 suffices as in SC2724B. A local complex Pauli is twice a creation-annihilation product, so its change has norm ≤4e by CAR and the product change ≤16e. The unnormalized mean error and its unit directional derivative each have modulus ≤16e by contraction of K_f and trace norm one of the incident density derivative. Since |d'|≤1, the derivative error after division is at most 16e(64+64²)<0.001. The actual map therefore has symmetric derivative ≥0.01 I. This construction fixes one finite aperture before N and uses no bath-dependent receiver.

## SS2734D · PROVED · Paid recovery
Use the RR2733D coin on arm one between target and current estimate, with r fixed in arm two. The product mark multiplied by signed two has squared magnitude ≤64. Its conditional mean before offsets is the average of the response difference times the conditional relative gain. Each ideal complex joint mean has modulus ≤4 by operator norm, so offsets perturb the difference by ≤16δ. With κ=0.01γ the same projected update of step 2/[κ(k+2)] gives

    R_{k+1}≤(1−2/(k+2))R_k+512δ²/[κ²(k+2)]+256/[κ²(k+2)²].

This follows by 32δ√R≤κR+256δ²/κ. Consequently R_k≤256δ²/κ²+256/[κ²(k+1)] by induction from k=1. For fixed positive γ and zero differential offset the squared error is O(1/N) uniformly, despite arbitrary common rotations. The constants do not certify practical finite-shot gain.

For a matching order lower bound take a fixed white half-filled background and perfect axes. Then d=1/4 independent of the incident spinor. On x=(±t,0) simulate each target from a classical X eigenstate label with probabilities (1±t)/2 followed by the common normalized preparation. Even supplying N such labels, the [PC2729E](../phase-2729-projective-counts/LAW.md) affinity test with t=1/(2√N) forces risk ≥1/(16N) for N≥12. This lower bound concerns the stated one-target, one-standard interface.

## SS2734E · PROVED · Nonzero exchange in the continuum
Choose four disjoint smooth unit spectral bumps u₁,…,u₄ inside the band. Take the first signal and reference basis vectors to be (u₁±u₂)/√2 respectively and their second vectors u₃,u₄. Set vacancy on the four supports to 3/4,1/4,1/2,1/2 with smooth transitions in the gaps. Then v=3/64. At signal basis input one and reference +X the cross vacancy is 1/(4√2), so d=1/4−1/32=7/32 instead of 1/4. At x=(x₁,x₂) the first signal population is half, hence d=15/64 and M(x)=(x₁+i x₂)/5. This four-column choice uses the general construction in A rather than requiring translated copies. For a genuinely thermal example choose separated bumps with distinct average vacancies all above one half. The same rotation gives a nonzero cross term and v>1/16. All bumps admit the finite-aperture approximation of C.

## SS2734F · NO-GO · Vacancy cannot simply be omitted
Use a finite-mode background with exactly one of the four modes occupied, uniformly mixed, and an independent vacuum outside. Success has probability 1/2 for any orthogonal added pair, yet the accepted state has three particles in the span. In exact matched modes O has identically zero response. This refutes inference of a useful product slope from success alone. Other observables or finite-aperture leakage might still identify the target. This example makes no general impossibility claim.

## SS2734G · NUMERICAL · Checks
[Checks](checks/) test constants and the sector support. B–F DERIVED, priority open.

### SS2734F supplement · PROVED · Matched lower marginals
Take equal mixtures within even or odd occupation parity of the four incident modes. The states agree on every proper subset of those modes because each three-bit string has exactly one completion per parity. Both states are invariant under orbital rotations (normalized parity projections), so this holds in every orbital basis. Thus d=1/4 in both, but v is 1/8 versus zero. Their perfect product responses are x/2 and zero respectively, identifying the plane with complex numbers. Mixing either with the white half-filled state in equal parts gives v=3/32 and 1/32 respectively, both inside the recovery contract, and slopes 3/8 and 1/8. At a common origin the finite-window directional derivatives differ by at least 1/4−0.002 by C. Thus lower marginals through three modes and even matched addition probabilities do not determine the response. This concerns the chosen moment, not optimal Fisher information. Post-design control.
