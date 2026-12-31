# CLOSED · The price of the gain direction

## Record check

[729-1](../phase-729-adaptive-design-order/FINAL-MEMO.md) knows the readout. [728](../phase-728-mirror-bayes-order/FINAL-MEMO.md) uses an additional trial per corrected observation for unknown gain. [368](../phase-368-passive-score/FINAL-MEMO.md) and [616](../phase-616-calibrated-circle/FINAL-MEMO.md) treat other calibrated designs. Searches covered efficient information, unknown gain and optimal design terminology. [Priority limits](bibliography/README.md). The dual proof, boundary argument and numerical margin were selected during analysis. This is a derivation with priority open.

## CAD1 · PROVED · Leading minimax risk with two charged standards

Keep the repeatable, independent binary actions of ADO1. Let the physical click law before readout for action a be c_a+b_aᵀz in [0,1] for all real two-vectors ||z||≤1. Include empty and occupied standards (c,b)=(0,0),(1,0). Their actual outputs go through exactly the same readout, and **each costs one trial**. The other actions include two independent b directions. Physical transfer is known. The unknown intercept d and slope η are constant for the run, with 0≤d≤0.001, 0.9≤η≤1 and d+η≤1. No displays are available. Assume measurable policies. No coherent reuse or history-dependent feasibility is allowed.

Use the compact convex parameter set Θ of θ=(d,η,x) with ||x||≤η and x=ηz. Write t_a=(1,c_a,b_a) as a column. A recorded bit has mean p_a=t_aᵀθ and standard deviation σ_a=√(p_a(1−p_a)). The target g(θ)=x/η has derivative matrix G=(0,−z,I₂)/η, in column blocks. Define

    L(θ) = inf Σ_a σ_a ||l_a||     subject to Σ_a l_a t_aᵀ = G,
    C = sup_{θ in Θ} L(θ).

The infimum uses finite lists of two-vector coefficients, including standards. The four specified spanning actions give uniformly bounded feasible coefficients. If R_N denotes minimax squared disk error over all adaptive N-trial policies and estimators, then

    lim N R_N = C².

### Meaning of the coefficient cost

For fixed coefficients, fractions π_a give scaled variance Σ σ_a²||l_a||²/π_a. Its infimum over positive fractions is the squared cost, by Cauchy–Schwarz with limiting allocation proportional to σ_a||l_a||. Zero variance actions can receive arbitrarily small positive fractions. Repeated labels may be combined. This calculation alone does not address parameter uncertainty.

### Lower bound against arbitrary classical feedback

At an interior point θ₀ all p_a are uniformly bounded away from zero and one, because d>0 and d+η<1. There is a real two-by-four matrix D with

    ||D t_a|| ≤ σ_a(θ₀) for every a,    〈D,G(θ₀)〉 = L(θ₀),

using the Frobenius pairing. Indeed the coefficient infimum with G replaced by a variable matrix defines a norm: subadditivity follows by concatenation, finiteness by spanning, and positivity by bounded t_a and the uniform noise floor. Support the unit ball at G/L in finite dimension. Testing single terms gives the inequalities and conversely those inequalities bound every representation. This does not assume an attained optimal action mixture.

Localize θ to a cube of half-side r centered at θ₀ inside the interior, using independent rescaled densities proportional to (1−u²)² on [−1,1]. Each prior coordinate score has second moment 10/r² by integration. For the joint score S of prior and transcript, integration by parts gives

    E[(estimate−g) Sᵀ] = E G.

Indeed the prior vanishes on the boundary and the estimate at fixed seed and binary transcript has zero derivative. Restrict to projected estimates. At fixed history the action has no parameter derivative. The data score increments are centered given the past and θ with second moments t_a t_aᵀ/σ_a². Bounded t_a and the interior noise floor justify averaging over seeds. Set

    κ(r) = sup_{a,θ in cube} σ_a²(θ₀)/σ_a²(θ).

This tends to one uniformly by the same bounds. Thus E||D S||²≤10||D||_F²/r² + N κ(r). Cauchy–Schwarz bounds N times worst risk below by

    〈D,E G〉² / [κ(r)+10||D||_F²/(Nr²)].

Taking r=N^(−1/4) for sufficiently large N gives liminf at least L(θ₀)².

For a boundary point θ, move to θ_s=(1−s)θ+s θ_int for any fixed interior point. Concavity of Bernoulli variance gives σ_a(θ_s)≥√(1−s) σ_a(θ). Correct any near-optimal representation at θ_s to represent G(θ) by the fixed spanning basis at additional cost O(s), since G is Lipschitz on Θ. Consequently L(θ)≤L(θ_s)/√(1−s)+O(s). Interior lower bounds therefore suffice even at noiseless standards.

