# A dynamical bath with opposite effects on two control sequences
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2544](../phase-2544-binomial-reconstruction/LAW.md), [2531](../phase-2531-joint-budget/LAW.md), [2496](../phase-2496-sea-memory/LAW.md), [1810](../phase-1810-contour-influence/FINAL-MEMO.md), [624](../phase-624-intralead-sea/FINAL-MEMO.md). The bath evolves between two conditional pulses. We evaluate this family exactly without invoking a truncated cumulant expansion.

## IE2545A · CONDITIONAL · Continuum interaction
After capture and translation, before JB2531 pairing, let K count one marked orbital per C block of both species summed over the four rails of a group. Use fresh independent chiral sea copies per group and bundle. In a separate negative-frequency filled lead take a countable orthonormal set of real even smooth time gates compactly supported inside the centered aperture (disjoint symmetric pairs of intervals with shrinking widths suffice). Denote two gate annihilators by a,b and the rest by c_j, j≥1. As in SM2496A the Fermi projector compresses to I/2 by Fourier evenness and Parseval. On each finite gate algebra the restricted state τ is normalized trace by the quasifree monomial rule, hence tracial on the norm closure.

Write n=a* a, X=Σ 2^(−j)c_j* c_j and H=X(a* b+b* a). Apply in order
    exp(iγ K n), W=exp(−iλ H), exp(iσγ K n),   σ=±1.
These are bounded everywhere-defined number-conserving interactions. Disjoint real unit-area pulses multiplying the indicated generators with the corresponding Hamiltonian signs and ℏ realize the product in the interaction picture. H is quartic and its truncation error in norm is ≤2^(−J) after J spectators since the hop has norm one. Integrating the derivative of the interpolated exponential bounds the unitary error by |λ|2^(−J). No finite energy, spatially local Coulomb kernel or affordable synthesis of infinitely many gates is assumed proved. The separate lead and mode-selective storage are physical assumptions.

## IE2545B · PROVED · Bath motion and Wick defect
The spectator occupations are independent fair bits in τ. The first J digits give the uniform dyadic left endpoints and the tail tends uniformly to zero, so X is uniform on [0,1] and independent of the two gates. Conditioned on X=x the single-occupation sector rotates with transition probability sin²(λx), whereas empty and full sectors are unchanged. For occupation of a before and after W the flip probability is
    p = (1/2)∫₀¹ sin²(λx) dx = (1−sin(2λ)/(2λ))/4
with p=0 at zero. Equal and unequal ordered pairs each split symmetrically by trace invariance. At λ=π/2 this gives p=1/4.

For the intervening dynamics alone a'=W* a W=cos(λX)a−i sin(λX)b by the two-mode rotation. Thus τ(a'* a)=E cos(λX)/2 and τ(a'* a' n)=(1+E cos²(λX))/4 by conditioning and the two independent half occupations. Anomalous contractions vanish and τ(a' a*)=E cos(λX)/2. Subtracting the gauge-invariant two-time Wick prediction leaves
    Var(cos(λX))/4 = (1/2−4/π²)/4 > 0 at λ=π/2.
This is a dynamical four-field defect. The equal-time tracial state itself remains quasifree.

## IE2545C · PROVED · Exact readout law
For a word with K=k the bath evolution is U_k=exp(iσγkn) W exp(iγkn). A matrix element between k and l is multiplied by τ(U_l* U_k). Cyclicity gives τ(W* exp(iσγdn) W exp(iγdn)) with d=k−l. Expanding the two spectral projections gives exactly E exp(iγd(A+σB)), where A,B are the two occupation bits above. No intermediate observation is required. In particular the factor is one on diagonals. JB2531's CB versus BC contrast has d=0, and CC versus BB with the compensating A block has d=2, irrespective of spectator losses. Thus no extra translation harmonics arise. More generally any fixed post-translation channel with independent initial environment preserves the input frequency support by linearity, even when it mixes those lines between output categories.

At γ=π/4 the mean-class factors are
    F_minus=1−p,    F_plus=i p.
The lost and restored amplitudes sum to one. Their common phase within a protocol cancels upon role comparison. For equal kicks at λ=0 the nominal coarse laws are independent of μ at fixed ν even with arbitrary steps. At λ=π/2 the mean line reappears with one quarter amplitude. Opposite kicks instead reduce it from one to three quarters. This comparison varies the intervening coupling at fixed pulse schedule. It does not exceed the unattenuated gain. At a sign quadrature the per-visit Fisher information for its argument is qR²|F|² by differentiating q(1±R|F|cos φ)/2. This last expression assumes fixed offsets and does not price nuisance projection.

## IE2545D · NUMERICAL · Joint reconstruction
Allow additional TV ≤1/25000 about the resulting categorical response. BR2544 applies with mean visibility multiplied by |F| and unchanged contrast. At λ=π/2 in 99328 bundles per protocol the opposite sequence certifies radii (.20,.08) radians with joint failure ≤.007882 and the equal sequence (.62,.08) with failure ≤.009997. With stationary four-rail leakage, the TA2543 filter proof away from resonance still gives the root sample rate since each designated coefficient is at least qR|F|/2−2ε>0 for the restored mean and qR/2−2ε>0 for contrast. Use these floors instead of 1/40. No shot budget is claimed for comparing both protocols together.

## IE2545E · NO-GO · Classical simulation of the complete reduced channel
Draw the same joint bits A,B independently of the input and apply the one-body phase exp(iγ(A+σB)K). Averaging reproduces every matrix element in C, including unused sectors, for any subsequent system measurement. The same bit law works across kick strengths and signs at fixed λ. Thus even observing the gain reversal cannot certify the Wick defect against a classical correlated phase controller. This equivalence relies on two couplings to a tracial restriction. Access to the bath or additional noncommuting interventions changes the experiment.

## IE2545F · NUMERICAL · Replay
[Control](checks/control.py) sums the rational joint weights at both couplings, evaluates the fourth roots of unity and repeats the rational binomial tail certificate. [Output](experiments/control.txt) records gains and upward ppm bounds. The continuum trace and Wick defect are analytic. Priority open.
