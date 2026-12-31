# A memory-stable price for losing the flag mode

## Record check

[Design](DESIGN.md), routes 261–264, [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [HH](SWITCHED-COUNTS.md), [IK](CAUSAL-DRAIN.md), [screen](bibliography/). Reopen JB by pricing signal transmission instead of the field covariance. The rank-three lift and numerical caps were selected after analysis. Priority OPEN.

Use the independent comparison, with a two-row source and a three-row source in each slot, assignments chosen before the pair using prior classical records. Move the mandatory .8 transmission onto source and field before the passive network as in IK. Complete each projected source span to the stated rank inside its four input rails if necessary. On that span let S be the map to the retained rows, excluding mandatory attenuation. Thus the retained field coefficients L satisfy SS*+LL*=I with any empty extensions included. All unused output modes are discarded permanently. The incident field may be entangled across time, independent of the source. In particular there is no product approximation to the sharp sea here.

## AP1827JD · PROVED · Discarded-mode tangent cancellation

Fix a scalar parameter direction and work locally. Suppose a normalized purification ψ of a fresh input has tangent j J_c ψ, with real j and

    J_c = c† r† U − U* r c,

where c is a source mode, r an inaccessible purifying mode and U a unitary on an auxiliary label. Work in the order c,r before the other modes so pair creation maps 00 to 11. The operator is skew and has norm one. Suppose ψ has support on 00 and 11, and expectation of J_c zero. The auxiliary unitary acts only on the reference. These hypotheses are verified below.

Write λ=1−||Sc||², using the same letter for the unit vector. If λ>0 normalize the discarded projection of that vector to a mode d. Pulled back to the input, d=√λ c+√(1−λ)e with e orthogonal to c, possibly containing other signal and memory modes. Rotate the inaccessible outputs and reference infinitesimally by −j√λ J_d. This changes no accessible probability. The corrected tangent is

    j(J_c−√λ J_d)ψ = j√(1−λ) J_{√(1−λ)c−√λ e} ψ.

The equality uses real coefficients. Its squared norm is at most j²||Sc||², also at the endpoints. Its inner product with the original is zero as an operator on the incoming memory: the e term flips r but leaves c fixed, and the c term has zero expectation. This uses no occupation bound on e. In particular leakage in the conjugate output direction need not be diagonal in a chosen signal basis.

For a sequence, purify the local channels and store an orthogonal copy of each classical history in the inaccessible system. Conditional on a history, the corrected isometry V obeys V*V'=0 on memory. Thus past tangent and fresh tangent are orthogonal by the product rule, including when the past tangent extends into future field slots. Later isometries preserve this identity. For the two independent local source networks one can apply them sequentially before the joint readout. In a parameter-independent flagged mixture use orthogonal purifying labels and average squared norms. Consequently four times the sum of expected local squared tangent bounds upper bounds the record Fisher information, by Cauchy-Schwarz on each outcome. One may take different purifications in different directions. No reference label is delivered to the estimator.

## AP1827JE · PROVED · Rank-two and rank-three prices

**Rank two.** Choose c along the least transmitted right singular direction, with squared transmission t₂. The reduced two-mode state is diagonal in any orbital basis because the one-body matrix is scalar and the state conserves charge. The other occupation has constant marginal. Conditional on its value, purify the Bernoulli occupation of c as cos β |00⟩+sin β |11⟩. Its tangent uses U=I and j=β'. Four times the averaged j² is the original directional classical information. Hence the coordinate trace contribution is at most t₂ a(r₀) with a from HH and r₀ the disk radius. In particular t₂=1−||L||². In this member every large bath component costs signal at the level of the upper bound.

**Rank three.** Use the retained flag g and two private orbitals of 1819. Put t₃=||Sg||². Conditional on one private electron (probability η=.8), use labels l=1,2 for its orbital. At the center the diagonal entries for occupied g are p_l/2 with p₁=ηs, p₂=η(1−s), up to relabelling. Those for empty g are (1−p_l)/2. In a unit transverse direction the occupied block's off-diagonal derivative has modulus ηv/4 with v=2√(s(1−s)), and the empty block's derivative is its negative by the constant private marginal. No private electron gives zero derivative. These formulas follow by dividing the two informative blocks of 1819 by η.

Take the phase convention making the derivative positive real. Purify by

    ψ = Σ_l |l⟩private |l⟩reference
          (√(1−p_l)|00⟩ + √p_l |11⟩)/√2.

Use c=g, U the reference-label swap. Then J_g has zero expectation. Tracing the tangent plus its adjoint gives opposite off-diagonal derivatives ±jD/2 where

    D=√(p₁(1−p₂))+√(p₂(1−p₁)),    j=ηv/(2D).

Indeed the swap aligns each changed amplitude with only the other reference label. By the triangle inequality on vectors (√((1−η)s),√η s) and the same with 1−s,

    D² ≥ η[1+(1−η)v] ≥ η(2−η)v².

Thus the directional contribution 4η j² t₃ is at most b t₃ with b=η²/(2−η). For a point of radius r₀<1 decompose the input into weight r₀ at the fixed radial boundary and weight 1−r₀ at the center. Vary only the center component at speed 1/(1−r₀) to realize the desired tangent. The cost is at most b t₃/(1−r₀) per direction. At s=0 or 1 the tangent vanishes directly.

The distinction between the two prices matters. For a balanced rank-three span one can keep the flag and one private direction and replace the other private row by a pure bath row. Then ||L||=1 but the remaining two signal modes still have a nonconstant double probability along the axis of the retained private superposition. For example in the ideal signal-plane model take the equal private superposition and an orthogonal unused bath mode. Its joint occupation with the flag has derivative η²/4. In the causal model matched rows give the same derivative with η replaced by the matched transmission, since independent gauge-invariant rail noise adds only constant lower moments. The bath row can be chosen dot-free by IN. Thus multiplying the entire rank-three bound by 1−||L||² would be false. This example does not show zero cost relative to an optimal rank-three receiver.

## AP1827JF · CONDITIONAL · Dense access on the bare train

Let u,w bound the respective averages of t₂,t₃ across slots in expectation at every prior point. They may also be deterministic uniform caps. JD–JE give a scaled minimax lower bound by HH's prior argument:

    4 / [24/(nR²) + u E a(r₀) + 2w b (1+R/[2(1−R)])].

Here R=.2, n=50000 and the HH upper estimate for E a uses E r₀≤R/2 and E r₀²=R²/4. The [exact check](checks/flag_price.py) and [receipt](experiments/flag_price.txt) give 54000/13567 for (u,w)=(.6,.6) and 162000/40781 for (1,.45), both above 3.94. Thus IJ separates these classes at period 12 without restricting bath frequencies, outcome floors or the number of bath-sensitive slots. The result requires the specified rank allocation and transmission budgets. It does not cover arbitrary allocations or large transmission in both members.

OPEN. Combine the horizontal tangent price with the single-record incompatibility cost in the high-transmission regime. Taking the sum of two directional bounds here loses the factor of two in the rank-three center comparison. The unrestricted certified period remains 500.
