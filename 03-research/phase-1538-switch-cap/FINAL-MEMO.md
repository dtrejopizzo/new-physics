# CLOSED · A switching frontier for the late mixer
## Record check
[Coverage](bibliography/). DERIVED. Extend [1537 C](../phase-1537-late-mixer/FINAL-MEMO.md). The tilted cap, covariance optimization and example values are post-design. Keep that disk, score class, private F and hypothesis that no late setting reaches the controller except through the intended electronic channel. The first mixer is fixed and known. The second pair may have a fixed public unitary before the late choice. Price only the protected pulse. Public preparation, storage, twirling and readout need separate time.

## SC1538A · PROVED · Exact reachable set
During a protected interval of length T use the single-particle Hamiltonian ℏ u(t)·σ on the stored pair, with Pauli matrices σ, no drift, idle endpoints and absolutely continuous controls of Euclidean norm ≤Ω and derivative norm ≤S almost everywhere (positive constants). The measured row projector pulled back through the pulse has a unit Bloch vector n. The public preset rotates the whole reachable set. Every cap center e is therefore available by choosing the preset before the experiment. With no preset e is the north pole.

The set is exactly e·n≥l, where l=cos(min(π,2A)) and

    A=∫ min(St,Ω,S(T−t)) dt over [0,T]
     = ST²/4 for T≤2Ω/S, otherwise ΩT−Ω²/S.

Indeed the Bloch path of the pulled-back projector has angular speed ≤2|u| by the Pauli commutator and unitary invariance. Endpoint and slope constraints give the envelope. A constant axis perpendicular to the initial and desired directions and a scaled envelope attain every shorter geodesic (choose either transverse axis at antipodes). The physical axis before accounting for the preset can be taken transverse to the measurement pole. Thus complex hopping with controllable phase suffices. To buy action a the minimum time is 2√(a/S) for a≤Ω²/S and a/Ω+Ω/S otherwise.

## SC1538B · PROVED · Reduction of the entire design problem
Let K be the covariance of n, D=diag(2s,2s,c) as in 1537, f=Dn. Centering is essential since the intercept is unknown. Full-rank designs have optimal linear score h=(DKD)⁻¹(f−E f). It satisfies the two moment constraints, and any difference from it satisfying the homogeneous constraints is orthogonal to it in mean square. Thus the cost is tr(D⁻² K⁻¹). Singular designs cannot satisfy the constraints.

For ordered eigenvalues x≤y≤z of K, minimizing over orientation and first angle gives
       
    F(x,y,z)=[√(1/x+1/y)/2 + 1/√z]².

Indeed for a fixed first angle the objective is a constant plus a multiple of the axial Rayleigh quotient of K⁻¹. It suffices to compare eigenvector assignments. Optimizing A₁/s²+A₂/c² gives (√A₁+√A₂)² at s²=√A₁/(√A₁+√A₂). Assign the smallest reciprocal to the axial term, since increasing that reciprocal from b to a≥b raises its square root by √a−√b and can decrease the half-weighted norm by at most half as much. The cap may rotate with the design. The optimum has diagonal covariance, so the signal and calibration weights have zero cross moments. This also attains the worst unit-disk residual criterion of 1537 C.

## SC1538C · PROVED · Global frontier and four-point attainment
The minimum is eight for l≤−1/4. For −1/4<l<1 it equals the following two-variable minimum

    μ ∈ [max(0,l), min(1,(1+4l)/3)],   t=1−μ²,
    x=(1−μ)(μ−l),   x≤y≤(t−x)/2,   z=t−x−y,
    minimize F(x,y,z), treating zero eigenvalues as infinite cost.

For l=1 no reconstruction is possible. To prove the reduction let μ=E(e·n). Trace K≤t and x≤Var(e·n)≤(1−μ)(μ−l)=v by averaging (1−e·n)(e·n−l)≥0. At fixed μ one can relax to trace t by increasing z. Negative μ when l<0 is dominated in this relaxation by μ=0 since both t and v increase up to zero. At trace t the unconstrained optimum is (t/4,t/4,t/2) with value 8/t by equalizing the first two entries and minimizing 1/√(x+y)+1/√z. For v<t/4 a minimizer must have x=v. Otherwise move toward that unconstrained optimum until x=v. The objective is convex because the Euclidean norm on positive coordinates is convex and increasing in each, reciprocal square roots are convex, and the outer square is increasing there. This move strictly improves any nonoptimal value. For v≥t/4 the first nonnegative μ reaching equality dominates larger μ by the trace bound when l>−1/4. Solving v=t/4 for μ<1 gives the stated endpoint.

Every retained triple is attainable. Center the cap along the first signal axis. Place probability (μ−l)/(1−l) at its pole. On the rim n₁=l, write (n₂,n₃)=√(1−l²)(Y,Z). Set r=z/(y+z). Use (0,1) with conditional probability r/(1+r) and (±√(1−r²),−r) with the remaining probability equally divided. Both rim means vanish and the conditional variances are 1−r,r with zero cross term. This realizes diag(x,y,z) since (1−μ)(1+l)=t−x. Finite feasible minima exist by compactness and divergence at singular triples. For l≤−1/4 use the construction at −1/4, μ=0, y=1/4, z=1/2 inside the larger cap. Conversely equality at eight requires trace one and these eigenvalues, hence zero mean and axial variance ≥1/4 along every cap center. This requires −l≥1/4. Without a preset the center is the calibration axis, requiring −l≥1/2 since that eigenvalue must be 1/2. That threshold is attained by north pole mass 1/3 and an equilateral rim at height −1/2 with equal remaining masses. The original 1537 signs alone required 3π/8 action without a preset.

## SC1538D · NUMERICAL · Example and risk
Optimal cost first occurs at protected action arccos(−1/4)/2. For assumed Ω=1 inverse ns and S=2 inverse ns squared the minimum protected time lies between 1.4117 and 1.4118 ns by [rational bounds](experiments/local.txt). These are illustrative caps, not measured specifications. The cost-eight risk bound of 1537 D is unchanged because the signal and calibration weight energies remain four each.

Even at action π/4 use l=0, μ=1/4, y=1/4, z=1/2 and s²=c²=1/2. The signal and calibration energies are 14/3 and 4. The same clipped proof gives (2·14/3+4)286/(100000·.98²)<.04 under the earlier gain floor. This short example is feasible, without claiming it minimizes cost.

## SC1538E · NO-GO · Exact spectral mask and perfect late secrecy
If the entire setting-dependent drive has compact Fourier support and is square integrable on the line, two waveforms identical on any open pre-choice interval coincide everywhere. Their difference has integrable compact spectrum by Cauchy–Schwarz and its inverse Fourier integral extends to an entire function by uniform convergence of the exponential series on compact sets. Apply the identity theorem. Thus a strictly bandlimited waveform cannot implement this exact late switch with identical prehistory. Slew control allows spectral tails. Secrecy of a controller tag alone need not imply waveform equality.

## Decision
Next combine a quantitative spectral-tail budget with the protected cap, allowing causal pulse shaping and charging lost action. The example omits the public preset cost and electronic storage losses. No continuum device or universal ceiling follows. Priority and all gates OPEN.
