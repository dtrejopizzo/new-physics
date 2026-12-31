# A necessary number of phase-sensitive shots
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AR2068A–G](../phase-2068-angle-risk/LAW.md). Route 2068-7 reopens with a varying nuisance path. The resource count and collective extension were added after seeing the separation. The tested paths are witnesses, without any optimality claim.

## PP2069A · PROVED · Separation
Use AR2068A's continuous phase, squared loss, two settings of 50000 shots each and independent stationary nuisance boxes. Use its fixed endpoint convention. A blind shot here means invariance of every final POVM effect under transposition on that register in that basis. Choose the exempt slots in advance, allowing arbitrary joint effects on the record subject to the remaining transpose constraints. The remote bit is classical throughout. Grant perfect retention.
With no exemptions worst risk exceeds .031536 rad². With every slot exempt it still exceeds .014051. By AR2068E both immediate (.0244) and paid (.0267) designs beat the blind class. Hence even access to both real register quadratures and remote-conditioned readout cannot replace access to the imaginary one in this model.

## PP2069B · PROVED · Reduction
Pinch each register in particle number since the input is block diagonal. A partial transpose is self-adjoint for the trace pairing. Average identity and transpose separately on every constrained factor, moving these averages onto the product input. This preserves the distribution and replaces each such input by its real part, a positive normalized matrix. No complete positivity assumption on transposition is needed because the input factors across shots. The construction includes adaptive real single-shot POVMs with classical memory by expansion into products. Global reality alone does not impose the hypothesis. For instance a product of two imaginary Pauli matrices is real but changes sign under either individual transpose, and adding identity and dividing by two gives a distinguishing effect.

## PP2069C · PROVED · Calibration submodels
For signed angle y=σθ use v,g,h,a,D of AR2068B. Set
    b=.054−k(.8+y), s=.45D+.0001−r y(1−y²/.64), G=2s/v.
Take (r,k) in units .0001 from (0,0), (18,7), (21,13). These are different possible parameter points at different phases, with no drift inside each experiment. The b bounds follow immediately. H checks .45v≤s≤.5v on every closed slab. Thus the supremum over the original box dominates each path average even though the estimator does not know the calibration.

## PP2069D · PROVED · Information envelope
Write dots for y derivatives. For late label t use P,L of AR2068B with u=s(1+h/v)/2. Set j=1−b, M=sP. Vacuum and double masses are j²L−jM and b²L+bM. Singles have block (T I+q·Pauli)/2 with
    T=2bjL+(j−b)M, q=M(a,g,h)/v
in real, real, imaginary order. Delete the last component on blind slots. For either experiment add the two scalar terms (mass derivative)²/mass to
    (|q̇|²+(T Ṫ−q·q̇)²/(T²−|q|²))/T
and sum over t. Call the totals B(y), F(y) for blind and full respectively. All denominators are strictly positive by H.
Indeed the symmetric logarithmic derivative α I+β·Pauli satisfies Tα+q·β=Ṫ, Tβ+αq=q̇. Solving and taking its pairing with the derivative yields the formula. For any effect E and state ρ with score S the outcome derivative is the real part of Tr E Sρ. Hilbert–Schmidt Cauchy bounds its square by Tr(Eρ) Tr(E SρS). Summation gives the stated upper bound, attained locally by spectral measurement. Finite partitions give the same bound for general outcomes by conditional score approximation. Product scores add with zero cross terms by centering. Thus collective processing cannot exceed the sum.

## PP2069E · PROVED · Prior integration
Put u₀=θ/.8 and use density proportional to (1−u₀²)^(2n), n=1,2,3. With J_m the integral of (1−u²)^m from zero to one, the prior information is
    H=16n²(J_{2n−2}−J_{2n−1})/(.64 J_{2n}).
This follows by squaring the log derivative. Reflection leaves the prior invariant, hence either setting gives the same integrated B and F, denoted by bars. With m predetermined exempt slots, integration by parts as in AR2068F yields the lower bound
    1/(H+(100000−m) B_bar+m F_bar).
This applies to biased rules and to a random schedule independent of the data and parameters with m replaced by its expectation, by including that schedule in the record.

## PP2069F · PROVED · Resource implication
For (18,7), n=1, H below certifies the A endpoints and rules out risk ≤.0244 with at most 23484 exemptions or ≤.0267 with at most 14544. Consequently those targets require at least 23485 and 14545 exempt slots respectively for deterministic schedules. These are necessary budgets, not sufficient designs. If the slots are chosen adaptively based on calibration outcomes, the averaged information increment may correlate with the angle and the same budget proof need not apply.

## PP2069G · PROVED · Controls and scope
With n=1 the constant path yields weaker certified floors .026586 and .013006. Its first certificate alone fails to separate the paid upper bound. A stronger tilt (21,13) gives .030221 and .013752. The path comparison concerns certificates, without identifying a least favorable prior. Both full receivers still have overlapping risk brackets. Basis rotations using a complex phase reference must be charged at the input effects. This conclusion does not establish a basis-independent resource, an experimental rate, or a universal uncertainty law.

## PP2069H · NUMERICAL · Replay
[Script](checks/control.py) and [output](experiments/control.txt). AR2068H supplies the packet intervals and affine arithmetic. Cover y by 400 closed equal slabs with a shared linear coordinate. Compute the mass of each slab by binomial antiderivatives with outward arithmetic. The first three columns are the path integers and n, followed by lower floors in millionths. The budget rows invert E and the script independently checks the excluded integer endpoints. No sampled data. A missing interval power operation in the first run was corrected by repeated multiplication before any estimates were obtained.
