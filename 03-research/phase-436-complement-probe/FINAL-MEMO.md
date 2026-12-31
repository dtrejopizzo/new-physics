# CLOSED · A binary intervention and the price of using it rarely

## Record check

[435-2](../phase-435-crossed-controls/FINAL-MEMO.md) reopens with a protected choice within each public setting. [Search](bibliography/). Priority OPEN. The rare-tag minimax experiment and conditional variance refinement followed the initial design.

## CMP1 · PROVED · Minimal hidden alphabet in the binary receiver model

Use the nine TWA2 projectors P_s. A public setting s can be realized by a fixed XCT1 command pair for each difference, or simply by preparing P_s in the delayed reference slot without a signal transform. For that same public command use a fresh independent tag I. The tag selects P_s with probability 1/3 and (1−P_s)/2 otherwise, where 1 denotes the three-dimensional identity. The latter is a physical mixed one-electron reference prepared by equally mixing two orthonormal states in the complement. Count this as one binary choice between density operators. Pure implementation needs additional preparation randomness or an ancilla. The protected apparatus must not reveal the choice or the mixture component to the losses. Their independence is an assumption.

Use the ideal seven-port receiver and record the retained distinct edges of distances 1 and 3 as in BIP1. For each edge e, its double registration probability w_e in [.64,1] may depend arbitrarily on the entire public setting. Assume independent attempts within each setting, stable mean state ρ, loss independent of the current tag and input given occupancy, and no extra clicks. Write f=tr(P_sρ), X=f−1/3, g=G cos(2πk/7) at edge distance k. Overlaps conditional on the tag are f and (1−f)/2. Their mean is 1/3. Given registration at e,

    Pr(I=1 | e,s)=(1−gf)/(3−g),    Y=b_e(3I−1),   b_e=1/3−1/g.
    E[Y | e,s]=X,    E[(Y−X)² | e,s]=2b_e²+b_e X−X² ≤9b_e²/4.

Thus even a mixture of retained edges with unknown weights suffices for each setting. Reconstruct by the TWA2 dual. The mixing probability 1/3 is the largest possible weight of the pure projector if a state-independent average overlap 1/3 is required: positivity in its direction gives that bound and fixes the complementary density at equality.

Without any hidden alternative, the public pure reference protocol admits the full-record spoof of XCT3. The same construction works with only the public complementary reference since its overlap at I/3 is 1/3 and its sensitivity is at most one. Thus two hidden alternatives are minimal within this public menu against arbitrary command-dependent gain correlations of FPL3. This is not a universal minimum in physical resources. Revealing the tag restores the spoof separately at each tag.

## CMP2 · PROVED · Rare interventions cost inverse effective sample size

Consider ideal optics, N attempts divided evenly up to rounding over the nine fixed settings, and a pure-tag probability 0<p≤1/2. Under the iid gain model above the minimax squared HS risk for the mean is Θ(min(1,1/(Np))), uniformly in p. Include the complete seven-bit records in the lower bound.

For the upper bound use one fixed distance-one edge. Write A=1−gf, B=1−g(1−f)/2. Its tag probability is pA/[pA+(1−p)B]. This is O(p), and its absolute derivative in f is p(1−p)g(3−g)/[2(pA+(1−p)B)²], bounded below by a positive constant times p. Its acceptance probability is at least 2·.64(1−g)/49. Take a fixed quota equal to half this lower probability times the block length rounded down. Conditional on enough records the tag frequency variance is O(p/N). Clipping to the attainable interval and inverting costs O(1/(Np)) MSE by the derivative bound. Shortage costs exponentially little by XSC3. Bounded loss covers small quotas, and the fixed dual preserves order.

For the lower bound compare I/3 with I/3+diag(ε,−ε,0) where ε=1/[20000√max(1,Np)]. Apply FPL3's sign law separately per public setting to match **only the common complementary tag**. Keep that same law when the rare tag occurs. This respects hidden assignment. In detail use f₀=1/3, f₁ the alternative complementary overlap, and

    u=.82 G(f₀−f₁)/[1.4−.18(1−G f₁)],
    v_ij=[.81((1−g_ij f₀)/(1−g_ij f₁)−1)−.18u]/.01.

