# Paying for lost parity under unmatched feedback
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BS2582](../phase-2582-both-slots/LAW.md), [SR2581](../phase-2581-signed-risk/LAW.md). Replace pooling by conditioning on an observed first-slot parity tag. All phase statements concern β modulo 2π.

## PD2583A · CONDITIONAL · Experiment
Keep BS2582's two-slot blocks, 6250 per source type and quadrature, independent input pairs, fixed delay and independent detection. Now the phase δ acting on slot two after odd first parity may vary arbitrarily by block and source type, with no smallness condition. It is chosen before each block independently of fresh outcomes and losses. The baseline offset θ remains common. A slot is retained only when both electrons survive (probability s), with an explicit erasure otherwise. Analyze ungated scores first. Each retained slot gives parity and, on odd parity, a signed equatorial outcome. Its conditional contrast is q=2r/s in BS2582 notation. Define p=s/2. The second analyzer cannot use the hidden first parity on erasures. No additional label information is used. The finite risk comparison retains the original full PPT comparator.

## PD2583B · PROVED · Removing feedback
Let F=E,O,M denote first even, odd, missing, of probabilities p,p,1−s. Write u=γ+α. The first score Y₁ (zero unless O) has mean p q cos u. Conditional on F the second score Y₂ has mean

    p q [f_F cos u + g_F cos(u+δ)],
    f=(1,0,1/2),  g=(0,1,1/2).

This follows by BS2582B and independent loss. In the inner product weighted by the three flag probabilities, let w=f−b g with b=(1−s)/(1+s). Since both squared norms are (1+s)/4 and the cross term is (1−s)/4, w=(1,−b,s/(1+s)) is orthogonal to g and has squared norm A=s/(1+s). The score W=Y₁+w_F Y₂ therefore has mean p q (1+A) cos u for every δ. Its range is within ±(1+b), and

    E W² ≤ p(1+A) + 2b p² q².

Indeed the second square contributes pA; the cross term occurs only on O where conditional independence gives E[Y₁Y₂]=p² q² cos u cos(u+δ). The negative odd weight compensates for the unknown histories in the missing tag. Omitting the second score except on E would replace A by p.

## PD2583C · PROVED · Sharp local price in the tagged experiment
Restrict here to independent identically distributed feedback within each type, with unknown complex mean m=E exp(iδ) that can vary independently between types. For a nominal γ choose the first and second axes at quadrature to γ. Y₁ is then centered and uncorrelated with w_F Y₂, and E W²=p(1+A). The derivative magnitude of its mean in γ is p q (1+A), with zero nuisance derivatives. Thus the efficient information per block is at least p q²(1+A) by Cauchy applied to the residual score. The same statement holds with unknown q at regular positive interior contrast via vanishing pilot fractions on the radial axes. First-slot pilots locate γ independently of feedback. At m=0 the bound is sharp for the observed parity/sign experiment: choose a unit speed of γ and vary m so that the derivative of exp(iγ)m is −b i exp(iγ). This is allowed at the disk center. In the second slot the conditional complex contrast has modulus q f_F and derivative tangent of length q |w_F|. Any equatorial axis therefore gives information at most p q² w_F² by sin²u/(1−q² f_F² cos²u)≤1. This holds even for axes chosen from the first outcome. The first slot adds at most p q² by conditional score addition. No higher moments of m's underlying phase distribution enter these probabilities, so its full distribution is not identifiable. Both quadratures on O identify the complex mean when γ and q are identified.

With N blocks and equal type weights the worst-case local efficient information supremum for β is N p q²(1+A)/4: difference the two independent angular estimates, or project the common θ by opposite half speeds. This is a local design statement about the ungated tagged receiver, not a quantum bound on unrestricted detectors. At s=1 it retains three quarters of the ideal known-feedback rate in BS2582C for q=a.

## PD2583D · NUMERICAL · Uniform finite risk
Use fixed quadratures, not local oracle settings. Set n=6250, h=.16, s=.98², q_min=.8·.975, q_max=.8. Write R=p q_min(1+A), V=p(1+A)+2b p² q_max². For each type the sample coordinates have conditional means independent of δ. Projecting their centered errors onto any fixed direction gives second moment ≤V/n by zero conditional covariance between different blocks, and a lower tail at hR bounded by exp(−n h² R²/[2(1+b)²]) by conditional Hoeffding. Here feedback may depend on previous ungated outcomes for this inequality; the gate comparison uses a preset drift sequence. Apply the angular argument in PE2572C and the BS2582D gate allowance for T=50000 slots:

    risk ≤ 4V/[n(1−h)²R²] + 8 exp(−n h² R²/[2(1+b)²]) + 8Tπ²/(BH−.003)².

At BH=200000, B|τ|≤.003 and d=128, [checks](experiments/control.txt) give risk below .00220. The larger nuisance family contains the fixed negative-transpose example of SR2581, hence its PPT minimax risk still exceeds .01. This is a worst-case comparison across the family. All 100000 incident electrons are charged under the ideal bank model.

## PD2583E · NO-GO · Wrong drift target
If θ can also differ arbitrarily between standards and signals, changing β by π and the signal offset by −π preserves the full input and output laws. The two chord losses sum to four pointwise, so the minimax risk is two, attained by guessing uniformly. Parity protects against odd-branch feedback, not an unreferenced phase origin.

## PD2583F · NUMERICAL · Replay
[Control](checks/control.py) checks projection identities and rational bounds. No hardware or priority clearance.
