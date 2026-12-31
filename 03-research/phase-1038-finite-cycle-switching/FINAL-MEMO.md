# CLOSED · Finite guards preserve the signal but not the switched transport cap

## Record check

[1037](../phase-1037-filtered-causal-transport/FINAL-MEMO.md) route 1037-2 reopens with the disconnected line as reference. Use [1033](../phase-1033-absolute-transport-frontier/FINAL-MEMO.md) for prices and [1035](../phase-1035-compact-source-leakage/FINAL-MEMO.md) for the compact family. [Design](DESIGN.md), [search](bibliography/), [checks](checks/cycle.py), [receipt](experiments/cycle.txt). The logarithmic coefficient and the variable-ramp bound were added during analysis. Priority OPEN.

## FSC1038A · PROVED · A finite input guard

Use FCT1037A with real line coupling b(t) replacing √(2γ) and decay b²/2 replacing γ. Let b ramp smoothly from zero to √(2γ) over a fixed unit interval, stay constant for B=H+2G and ramp back over a unit interval. The same translated ramp profiles are used at all e. The hopping u is supported in the central H interval. Take G=3 log(1/e)/γ with e the incident budget. Thus B/H→1. Include the auxiliary as a second zero energy atom with independent half occupation initially. It is discarded at the end and a fresh auxiliary is supplied for the next independent trial. This is not a claim of reversible return to its input state.

The finite map is unitary by flux and backward solution. The memory-to-line column remains exactly √p g and the memory-to-auxiliary terminal entry vanishes because the inverse design has y=0 outside the drive. At drive start the free auxiliary differs from the infinite-history solution by exp(−γG) times the difference at plateau start. On the common input space including the fresh atom this row difference has norm at most 2 exp(−γG), since each start row has norm one. Propagation to the retained memory and all central output modes has norm at most one by flux. Their covariance therefore differs in operator norm by at most 4 exp(−γG). Later shutdown cannot affect these modes and the memory is decoupled. In particular the charge bracketing at p=q,3q survives by continuity and the chosen p still satisfies p=2q(1+o(1)). The error O(e³) in the cross amplitude divided by √q is negligible compared with √(eL), and the sector denominator perturbation is o(q). The CSL3 constructions thus retain their leading quadrature information at finite guards, before charging the switches. This statement grants storage of the earlier record modes.

## FSC1038B · PROVED · Logarithmic cost of the idle cycle

Charge S or P of ATF1 on the full switched unitary relative to the disconnected device. Include both atom legs with the specified input occupations. These are transition-weighted spectral prices, not calorimetric heat. They can be defined by their nonnegative integrals even when separate frequency moments diverge. For u=0 the line perturbation is the real kernel

    K(t,s)=−b(t)b(s) exp(−∫_s^t b²/2) 1_{s<t}.

Its line contribution to P equals that to S by simultaneous frequency reflection and N(−y)=1−N(y). Atom-line entries are the homogeneous decay envelopes from each end times b, with uniformly bounded H¹ norms by exponential decay on the plateau and fixed smooth ramps. Their costs are O(1) by Cauchy–Schwarz. Atom-to-atom cost vanishes.

For a simultaneous translation by h put D(h)=||K(·+h,·+h)−K||²_HS. In the unitary Fourier convention

    S_line = (1/(4π)) ∫_R D(h) dh/h².

Indeed the integral of |exp(iu)−1|²/u² is 2π by Plancherel on a unit box. For |h|≤1 we have D(h)≤C h² uniformly in B. Differentiation along both variables leaves the step unchanged, differentiates b only at the ramps and gives the factor (b(s)²−b(t)²)/2 from the exponential. Each nonzero derivative term has an endpoint in a fixed ramp and exponential decay in the separation, up to fixed constants. Thus the joint derivative has uniformly bounded squared integral.