The alternative sign density relative to uniform is 1+u Σ_i s_i+Σ_{i<j} v_ij s_i s_j, giving efficiencies .9+.1s_i. Since |f₁−f₀|≤ε≤1/4000, the [check](checks/) bounds its absolute deviation from one by 3000ε. It is positive and FPL3's matched single and pair moments make the common-tag bit laws identical.

On the rare branch revealing the sign vector and the unknown electron's diagonal band label dominates the recorded bits by classical simulation with the same reference and conditional optics. The two revealed variables are independent. Their likelihood second moments under the baseline are bounded by 1+9000000ε² and 1+6ε² respectively. Conditional expectation onto the actual record cannot increase the second moment by Jensen. Thus the per-attempt second moment including the tag is ≤1+10000000pε². Multiplication gives ≤exp(1/40) over the experiment. TV is at most √(exp(1/40)−1)/2 by Cauchy. Testing with the nearer estimate yields average squared risk ≥2ε²(1−TV)/8. This proves the order, with loose constants. The theorem is about statistical cost of a rare control, not a lower bound of one bit of entropy per shot.

## CMP3 · PROVED · Finite gate and imperfect protection

Use p=1/3. Keep the seven paths and BIP2 tolerances with R as gate margin, reference trace distance ≤.01 for each tag, signal error ≤.001, adjacent phase error ≤.1, skew ≤.0001T and label corruption ≤.001. For each public setting and edge let the two conditional gain probabilities differ by at most λ, within [.64,1]. Assume no dependence on the actual state, arrival times or mixture component given tag, setting and edge. Replace gains by their midpoint, costing at most λ/2 in TV per tag. Let e=5π·.0001+.001+λ/2, H=.021, l the FER3 miss allowance, C and B as in BIP3. Let z₀ be the ideal tag-averaged retention with midpoint gains. Then actual retention z satisfies |z−z₀|≤Δ=CH+e+l and z≥z_min where z_min is BIP3's lower bound on z₀ minus Δ.

For a retained edge write t=X/b_e. The cosine enclosures give |b_e|>1.5 and |t|≤4/9. The full-line effective overlap error before skew is in [−.021,.011] since visibility loss only decreases overlap. Center this interval at −.005. The nominal unnormalized centered score (Y−X) on accepted events has mean zero. Its overlap perturbation is bounded by z₀ times

    A=.016(4/3+(4/9)/3)+.005(4/9).

Indeed |b_e g|=1−g/3, E|3I−1−t|=4/3+t/3 and E[3I−1−t]=−t. This uses a common effective overlap across ports for each tag before skew. At fixed tag the score with zero assigned on rejection has range length ≤2B|3I−1| since zero lies between opposite-signed retained scores. Average this bound for the TV error and use the maximum absolute score for lost events. The accepted bias and variance are therefore bounded by

    b=A(1+Δ/z_min)+[(8/3)Be+(4B/3+2/3)l]/z_min,
    V=(9/4)B²(1+Δ/z_min)+(2B+2/3)²(CH+e)/z_min.

For V compare the nonnegative centered square to CMP1 before gate rejection. Rejection only removes terms. Extend electronic mislabelling by identity outside the gate.

Use 5555 attempts per setting, 99990 electrons including references. Average the first 1700 retained Y values per setting. On shortage anywhere return I/3. Otherwise add the nine centered estimates times D_s/9 to I/3 and project onto densities. Conditional on joint success each setting has iid retained marks, independently across settings. The squared dual bias costs ≤12b² by TWA2. Independent variances contribute (96/9)V/1700 since ||D_s||²=96. Use XSC3 and union bound for shortages.

The [receipt](experiments/complement.txt) gives total bounds 12b²+(96/9)V/1700+18 exp(−12). A preliminary scan used the twelve-setting variance multiplier 8 and was discarded. With the nine-setting multiplier the R=128 bound at λ=0 is .132697, inconclusive at .125. At R=160 (335.75T) it is .120367. At R=192 (399.75T) allowing λ=.001 gives .124545. These tolerances are assumptions, not observed gain measurements. The comparisons use a design threshold, not a new universal benchmark.

## OPEN

Can an implementation suppress the physical tag signature without requiring an additional protected random mixer? Determine what remains identifiable if the reference must be pure for each protected command.