### Attainment in the limit without a calibration oracle

Use n=4 ceiling(N^(2/3)/4) pilot trials split evenly across the four spanning actions. Invert the four means and project onto Θ to obtain θ̂. Uniformly E||θ̂−θ||⁴=O(n⁻²): an average of k independent centered bounded bits has fourth moment at most (k+3k²)/k⁴ by expanding and eliminating singleton indices. The fixed inverse and projection preserve the order.

Fix ε>0. At each point choose finite coefficients and strictly positive fractions with variance cost below C²+ε. In a neighborhood of the point vary the coefficients continuously to keep the derivative constraint exact, adding the correction on the four spanning actions. Include these labels in advance with small positive fractions using the strict slack. By continuity the same variance bound holds on a smaller neighborhood. Compactness gives a finite cover, with a measurable first-cover choice at θ̂. The lists have bounded lengths J, bounded coefficients and fractions bounded below for this ε. Every choice uses only the model and pilot data.

Take ceil((N−n−J)π_a) fresh trials per selected label, with J the maximum list length. Ignore spare trials. For empirical means Y_a use

    g(θ̂) + Σ l_a(θ̂) (Y_a−t_aᵀθ̂),

projected onto the disk. Before projection its conditional bias is the Taylor remainder g(θ̂)+G(θ̂)(θ−θ̂)−g(θ), bounded by a constant times ||θ−θ̂||² since η≥0.9. Its conditional variance trace is at most

    [C²+ε+K_ε ||θ−θ̂||]/(N−n−J),

since the variance functions are uniformly Lipschitz and the chosen lists have the bounds above. Hence N times worst risk is at most

    N [C²+ε+O_ε(n^(−1/2))]/(N−n−J) + O(N/n²).

Let N grow and then ε decrease. All pilot and final standard trials are charged. This two-stage argument does not establish the same result for an entirely nonadaptive design.

## CAD2 · PROVED · Mirror improvement pays for the change in gain sensitivity

Use the LCD disk and the common repeatable nonnegative capture magnitudes of [728](../phase-728-mirror-bayes-order/FINAL-MEMO.md), q≤0.30, including two independent slopes. Each class admits its own fixed detuning, zero or ten, for every signal trial. Reflect the mirror disk coordinate as before. The same trusted standards are available on each side. Let C₀,C₁₀ denote the **root** constants in CAD1, distinct from the squared-cost convention in ADO1.

For a signal action the physical intercept decreases by δ, the spectral mass in [0,10], while b is unchanged. Its design column thus changes by −δ e_η where e_η=t_full−t_empty. The bounds in MBO1 before readout give ||b||≤4δ. For arbitrary feasible resonant coefficients, keep every signal coefficient on the mirror side and add

    v=Σ_signal δ_a l_a

to the full standard and −v to the empty standard. This restores the complete matrix constraint, including the gain column. The increase in standard cost is at most

    (σ_full+σ_empty) Σ_signal δ_a ||l_a|| ≤ 0.332 Σ_signal δ_a ||l_a||,

since the occupied probability is at least 0.9 and the empty probability at most 0.001.

Meanwhile the standard deviation function σ(p)=√(p(1−p)) has derivative at least 0.43 on 0<p≤0.301. Indeed its derivative decreases to 0.398/(2√(0.301·0.699))>0.43 there. Both signal probabilities lie in this range or its closure by the capture cap. Thus the signal cost drops by at least 0.43 η Σ_signal δ_a ||l_a||. Since 0.332/0.9<0.369, the net saving is at least 0.061 η Σ_signal δ_a ||l_a||. The target columns imply

    2/η = tr Σ_signal l_a b_aᵀ ≤ 4 Σ_signal δ_a ||l_a||.

It follows for every θ, every near-optimal coefficient list and therefore the two suprema that

    L₁₀(θ) ≤ L₀(θ) − 0.0305,
    C₁₀ ≤ C₀ − 0.0305.

In particular the limit of √(N R_N,res) minus √(N R_N,mirror) is at least 0.0305. The gain survives full adaptive optimization and reference allocation in the stated stationary model. This is a bound on scaled root risk, not a percentage or a trial count. The mechanism is quantitative: the decrease of per-signal Bernoulli standard deviation exceeds the cost of correcting the changed response to unknown gain.

## Scope and next dependency

A sufficient pointwise criterion is that the signal standard deviation saving per unit physical offset exceed the sum of the two standard deviations of the references. Its failure alone would not imply reversal. Standards of unknown purity change the score columns. Drifting readout, coupling uncertainty, reference preparation time, memory and nonrepeatable waveforms are outside CAD1. No threshold at 100000 trials is established for this full action class. Test whether uncertain standards admit internal identification or an irreducible error floor. Priority and the four program gates remain open.