For h≥1 compare with the kernel K₀ restricted to both arguments in [0,B], where the plateau starts at zero. The removed ramp terms have bounded Hilbert–Schmidt norm by the same endpoint argument. At lag r=t−s>0 the admissible interval has length (B−r)₊. Its translated symmetric difference has length 2 min(h,(B−r)₊). Hence

    D₀(h)=∫₀^∞ 4γ² exp(−2γr) 2 min(h,(B−r)₊) dr
         =4γ min(h,B)+O(1).

The error is bounded by twice the first lag moment. The triangle inequality on square roots yields D(h)=4γ min(h,B)+O(1+√min(h,B)). The error divided by h² is uniformly integrable from one to infinity. By evenness,

    S_idle=P_idle=(2γ/π) log B+O(1).

Here equality between prices also holds on the idle atom legs by reality, half auxiliary occupation and zero memory coupling. The artificial sharp cutoff K₀ is used only at translations ≥1.

## FSC1038C · PROVED · The weak drive cannot cancel the leading switch cost

For a line input i let R_b be causal integration with propagator exp(−∫_s^t b²/2) on the finite cycle interval. The line difference from idle equals

    b R_b A R_b b,     A(t,s)=u(t)G(t,s)conj(u(s))1_{s<t},

as in FCT1037C with G the driven memory propagator entry. The operator norm of R_b is uniformly bounded by convolution with C exp(−γr) on positive lags because the two ramps total length two. The maps b R_b and b R_b* into H¹ of the whole line after zero extension are uniformly bounded by their differential equations, the endpoint zeros of b and its bounded derivative. Since ||A||_HS≤||u||²₂=O(p), the line difference has squared separate first moments O(p²) by differentiating the two outer factors. Its squared transfer seminorm is therefore O(p²) for either price. By triangle inequality in the weighted kernel norm the driven line price differs from idle by O(p√log B+p²)=o(1) since p=O(1/L), log B∼L.

All atom legs have bounded H¹ norms uniformly: for a homogeneous unit input the internal norm is ≤1, ||by||₂≤1 by flux, and differentiating by gives terms bounded in L² by ||b'||₂, ||b||∞||u||₂ and a constant times ||by||₂. Backward evolution gives the row estimate. Thus for the complete driven cycle

    S=(2γ/π) log B+O(1),       P=(2γ/π) log B+O(1).

This estimate uses a fixed γ and fixed ramps. It is not a statement that every switched realization has that coefficient.

## FSC1038D · NO-GO · Even long guards have a price

Suppose instead the cycle is supported in any interval of length T_cyc containing a constant plateau of length H with the same weak drive and fixed γ. Both prices obey a lower bound C(γ,k) H/T_cyc for sufficiently large H, independent of the ramp shapes. To see this, Fourier transform the line kernel in the input variable. At each input frequency y its output time support has length T_cyc. Cauchy–Schwarz bounds the output spectral power within radius π/(2T_cyc) of y by half the total at that y. The |x−y| moment thus costs at least π/(4T_cyc) times that total.

A fixed positive fraction of order H of the kernel mass has |y|≤γ. Indeed put the plateau at [0,H]. For t in it the idle row from 0≤s<t has input transform of modulus

    (2γ/√(2π)) |1−exp(−(γ±iy)t)| / |γ±iy|,

bounded below on this band for t≥1/γ. Earlier inputs have total row norm at most √(2γ) exp(−γt) by the unit norm bound on the auxiliary row at time zero. Their integrated squared mass is bounded. The driven change for inputs and outputs inside the plateau is O(p) in Hilbert–Schmidt norm by FSC1038C on the plateau alone. Earlier inputs in the driven experiment affect plateau outputs through at most two internal dimensions, with operator norm ≤1 by flux, hence squared Hilbert–Schmidt norm ≤2. The reverse triangle inequality proves the band claim. Both the symmetric weight 1/2 and the occupied weight N(y) have positive floors on this band.

Consequently meeting either cap e requires T_cyc at least of order H/e for this architecture, even before pricing a supply or resetting its state. This is necessary only. No sufficiency at that duration is claimed. The earlier relative-scattering result and this obstruction refer to different resource accounts. The next test is whether one shared stationary contact across many preparations can amortize the boundary cost without treating correlated thermal trials as independent.
