# Capture action limits calibrated information before readout
## Record check
[Screen](bibliography/), [weak tails](../phase-2787-weak-tails/LAW.md), [thermal clock](../phase-2786-thermal-clock/LAW.md), [determinant](../phase-2770-coupling-price/LAW.md), [prior](../phase-2778-paid-visibility/LAW.md). Reopen 2787-7. The nuisance slope and parallel budget test were chosen in analysis.

## CA2788A · CONDITIONAL · Access
Keep TC2786 temperature and source, PV2778 commands, fresh lines, 100000 shots, T≤2.172 ps, θ≤.01. Allow an arbitrary finite initially empty passive bank with internal Hermitian H, one incoming line and column B in normalized time, no direct readout of scattered waves. Include all internal ancillas in the bank. Allow any passive processing after exposure and collective measurement of retained slots. As in WT2787 cap the total exterior response E in Hilbert–Schmidt norm by l=.0000065. This includes delayed transfer. No within-trial feedback. Trial controls may depend on earlier classical history.

Take B(0)=0 and ||B'||≤3.5 T/(40 ps). This models a linear full-scale slew using PT2782's delivered amplitude scale. The 40 ps generator observation is not a measurement of this coupling derivative. No requirement to close by time one. Alternatively grant n independently slewed orthogonal components each with the same scalar bound, still on the same incoming line.

## CA2788B · PROVED · Action
Set A=∫₀¹||B||². Then A≤n(3.5 T/(40 ps))²/3 by integration, with n=1 for an aggregate cap regardless of bank size. For the field-to-bank map S at time one, SS*=I−UU*, where U propagates the initial bank under −iH−BB*/2. Indeed both sides solve the same matrix evolution with forcing BB* and zero initial data. Jacobi's formula gives det(UU*)=exp(−A). Hence the squared singular values λ satisfy Σ−log(1−λ)=A. Later passive evolution multiplies S by a contraction on the left for interior inputs. For its retained map R and any rank-r input projection P,

    ||RP||²_HS ≤ sum of top r λ ≤ r(1−exp(−A/r)).

The first inequality follows by weighting eigenvalues of S*S by diagonal entries of P between zero and one summing to r. Pad with zeros. The second follows by concavity of 1−exp(−x). Also ||R||²_HS≤A. Arbitrary rotations do not increase these bounds.

## CA2788C · PROVED · Distinguishability
On success the two endpoint covariances differ by the difference of two injected rank-one forms added to the same background, so their interior difference Δ has rank ≤2 and norm ≤.112 by TC2786D (restriction cannot increase norm). For general rank ≤r and norm d the output covariance difference has trace norm at most

    D = d r(1−exp(−A/r)) + 2√A l + l².

Use B on the support of Δ and Schatten Cauchy–Schwarz on the exterior terms since the full covariance difference has norm ≤1. Endpoint state trace distance is ≤D by the [known mixed Gaussian bound](bibliography/) or the following argument. Along the covariance segment differentiate the gauge-invariant quasifree state in a rank-one direction uu*. In a basis starting with u, normally ordered moments are minors. The derivative vanishes unless both index sets contain u, then it is the complementary minor with the ordering sign. Thus the derivative equals (occupied minus empty projector) on that mode tensored with the quasifree state on the remaining compression: the same moments follow by moving the two first-mode factors together, and normal monomials span the finite algebra. Half trace norm equals one. Polynomial differentiation applies even at the boundary. Decompose the direction spectrally and integrate. Common herald failure only reduces the bound. No quasifree assumption on intermediate physical mixtures is needed.

## CA2788D · PROVED · Mixture information
For endpoint laws a,b normalized to mass one, let p be their mixture at y with weights (1±y)/2. The score is (a−b)/(2p). On a≥b the positive score is bounded by 1/(1+y), and elsewhere its magnitude is bounded by 1/(1−y). Each signed part integrates in magnitude against p to half the total variation distance. Therefore Fisher information ≤D/(1−y²), also for the quantum score by measuring its eigenbasis at that point. This improves the symmetric worst-score estimate in TC2786E. The factor is sharp given only distance: identical common mass 1−D and two disjoint private atoms of mass D give equality for D in [0,1]. This example asserts no physical attainability for the source.

## CA2788E · PROVED · Calibration
On the admissible path v=.8, z=−.32x with |x|≤.35, targets have slope .48 and |y|≤.168. Any standard has slope −.32 and |y|≤.752. Thus each contributes at most .238D information in x. Off trials contribute zero. This path balances two different score penalties instead of matching absolute slopes. Apply PV2778E's conditional score addition and cosine-squared prior (density cos²(πx/.7)/.35). Integration by parts against the estimation error gives unit cross moment with the joint score; the prior contributes π²/.35². With a uniform action budget the minimax squared error is at least

    1 / (100000 · .238 D + π²/.35²).

## CA2788F · NO-GO · Front end
[Rational replay](checks/control.py) uses 2(1−exp(−A/2))≤A−A²/4+A³/24 by Taylor remainder. [Bounds](experiments/control.txt) exceed .008875 for aggregate slew and .002074 for up to thirteen separately budgeted components. Both exclude .002035, even with unlimited subsequent internal Hamiltonian and no readout penalty. Fourteen components are not shown sufficient. These are minimax lower bounds on the declared family, not measured errors or a universal limit on electron interferometers.

## CA2788G · OPEN · Prebias
A coupling already present at zero evades the integrated ramp estimate. In particular a constant column can have zero derivative and nonzero action. Preloading from the same line can also correlate the initial bank with incident electrons. Next charge pre-window access symmetrically and determine when a stationary coupling and internal routing can evade the action obstruction. Interactions and direct output observation remain outside this theorem.
