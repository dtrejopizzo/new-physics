# CLOSED · Fixed-charge bath side information and continuous disk risk
## Record check
[Screen](bibliography/). DERIVED. Reopen [1552 C](../phase-1552-charge-benchmark/FINAL-MEMO.md) with an explicit outside register. The nuisance box, sample thresholds and circular prior are post-design. This is a different port and preparation from 1552. No reduction of a generic thermal sea to the assumed register is claimed.

## BP1553A · PROVED · Accessible algebras and port model
Use the [1471 mixed disk](../phase-1471-joint-disk/FINAL-MEMO.md) on four input modes. The two complementary words A=12 and B=34 have probability 1/4 each, the four other pairs 1/8 each and the only off-diagonal is z/4 between A,B and its adjoint, |z|≤1. Independent of this state draw a uniform pair W of bath modes out of four. Occupy W in the bath and its complement in four reference rails. The joint bath-reference state is the equal classical mixture of these six products. It has fixed charge in each register. Repeat independently.

Use identical collection rows y_i=√t s_i+√b d_i+√(1−t−b) v_i, where s,d,v denote source, bath and independent vacuum inputs. These orthonormal rows extend to a passive unitary. Intensities t∈[.098,.102], b∈[.798,.802] are fixed unknowns. Reference occupations are counted with common independent efficiency η≥.9, no dark counts, and no mixing with signal. The two detected reference particles, when both survive, identify W exactly. The receiver can store the four signal modes until the reference decision. Assume no extra storage noise. The mode model embeds into orthogonal normalized finite-window packets on independent lines by applying the same row pointwise in time and collecting only the specified packets. For example take √(2/T) sin(πu/T) on (0,T), zero elsewhere, with other packet modes vacuum. This embedding is a full-line kinematic model, without positive-frequency support, interacting propagation or a priced preparation.

Compare identical ports, sources and 100000 slots. The smaller algebra grants the complete four-mode signal output including all of its charges, total reference count (hence combined detected charge), and arbitrary collective decoding. Grant also the nuisance values for its lower bound. The larger one adds the resolved reference pattern. Neither accesses lost modes, incoming W directly, or a purification. Passive four-mode source frame rotations are allowed per shot, with iid source states and no across-shot encoding. The oracle bound below survives classical choice of these rotations based on earlier records. The resolved receiver uses no such rotations. Reading more of the same counters is an information resource.

## BP1553B · PROVED · A classical flag reweights an unchanged coherence
For diagonal input word J the output bits are independent conditional on J,W with probabilities p_i=t 1_{i∈J}+b 1_{i∈W}. This follows from the product of independent rail splitters on occupation inputs. Rail phase covariance for fixed W preserves the difference of occupation patterns between bra and ket. The AB difference uses all four rails, so the only output coherence is again AB. Its multiplier is t² by pulling back the normally ordered complementary four-operator monomial: only the four source terms can carry that difference. No diagonal probability depends on z.

Write S_W for the sum of output A,B probabilities. For each J sum the two Bernoulli word probabilities and average with the above source masses. At t=.1,b=.8 this gives

    S_A=S_B=3281/5000,    S_split=73/5000,
    S=mean_W S_W,         H=t²/4.

Without the pattern the central AB block is (S/2) I by complement symmetry, with coherence H z. Every other block is parameter independent. The reference total alone is independent of W even at imperfect efficiency. In contrast, conditioning on a split pattern reduces the AB probability while preserving the unnormalized coherence. Only the bit split versus same-plane is needed for that selection. The resulting gain does not witness nonclassicality of the reference.

