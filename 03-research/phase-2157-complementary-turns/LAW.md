# Signed turns and unequal storage
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RS2156](../phase-2156-rotation-shield/LAW.md), [SO2154](../phase-2154-shared-offset/LAW.md), [flag rule](../phase-2153-phase-flag/LAW.md). Internal derivation.

## CT2157A · CONDITIONAL · Control
Keep RS2156A, including blind downstream unitary error t, pair depolarizing exposure z and independent pairs. Now each of the four single-qubit frame commands (input and fused correction per electron) has fractional rotation gain error f with |f|≤g. It may depend on the entire nominal command including orientation and flag. It must be fixed across equivalent signed implementations, with independent implementation coins, no downstream response to their choices, and stationary statistics. Assume pure axial dephasing with transverse factor exp(−w') for the first stored electron only, 0≤w'≤w, after collision before correction, independent of axes and flags. This commutes with physical phase signs. Work at w≤.01, t≤.06, z≤.01.

## CT2157B · PROVED · Local cancellation
Represent a logical rotation by an axis and angle θ in [0,π]. Use turn X=θ with probability 1−θ/(2π) and θ−2π otherwise. These are identical on density operators in the one-electron sector. Global signs are harmless because losses are incoherent. Then E X=0 and E X²=θ(2π−θ)≤π². For the transverse complex amplitude the residual multiplier differs from one by at most

    |E exp(i f X)−1| ≤ f² E X²/2 ≤ 5g².

Integrate the second derivative twice for the first bound. For π²<10 use 22/7−π=∫₀¹ x⁴(1−x)⁴/(1+x²) dx>0 by division. If gain instead equals g sign X at θ=π, the residual angle is always gπ. Thus the cancellation is lost at first order.

## CT2157C · PROVED · Transfer cost
Condition on all nominal classical choices including bath occupations and flags, independent of the unknown signal. Before either command the local Bloch length is at most R since the intervening conditional phase and dephasing maps are unital contractions. A single averaged replacement therefore costs ≤5Rg²/2 trace distance (the difference has eigenvalues ±half the vector distance). Tensoring a spectator preserves this distance. Telescope the four local replacements before entangling readout and average the conditioning. On double survival the final classical variation costs at most D=10Rg² by contraction. Hence mean displacement ≤4D and squared moment increase ≤4D by report diameter and squared range. Incomplete pairs still give zero.

## CT2157D · PROVED · Unequal inputs
For the ideal frame commands, SO2154C now gives second slope λ and first slope μ=λ−2r(1−exp(−w'))(1−p+p cos δ)/3 by averaging signed axes. Thus 0≤λ−μ≤2rw/3. RS2156B still removes the quadratic term as both inputs are scalar multiples of s. The new slope before pair depolarization is μγ₁+λγ₂, where γᵢ uses only the i-th Pauli term of J in RS2156B. Each |γᵢ|≤4/6 since the four effects sum to at most identity and each Pauli term has norm one. Their sum is γ≥1−3t²>2/3 so both are positive. The averaged pair density in RS2156D replaces |v|² by μλ|s|² by bilinearity.

## CT2157E · PROVED · Uniform certificate
Write a=(1+2r)/3, q=.99e, r=e/(2−e), e=.98, d=.2, N=40000 and R=.15. Combining the slope bounds gives the ideal-command interval [l,a] with

    l=((a−rd²/3)(1−3t²)−4rw/9)(1−z), c=(a+l)/2.

Project the sample mean of all pair reports divided by cq² onto the ball. Survival cancels from the bias and leaves one inverse q² in the variance. By independence, raw second moment and contraction of projection the N-scaled worst risk is bounded by

    2(3+a²R²+t²+4D)/(c²q²) + N(R(a−c)+4D)²/c².

This requires neither a measured gain nor a measured wait contrast, only certified envelopes. Compare with SO2154B at b=.03. Unmodeled classical readout faults are excluded.

## CT2157F · CONDITIONAL · Timing
The signed qubit turn has generator σ_axis/2, so its integrated operator angle is at most π. Reserve the same one ns triangular slot per command as TT2155F with fractional headroom g on amplitude and slew and signed control. Assume exact implementation probabilities for the finite frame alphabet. Keep h/π headroom on the two density pulses, t=2h. A first-electron hold of 10 ns with dephasing rate ≤.001 per ns permits w=.01. A subsequent pair interval ≤20 ns at depolarizing rate ≤.00025 per ns permits z=.005. These example intervals price different stages. No claim that actual hardware meets them.

## CT2157G · NUMERICAL · Comparison
[Replay](checks/control.py), [output](experiments/control.txt). Columns are 1000 times h,z,w,g followed by floored savings ppm. For h=.02 rad, z=.005, w=.01 and g=.01 the savings bound is 11.6266 percent. Raising g to .03 makes the certificate inconclusive. It does not establish physical failure.

## CT2157H · OPEN · Device boundary
Independent priority, sign-dependent gain asymmetry and finite detector calibration remain open. Next replace assumed gain matching by a measurable or self-correcting control condition.
