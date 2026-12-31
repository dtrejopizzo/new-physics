# CLOSED · Retaining the spectator across pair-charge sectors
## Record check
[Coverage](bibliography/). DERIVED. Use [CE1399B](../phase-1399-correlated-electron-width/FINAL-MEMO.md) consecutive disjoint triples a,b,c on one stationary [LGC1](../phase-607-local-gibbs-chain/FINAL-MEMO.md) train, −1<r<1. Apply a real rotation of b,c (equivalent hopping with a fixed phase choice) sending b to cos θ b+sin θ c and c to −sin θ b+cos θ c. Use [CB1400](../phase-1400-coherent-blocking/FINAL-MEMO.md) independent additions on a,b without veto, ρ=(I+xX+yY)/2 at x=y=0. Return all three modes on success, only F on failure. No other field access. Parts C–D add a post-design balanced orientation to test simultaneous large-sample gain and a finite budget. Both arms get the same preparation. All measurement operators preserve total charge.

## RS1401A · PROVED · Exact one-triple experiment
Write
     
P=(1+r)²/8, A=(1−r²)/8, B=(1−r)²/8,
b₀=B cos²θ+A sin²θ, C=B sin²θ+A cos²θ, D=(B−A)sin θ cos θ.

By the chain transition law the vacuum has weight P and the initial one-electron weights are A,B,A. In the rotated b,c block the diagonals are b₀,C and off-diagonal D. The one-electron success output is Pρ. In the two-electron basis ab,ac,bc the output is

    1/2 [ A+b₀    D     D(x−iy) ]
        [ D       C     C(x−iy) ]
        [ D(x+iy) C(x+iy)   C   ].

Indeed background a yields ab upon addition of b, while background b,c amplitudes (u,v) give u ab+v ac for addition of a and v bc for addition of b. Overall fermion signs on each fixed initial charge branch cancel in its density. Three-electron success and failure are signal independent: the a occupation was definite on each original string and the two input alternatives cannot interfere in those probabilities. Conditional on the original sign string all local outputs factor, with locally fixed input charge and disjoint mode order.

Measuring a,b total charge first removes the ab to ac,bc entries. Even granting the entire original occupation string, each slot then carries either one undisturbed ρ with a parameter-independent probability, or no signal. This follows by projecting the two vectors above onto ab and its complement (and treating vacuum separately). Thus at the origin **any** subsequent collective decoder has Fisher matrix ≤nq I with q=P+C, by the one-direction Pauli bound and averaging. Each separate axis attains that bound. Here first means pinching each pair before any operation mixing its charge sectors, including any readout with effects already block diagonal in those sectors.

## RS1401B · PROVED · Single-copy optimum
Let R be the leading two by two block inside the displayed matrix, v=(D,C)ᵀ, T=A+b₀+C−D²/(2C). The two SLDs on this sector couple bc to the same vector l=2(R+C I)⁻¹v=(D/T,1−D²/(2CT))ᵀ with real and −i upper blocks respectively, by the symmetrized derivative equation. On one electron use X,Y, elsewhere zero. Write L_X,L_Y for the complete scores. Both squared norms are

J=P+vᵀl=q+D²/(2T).

This is the exact optimum in each direction by spectral measurement and the SLD Cauchy bound. Since D²≤b₀C, T≥A+b₀/2+C≥√2|D|, and 0≤l₂≤1. Thus k²=||l||²≤3/2. The gain is strict for nonzero r and genuine mixing. No gain occurs for zero mixing or an independent train.

For one triple the maximum smaller Fisher eigenvalue is J/2. Refine effects into charge blocks and then rank one. In the two-electron block an effect vector (u,z) contributes Fisher trace 2|u* v|² |z|²/(u*Ru+C|z|²). Substitute 2v=(R+C I)l and apply Cauchy to (R^(1/2)u,√C z) and (z R^(1/2)l,√C u*l) with the second component phase adjusted so the products add. The result is bounded by (|z|² l*Rl+C|u*l|²)/2. Summing gives v*l. The same argument with scalar R=C=v=1 gives a unit trace bound on the normalized one-electron sector. Uniform random choice of the two spectral tests attains J I/2 by the trace bound and directional optimality.

## RS1401C · PROVED · One joint measurement on the correlated train
For even n, on every other triple swap the background rails a,b after the rotation but before injection. Undo this swap on the successful output. By covariance of exterior multiplication this is equivalent to replacing the local input by XρX, reversing y only. Use identical settings on both receiver arms. Put S=Σ L_X and H=Σ ε_i L_Y with ε_i alternating ±1. Couple S to a Gaussian position pointer of variance w>0 by translation, then read H sharply. These two reports form one POVM. Conditional on original occupations both local scores have zero mean at the origin (no bc coherence in that conditional two-electron block). Thus the first report has variance nJ+w and derivative nJ in x, zero in y.

For the marginal second report the nonselective channel averages common rotations exp(−iαS), α normal of variance 1/(4w), by Fourier transformation of the Gaussian. In each active two-dimensional score plane the scores are κX,κY with κ=1 or k; the orthogonal spectator vector is dark. Thus the rotated Y score contains a cosine Y term and a sine Z term at angle 2κα. Its square is invariant. The y derivative after averaging is at least nJ exp(−K/(2w)), K=2≥max(1,k²), since the sector contributions are nonnegative and ε_i²=1. The x derivative vanishes. The mean at fixed α cancels by the balanced signs and stationarity.

For completeness let m_i denote the unsigned rotated Y mean conditional on the original triple signs and α. Its second moment over signs is ≤4K α² J: the Y term has zero conditional mean, and squared expectation of the sine terms is bounded by their operator second moment, using sin²(2κα)≤4Kα². Covariance of these functions at separation j triples has absolute value ≤|r|^(3j−2) times that second moment. Indeed condition the centered functions on the facing endpoint signs. Conditional expectation contracts L² and the transition on the centered binary space multiplies by r per edge. Given signs the outputs factor at fixed α. Summing cross terms uses centered covariances because the unsigned mean contributions to the signed cross sum total minus n times the common squared mean. Hence

Var(second) ≤ nJ [1+2K |r|/((1−|r|³)w)].

The reports have zero covariance by complex conjugation in the real occupation basis. The Gaussian position Kraus operator is real symmetric as a function of S. The conditional post-pointer state at each position is real, and H is purely imaginary antisymmetric. Its conditional mean is zero. Consequently by projecting joint classical scores onto these two centered reports, the full Fisher matrix dominates the diagonal with entries

(nJ)²/(nJ+w),   nJ exp(−K/w)/[1+2K |r|/((1−|r|³)w)].

In particular w=√n gives nJ−O(√n) simultaneously. No claim that nJ is the optimal correlated-train upper bound is needed.

## RS1401D · CONDITIONAL · Finite resource comparison
For n=100000, r=−9/10, sin²θ=1/4 and w=550 (chosen after inspecting bounds), q=211/1600 and J=32413/181600. Using exp(−K/w)≥1−K/w the [rational check](experiments/local.txt) bounds the two entries relative to nq. Both exceed 1.31. This is a joint local Fisher gain over even the separate directional ceilings of the pair-charge-first class. It requires a calibrated coherent collective meter and a real rotation convention. The 100000 slots consume 300000 train modes. Free control time, ideal storage, exact pulses and known receiver settings are assumed. No claim of realistic shot-budget closure, advantage over all passive receivers, contextuality, or exclusion of arbitrary classical latent models follows. A classical mixture of the initial strings was used in the proof.

## Next dependency
Price the coherent charge-sector measurement and test whether a finite causal counter implementation retains a strict calibrated gain without a collective spin meter.
