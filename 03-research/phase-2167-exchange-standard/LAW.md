# An internal exchange standard from a correlated electron stream
## Record check
[Design](DESIGN.md), [screen](bibliography/), [positive-band loader](../phase-2101-state-budget/LAW.md), [collision](../phase-2153-phase-flag/LAW.md), [Bell decoder](../phase-2155-terminal-tetrahedron/LAW.md), [terminal](../phase-2165-additive-flags/LAW.md), [complex transfer](../phase-2166-paid-phase/LAW.md). No priority claim.

## ES2167A · CONDITIONAL · Changed source
Use independent pairs, one electron in each of two orthogonal chiral channels A,B with the same two orbital modes of SB2101B. The unknown common marginal has Bloch vector s of length ≤R=.15. Specify the joint input by

    ρ = [I + s·(σ⊗I+I⊗σ) − κ Σ_j σ_j⊗σ_j]/4,

with unknown κ in [.65,.68]. Assume independent fresh spectator occupations of probability p in [.47,.53], click efficiency e=.98, common occupied rotation π+δ about z with |δ|≤.2, and independent uniform survival q=.99e. Retain the ideal switched terminal, charge counts and trusted measurement axes. References and data come from the same pair source. No individual input state is known.

## ES2167B · PROVED · Positivity, resource and embedding
The state equals κ times the singlet projector plus (1−κ) times an equal mixture of τ⊗I/2 and I/2⊗τ, where τ has vector 2s/(1−κ) of length ≤.30/.32. This follows by expanding the singlet projector; tracing either register gives the claimed marginal. Any product of qubits has expectation of the summed Pauli products at least −1 by the dot product bound, hence so does any separable mixture. Here it is −3κ. This certifies entanglement of the specified state, not experimental exclusion of classical record models. No universal machine creating these pairs from unknown independent copies is presumed.

Create Ai then Bj on vacuum for each logical word ij using the channel-labeled positive-band packets. CAR and orthonormality give the four-word isometry. Apply the SB2101B window contraction separately on the two channel summands. Each success acts as a scalar times the logical identity, so double survival preserves every matrix unit and therefore the entangled state. Independent collisions on the reloaded rails implement the two local rotations conditional on classical occupations. This embeds the states and the ideal measurement model. Preparation of the incoming entangled stream is an added physical requirement.

## ES2167C · PROVED · A relative phase observable
On m calibration pairs measure

    H=(X⊗Y−Y⊗X)/2,   H²=(I−Z⊗Z)/2,

where X,Y,Z are orbital Pauli matrices. The odd block in order 01,10 is [[0,i],[−i,0]]. Apply diag(1,i) on A then measure the real symmetric and antisymmetric Bell words by TT2155B, reporting +1 for symmetric and −1 for antisymmetric, zero otherwise. Indeed the +1 eigenvector has relative amplitude −i. The phase can be fused with a local gate or charged separately. H commutes with a common z rotation. The calibration therefore needs relative orbital analysis but no absolute transverse input phase.

Write D_i for occupation, C_i for clicks, and B for double survival. With local angles α_i=D_i(π+δ) the correlation tensor is −κ R_z(α₁−α₂). Hence E[H|D,B=1]=κ sin(α₁−α₂) and E[H²|D,B=1]=(1+κ)/2. Put Z₀=B(C₂−C₁)H. By conditioning,

    E Z₀ = d sin δ,     d=2q² e p(1−p)κ,
    E Z₀² ≤ q²(1+κ)/4.

The last bound uses the disagreement probability of two iid clicks ≤1/2. The sign reverses when the flag order reverses. Dropping the order cancels the sine signal.

## ES2167D · PROVED · Unknown strength and occupation
Let hats denote estimates. Clip the mean of all 2m calibration clicks divided by e to the p interval. Clip the mean of B(2H²−1)/q² to the κ interval. Each raw estimate is unbiased. With ‖·‖₂ denoting root mean square error, the errors multiplied by √m are bounded by

    c_p=1/(√8 e),    c_κ=1/q,    c_Z=q√((1+.68)/4)