## BP1553C · PROVED · Oracle lower bound for the entire signal algebra
Take the unit-circle subfamily z=exp(iθ) and the nominal port. This prior is used only for a lower bound on full disk minimax risk. In the AB block the derivative is H times a transverse Pauli matrix Y_θ that anticommutes with the radial Pauli matrix. Thus L=(2H/S)Y_θ there and zero elsewhere satisfies ρ'=(ρL+Lρ)/2, with tr ρL²=4H²/S. On N products the sum of local L has second moment N times this number since tr ρL=0. For any POVM effect E, Cauchy–Schwarz gives (tr ρ'E)²≤tr(ρE) tr(ρ L E L), likewise for effect densities with respect to the trace measure. Thus every classical output has Fisher information at most 4NH²/S. Uniform bath charge-two mixing is invariant under every passive orbital rotation. The channel therefore intertwines passive input rotations and output rotations by identical row coefficients and vacuum invariance. Such controls can be simulated after collection on the same product, including adaptive rotations. Total reference counts add only independent randomness.

For any disk-projected estimate h and joint likelihood score U, integrate the derivative of h·z' times the likelihood around the circle with uniform prior. In real coordinates E[h·z]=E[U h·z']. Hence E[(h−z)·(U z'−z)]=1 and squared risk is at least

    L_N=1/(1+4NH²/S).

Finite-dimensional smooth densities and bounded estimates justify integration. At zero probability use zero score as the derivative vanishes. This includes every flagged two-mode strategy of 1552 using only the specified total charges.

## BP1553D · PROVED · Calibrated upper bound with losses
Accept only complete reference records. Use the first 52000 split patterns for science and the first 25000 same-plane patterns for calibration. Return zero if either count is short. The two category probabilities are at least .54 and .27. The failure probability is ≤2 exp(−80) by the Bernoulli Hoeffding bound (the centered log moment generating function has second derivative ≤1/4, giving the bound by exponential Markov optimization). Conditional on category labels the selected copies are independent and uniform inside each category.

On calibration shots count the occupied signal outputs among the two indices outside W. The mean is t by half occupation. The second moment is at most t+t²/2 since both occur with probability t²/4. Clip the sample mean to the nuisance interval to get T̂. Its mean square error is bounded by [.102+.102²/2]/25000.

On science shots measure the two superpositions (A±B)/√2 on half, and (A±iB)/√2 on the rest with sign convention matching the disk. Record ±1 for these outcomes and zero elsewhere. This is a number-preserving logical measurement as in [1472 A](../phase-1472-capacitive-readout/FINAL-MEMO.md) at ideal visibility. It requires coherent processing beyond simple independent counts. Each score has mean t² z_j/2 and second moment S_split. Write W₀ for twice the vector of half-sample averages. Its mean is t²z and its total variance is ≤16 S_split/52000. Project W₀/T̂² onto the disk. Independence of the pilot conditional on categories removes the cross term, so the total worst risk is bounded by

    16 S_upper/(52000·.098⁴)
    + (2·.102/.098²)² (.102+.102²/2)/25000 + 10⁻¹².

Here S_upper is the sum with each Bernoulli factor individually increased from nominal by .002 times the number of occupied inputs in that rail. This encloses the whole nuisance box without fitting b or η.

## BP1553E · NUMERICAL · Finite separation and limits
[Exact arithmetic](experiments/local.txt) gives resolved risk ≤.052528 versus signal-only risk ≥.083734. Their minimax ratio in the unfavorable-to-favorable order exceeds 1.59. An initial scratch calculation undercounted the variance by four. The retained check uses the full factor 16 for two half-samples with a factor-two estimator. Both sides use the same mixed disk. The lower bound already grants an oracle and any collective decoding on the smaller algebra.

This is a restricted-algebra separation. Giving the comparison class the same split bit permits the very same strategy. No strict advantage is claimed over every receiver with that bit. Known source structure, stable port box, perfect decoder and a prepared reference are substantive assumptions. The result does not certify a naturally occurring reservoir, a strict quantum witness or hardware feasibility.

## Decision
Replace the engineered pattern label by correlations derived from an explicitly propagated continuum background, and test whether any gain survives imperfect coherent decoding and reference preparation costs. Priority and all four gates OPEN.
