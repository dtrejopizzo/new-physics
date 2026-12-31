# CLOSED · Private diagonal frames for positive hopping

## Record check

[Coverage](bibliography/). NE1323D showed that changing the sign of a hopping pulse does not cancel an additive offset. Here a separate initial exchange and two phase layers isolate faults in the routing network. Constants chosen during analysis. DERIVED, priority OPEN.

## RT1324A · PROVED · Isolating the route

Keep the fixed three-electron source of EB1322. First perform the private fair exchange of the two triples or idle, on the interleaved layout of NE1323A. Three simultaneous positive swaps introduce the same one-body factor −i on all six modes and hence only a global phase. Perform the fifth-root dephasing of ST1321A after this exchange. The order gives the same averaged channel: the exchange permutes diagonal words and preserves the span of the two surviving off-diagonal units. This produces the same classical strings even with entangled sources. Crucially the subsequent routing permutation is independent of this exchange and dephasing.

Let V be the ideal positive swap network for a uniform permutation, including its known column phases. For each key and sign coin, write the desired coding after dephasing as V C with diagonal C. Draw a fresh diagonal F of independent cube roots on the output orbitals. Apply V*F*V C together with the dephasing in one input diagonal layer, then the actual network R V, then F. Here V* denotes adjoint. The net deviation on the output is F R F*. Assume R may depend on the permutation and exogenous drift but is independent of the frames, key, sign coin and initial exchange. Unitaries are lifted to the three-particle sector throughout.

In the averaged channel the matrix unit x,y can contribute to u,v only if u−v=x−y modulo three, with occupation words as vectors. This is equality over the integers. Hence diagonal words undergo the stochastic matrix |R_ux|² and a complementary off-diagonal unit is multiplied by R_xx conjugate(R_yy) without any other output. Binary signs alone would not distinguish the two orientations. This identity holds for arbitrary number-preserving unitary route errors within the sector.

## RT1324B · PROVED · Additive angle envelope

Take arbitrary signed offsets |δ_j|≤.01 radians on at most fifteen intended positive π/2 routing swaps, including persistent offsets. In the output frame R is an ordered product of error exponentials with generators conjugated by ideal later monomials. Each generator has norm one and zero occupation diagonal. Put s=Σ|δ_j|≤.15. Telescoping gives ‖R−I‖≤s. Unitarity bounds each word's transition probability away from itself by q=s²≤.0225. Expanding the product, the linear diagonal vanishes and the higher orders give |R_xx−1|≤exp(s)−1−s. Thus each surviving complementary multiplier differs from one by at most s²/(1−s/3)<.024 by bounding the series from degree two. An independent fixed output phase drift as in NE1323B adds at most .015 to this difference.

Conditional on a classical source label the reference output after private averaging has diagonal p independent of the key, with each p_x between (1−q)/20 and 1/20+q. Indeed the ideal permutation makes the diagonal uniform and each routed word retains at least 1−q. Each B_j,A_j entry is .3 x z_j h_j/20 with x the source sign or zero, |h_j|≤1 and |h_j−1|≤.039 by averaging over permutations giving that particular label. There are no other off-diagonals. Thus all output density eigenvalues lie between (.7−q)/20 and 1.3/20+q.

## RT1324C · PROVED · A nonuniform diagonal reference

For the weighted message of CT1320A let P=diag p and 0≤u≤1. Weighting by 1+uS leaves P intact and adds complementary entries of modulus at most .15u|w_j|/20. This is a Slater mixture: reserve (1−q)I/20 from P and use the paired phase construction of CT1320A on this part, since .15u Σ|w_j|≤1−q. The rest is diagonal. On any simple wedge the absolute off-diagonal contribution is bounded by .0375u/20 times the squared norm by the complementary determinant inequality. Since P≥(1−q)I/20, the comparison factor relative to P is 1+uβ with β=.0375/(1−q)≤15/391. The contraction proof of CT1320B now iterates using these slot-specific P matrices. Their product is normalized and independent of the keys. This proves the collective tail with the modified β conditional on any reference string and then by averaging.

For residual science unitary error at most e=10⁻⁶ per entire command in sector operator norm, apply EB1322A to the reference channel including the noisy route. The initial measure-prepare representation in A and B gives Choi eigenvalues between .033 and 1.3/20+.0225. The Choi change is bounded by 2·1.4e+20e² by the vectorized cross-term estimate, hence relative excess below .0001. This covers small defects of the initial exchange and phase layers, assuming local implementations conditional on exogenous drift. Apply domination before conditioning on the reference string. For 87120 science slots and at most 2²⁰ leakage values the unconditional passive tail at .075 is below

2²⁰ exp(−87120[(.075−15/391)²/2−.0001]) < 10⁻¹⁴.

## RT1324D · CONDITIONAL · Active comparison and clock

Use EB1322C and NE1323C receiver assumptions, 7920 audits, the same audit mixer error bound .005 and a raised audit threshold .90. On science slots the gain perturbation is bounded by .039+.01 by B and receiver contraction. The remaining residual science score change is at most 2e by unitary comparison. Thus EB1322C's random-route argument with p=1/12 has margin

g=.15·.90−.075−.15(.01+.01+.039)−2e.

The fresh joint acceptance and miss probability is at most 95041 exp(−95040 g²/(2·1.8²)) < 10⁻¹⁰. After SE1311C's field allowance this is below 5·10⁻⁸. This does not guarantee frequent acceptance of a particular source.

Charge .0008 T₀ each for the initial exchange and six subsequent layers, and .0016 T₀ for each of two diagonal pulses. Total .0088 T₀. The [check](checks/local.py) tests sine-squared pulse caps including the route offset. The audit fits by using its one mixer and diagonal layer. With inherited overhead, 95040 cycles require 99665.5968 T₀. The restricted graph covers only the source. Exact idling, sign-independent positive hopping availability, device isolation and all other caps are conditional engineering assumptions.

## RT1324E · NO-GO · Frame dependence

For a route fault R(F)=F* R₀ F the entire averaged residual is the fixed R₀. Choosing R₀ a nontrivial small hopping rotation produces off-diagonal terms from a diagonal word at first order. Thus a bound on the norm of a general fault alone cannot justify the selection rule. This counterexample concerns frame-dependent complex hopping and does not contradict B's fixed real offsets.

## OPEN

Relax the much tighter initial exchange and phase-layer calibration or test leakage through analog control lines. These estimates do not verify device readiness.
