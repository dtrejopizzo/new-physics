# A local test for collective consistency
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [SI2453](../phase-2453-shift-information/LAW.md) without output commutativity or relative floors. Its claim and memo prefixes were corrected from ST2453 to SI2453.

## PS2454A · CONDITIONAL · Access
Keep [ST2452A](../phase-2452-shift-test/LAW.md), with arbitrary stationary qubit channel per budget, possibly singular. The two unknown efficiencies are unrelated and bounded below by η₀. No gate or channel changes between calibration and signal. Use its path-control states B₀,B₁. For unit path and qubit rays x,y define
    a_t=⟨x⊗y,B_t x⊗y⟩,    I=max (√a₁−√a₀)².
Compactness ensures attainment. Sufficiency assumes either channel knowledge or a supplied pair of rays and a lower bound j on their squared root difference with Nj diverging. Neither efficiency is supplied. Necessity grants channel knowledge. The exact consistency conditions with known channel are
    Nb² → ∞,    Mb² → ∞,    NI → ∞.
This is a threshold statement. The optimal rate is not asserted.

## PS2454B · PROVED · One event suffices
Apply ST2452C with the selected path and qubit projections. Let s₀=a₀+a₁, Δ=a₁−a₀. In either route, conditioned on occupancy of the first orbital, event probability before thinning is a mixture of a₀,a₁ according to second occupation. Both observed indicators thus have variance ≤s₀. Left minus right means are ηPΔ and η²PΔ for mean incident pair probability P. Since Δ²≥j s₀, the clipped ratio argument of SI2453B gives
    R E|η̂−η|² ≤ C[L^(−2s)+L^(2+2s)/(Nj)]
for pairing mass R and L uniformly sampled shell coordinates (one random index per trial from the first L). This remains valid if one probability vanishes. Taking L of order (Nj)^(1/(2+4s)) and applying the same passive reconstruction and pilot fit proves sufficiency. The selected projection needs no coherent joint path-control operation.

## PS2454C · PROVED · One lost left electron
Use SI2453C's two sources and common resolved loss pattern, retaining even that pattern for the converse. For one lost left electron, purify the unnormalized surviving pattern matrix. For each electronic count cell apply the square root of its effect to the surviving left-number components zero and one, obtaining f₀,f₁ as in SI2453D. Expand them in a common orthonormal basis of the residual register. For each basis index write the two coefficients as α₀,α₁. Then for a unit control ray y the contribution to its probability in experiment t is
    2r a_t(x,y),    r=|α₀|²+|α₁|²,    x=conjugate(α)/√r
for r>0, with t indicating whether the lost electron acted on the control. This follows by expanding the channel on the vector α₀q_t+α₁q_(1+t). Contributions with zero r vanish. The squared difference of square roots is at most 2r I. Summation over the residual register preserves this upper bound summed over indices by the reverse triangle inequality for Euclidean norms. The sum of r over cells and indices equals the pattern probability by completeness. Thus the bound charges even nearly dark cells correctly.

## PS2454D · PROVED · Two losses and collective decoding
For two lost left electrons only surviving left number zero remains. For each y compare the square roots of the output ray probabilities on q₀ and q₂ through q₁. Each adjacent difference is bounded by √(2I) by choosing a coordinate path ray. Thus the squared difference costs at most 8I times the cell mass. Zero left losses have no change. For each cell sum over a qubit basis chosen separately for that cell. The total squared Hellinger cost is at most 16I per trial, including the resolved pattern. By [QF2442E](../phase-2442-quantum-flags/LAW.md) the minimum affinity is attained by such conditional bases, including singular states. Hence root fidelity is ≥1−8I, also after hiding the pattern by Cauchy.

For bounded NI along a subsequence with N growing, 8I≤1/2 eventually. Products therefore have root fidelity ≥exp(−16NI). The preliminary decision does not invalidate the bound. Conditional on its classical history the subsequent preassigned product contributes at least the corresponding factor, and summing histories weights this by the preliminary affinity, itself bounded by the same product rule or successive conditional classical affinities. Common pilots can be conditioned on or simulated for this comparison. The optimal collective TV is thus at most √(1−exp(−32NI)) by the fidelity inequality. Nearest-source testing leaves positive risk. The two visibility requirements follow as in SI2453E and already imply N grows.

## PS2454E · PROVED · Relation to previous criteria
I=0 exactly when B₀=B₁ because product projectors span Hermitian matrices by local Pauli expansion. For SI2453's binary channel at θ=π the path marginal is I₂/2. For a flag of mixed-input weight p its projected path probabilities therefore lie between κp/2 and p. The shift block for that flag has Frobenius norm g/√2, hence an eigenray with absolute change ≥g/2. This gives I≥g²/(16p). For any mixed flag projection the probabilities are convex mixtures of the two flag probabilities and squared root differences are convex under common mixing by Cauchy. Each flag change is ≤g and its weight ≥p, giving I≤2g²/(κp). Thus the new test recovers the earlier threshold in this regime.

## PS2454F · NO-GO · A dark event defeats a squared norm rule
Measure the control in the X basis, outputting the classical sign. Let u=sin²(θ/2) tend to zero. The path ray selecting index zero and negative flag give probabilities 0,u/2, hence I≥u/2. For any product event the difference in root probabilities is bounded by the norm of the difference of the two path-control input vectors, by applying the square root of the pulled effect and reverse triangle. This norm squared is 2u. In contrast g is of order u. Indeed the negative block is the outer product of the two amplitudes (1−z^l)/(2√2) for l=t,t+1, each O(√u) by telescoping, and the positive block changes oppositely. The diagonal change u/2 supplies the lower bound. With u=N^(−2/3), fixed b and M=N, Ng² tends to zero yet NI diverges. This example drops SI2453's relative floor.

## PS2454G · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the homogeneous reduction and dark-event powers. No global optimization or experimental data.