for p,κ and the mean of Z₀ respectively. Define d̂ by substitution and clip mean Z₀/d̂ to [−.2,.2] to estimate u=sin δ. Set d_min=2q² e (.47)(.53)(.65). Since |1−2p|≤.06, the scaled error for u is at most

    c_u=[c_Z+.2 q² e(c_κ/2+.12(.68)c_p)]/d_min.

Use γ̂=(1−p̂)²+p̂²(√(1−û²)+iû). Its real part is at least G=.494 by √.96≥.979 and p̂²≤.53². The derivative in u has norm ≤.53²(50/49) on this interval. The derivative in p has norm ≤.12+1.06×.2021<.34 by subtracting the value at zero phase and bounding the unit circle chord. Thus the scaled error for γ is ≤c_γ=.34c_p+.53²(50/49)c_u. These triangle bounds require no independence among estimates.

## ES2167E · PROVED · Correlated data variance
On the other pairs use the conjugate tetrahedral coin of AF2165. Given local vectors x,y and correlation tensor T, the probability of a particular vertex is 3q²[1+v·(x+y)+vᵀTv]/32 by expanding its parallel effect. Sign averaging with W=2v gives E W=q²(x+y)/2 and each E W_j²=q²(1+tr T/3). The conditional mean therefore still gives the PP2166B transfer γ for J=1−(C₁+C₂)/e and Y=W/q². The axial estimate uses Y_z.

Here tr T=−κ[1+2 cos(α₁−α₂)]. Averaging the cosine gives the squared modulus of the one-site phase mean, so E Y_z²≤A/q² with A=1−.65/3. For matched occupations the second-moment factor is 1−κ. For mismatched occupations its excess is ≤4κ/3. On mismatch E[J²|D]=(1−e)/e and mismatch probability ≤1/2. Thus for either transverse coordinate

    E[J² Y_j²] ≤ T₀/q²,    T₀=(1−.65)S + (4/3)(.68)(1−e)/(2e),

where S=.5+2(.53)(1−e)/e+.06²/2 bounds E J². The variance improvement comes from suppressing parallel counts on matched occupations, not from a stronger marginal polarization.

## ES2167F · PROVED · Uniform risk and control
Divide the mean of J(Y_x+iY_y) by γ̂, use mean Y_z and project onto the radius R ball. Data are independent of calibration. Conditional centering and the preceding bounds give

    N E|error|² ≤ [N/(N−2m)] 2(A+2T₀/G²)/q² + (N/m) R² c_γ²/G².

At s=0 the second term drops. With m proportional to N this is uniform inverse sample size risk. For an iid product source at s=0 any sequence of phase rotations conditional on the occupations leaves I/4 unchanged and the flags have no δ dependence. Even a joint output measurement cannot recover δ there. Thus the new resource changes identifiability. Entanglement necessity does not follow: the same moment inversion works for κ>0 below the entanglement threshold with correspondingly weaker conditioning.

## ES2167G · NUMERICAL · Paid schedule
[Code](checks/control.py), [output](experiments/control.txt). Exact fractions and upward square-root rounding to 10⁻¹⁵. At N=40000, m=3000 calibration pairs and 17000 data pairs, the uniform scaled risk is below 6.733 and the center bound below 5.901. The uniform root mean squared Bloch error is below .013. At most 80000 electrons including spectators, 170000 data gates and at most 15000 calibration gates are charged, excluding source preparation, routing and storage. The different source invalidates a direct advantage claim against the iid comparator. No physical timing or contextuality claim is made.

## ES2167H · OPEN · Next
Test whether an equally prepared separable stream or a classical latent mixture can achieve the same joint calibration and reconstruction frontier. Include uncertainty in the correlation tensor. A lower bound for matched resources is needed before attributing any operational advantage to entanglement. Hardware and priority reviews remain open.
