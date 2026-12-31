# CLOSED · A harmonic hierarchy for continuous fields, but a scalar alias

## Record check

[810 QTH1](../phase-810-quantum-threshold/FINAL-MEMO.md) retains one phase harmonic per clock step. [807 MVR2](../phase-807-moving-reference/FINAL-MEMO.md) balances pilot order. [779](../phase-779-local-pair-minimax/FINAL-MEMO.md) supplies the field and spatial comparisons. [586](../phase-586-bounded-phase-monitor/FINAL-MEMO.md) considers recurrence on a different parameter domain. [Search limits](bibliography/README.md), [check](checks/arc.py), [receipt](experiments/arc.txt). The fixed-length simulation and smooth edge inversion were added during analysis. Priority OPEN.

## HDR1 · PROVED · Resource model and thresholds

Use N time steps in the MVR1 setting with known block length m≥2. Each step has one classical query angle θ (a field difference or zero pilot), one unknown additive offset δ, and K independent copies of the PHT1 captured state at that same θ+δ. Copies are on disjoint packet channels, with independent losses and identical nonzero first-harmonic response. Thus the budget is KN four-electron preparations, including pilots, or 4KN incident electrons. A simultaneous target and pilot in separate channels is excluded. Such a pair would directly cancel δ and change the experiment. The construction requires independent preparations of a repeatable source, never copying an unknown quantum state.

To embed the copies take the direct sum of K one-particle spaces of the continuum slots in [778](../phase-778-drift-quotient/FINAL-MEMO.md), for example K parallel identical chiral channels with orthogonal channel labels. Antisymmetrize in fixed channel order. Even local observables commute and have product expectations on independent local preparations since moving an even monomial through another channel introduces no sign. Local hopping generators act by direct sum, preserving one-particle norm and slew caps but multiplying channel count and total coupler resources. One may use [805 CPF2–3](../phase-805-collective-phase-frontier/FINAL-MEMO.md) on each copy at fixed positive trace T. This is a conditional source and synchronization model. No device calibration or implementation of simultaneous identical phase pickup has been demonstrated.

For fixed K, β, T>0 and range h>0 the critical step cap for consistent recovery of the continuous Hölder field modulo rotation is

    d_K = πK/(K+1).

Below d_K consistency is possible for any m≥2. At and above d_K risk stays bounded away from zero even with arbitrary coherent storage between classical queries. For a single unrestricted angle the critical cap remains π/2 for every K. Angles and increments are in radians. These are worst-case thresholds for predetermined paths and private query schedules.

## HDR2 · PROVED · Impossibility and alias

The time-step density matrix has Fourier support in [−K,K] by tensor multiplication. The following obstruction needs only that support and dependence on θ+δ alone. Start each block at a fresh uniform angle. Choose independent increments uniform on the K+1 points

    −d_K + 2πj/(K+1),   j=0,...,K.

Their moments vanish at every nonzero integer frequency through K by the geometric sum. For each fixed transcript of a quantum instrument the unnormalized output is multilinear in the fresh input matrices, even if the classically chosen queries depend on earlier results. In its expansion the last nonzero frequency is killed by the immediately preceding increment, or by the initial angle if it is first. Thus all averaged outputs are independent of the field. Averaging is over admissible paths and gives a worst-case lower bound by testing any two separated fields. Prior quantum memory does not change the argument.

For the isolated angle take offsets independently uniform on {0,π} shifted at step j by jπ/2. Every step moves by circular distance π/2. Each offset law is invariant under adding π, independently at each time. Even adaptive choices between pilot and target therefore give identical averaged records at θ and θ+π, for any periodic source. More copies cannot resolve this ambiguity. Below π/2 use one copy and MVR2. A continuous field with short query edges has more structure than an unrestricted scalar.

## HDR3 · PROVED · Constructive separation of phase moments

Write g=cos d−cos d_K>0. Define a unit vector v indexed by j=1,...,K proportional to (−1)^(j−1) sin(jπ/(K+1)). With zero boundary values it satisfies (v_{j−1}+v_{j+1})/2=cos(d_K)v_j. Therefore the even trigonometric polynomial

    (cos x−cos d) |Σ_j v_j exp(i(j−1)x)|² = −g + Σ_{j=1}^K b_j cos(jx)

has the indicated constant term by multiplication. It is nonnegative for |x|≤d, and |b_j|≤4 by integrating the absolute product against uniform measure and using the unit normalization. For any empirical law of within-pair increments Δ,

    max_j |mean cos(jΔ)| ≥ g/(4K).

At K=2 and d=π/2 the polynomial is cos x(1−cos x). The sharp simultaneous floor is 1/3 since cos x−cos(2x)/2≥1/2 on the arc and mass 1/3 at zero with the rest equally at the endpoints attains it.

Use disjoint adjacent pairs inside blocks, at least N/6 pairs using complete blocks. For each pair privately randomize which step is target and which pilot. Divide each CPF3 complex score by its known mean amplitude, so its mean is exp(i(θ+δ)) and second moment 4/T. For harmonic j multiply the first j target scores by the conjugate product of the corresponding pilot scores. Its mean after randomization is exp(ijθ) cos(jΔ), second moment (4/T)^(2j). Using the same pairs for every j is essential. For n pairs assigned to one edge the complex vector average Y has mean y_j=r_j exp(ijθ), r_j real with magnitude at most one and ||y||≥g/(4K). Its total squared error in expectation is at most K(4/T)^(2K)/n. The signs and maximizing index need not be known. This explicit cost can be severe for weak signals.

## HDR4 · PROVED · Continuous reconstruction with no accumulated first-order bias

Set a=π/(16K). Use only edges with |θ|≤a, ensured by chord Hölder continuity if their lengths are at most h'=min(h,(2a/π)^(1/β)). For real x in [−2a,2a] form

    F(Y,x) = Σ_j Im(Y_j² exp(−2ijx))/(2j).

At y this vanishes at θ and its derivative in x is at most −cos(6Ka)||y||² throughout. The inequality uses |θ−x|≤3a. In particular no sign choice for r_j is required. Output the unique root when strictly decreasing with opposite endpoint signs and zero otherwise.

For completeness normalize y and Y by ||y|| in the proof only. On the compact set of normalized means the derivative is bounded away from zero and both endpoint margins are at least a cos(6Ka). Polynomial continuity gives a common neighborhood with both margins and derivative bound halved. Implicit differentiation there gives bounded first and second derivatives of the root in the real and imaginary coordinates (the only denominators are powers of the bounded-away-from-zero slope). Taylor expand its unit phasor at the mean. Outside that neighborhood the error is bounded by two and the subtracted linear term by a constant times the normalized deviation, both bounded there by a constant times squared deviation. The linear term has zero mean. Hence both absolute complex bias and squared chord risk are O_{K,T}(1/(ng²)).

Use independent groups on the anchor and bin edges of LPM2. The squared chord error of a product of independent unit estimates is at most twice the sum of their absolute complex biases by telescoping the product of their means against the true unit factors. With J=ceil(1/h') anchors and M a multiple of J rounding (Ng²)^(1/(2β+1)) upward, assign order N/J pairs per anchor edge and N/M per bin edge. As in LPM2 the resulting bound is a constant times

    min(1, (Ng²)^(−2β/(2β+1)) + 1/(Ng² h²)).

Here h'≥constant(K,β) h. Use a constant estimate when the displayed terms or rounding costs are large. The averaging assumes independent preparations conditional on a predetermined drift, with known common score scale. This proves sufficiency without a global phase lift, even for winding fields.

## HDR5 · PROVED · Sharp approach for fixed block length

For fixed m the last risk order also lower bounds the experiment up to constants depending on K,m,β,T. Near threshold let ε=d_K−d. In HDR2 shrink each increment by d/d_K while retaining the uniform initial phase. Each nonzero frequency through K now has moment of modulus ≤Kε by the unit exponential Lipschitz bound. On a block of length l≤m project the joint offset law onto the Fourier box [−K,K]^l, relative to normalized Haar measure. Its real density polynomial is 1 plus at most (2K+1)^m terms each of modulus ≤Kε by the last-frequency argument. Thus for sufficiently small ε it lies in [1/2,3/2]. Each partial derivative is O_{K,m}(ε). This artificial law need not obey the step cap. It simulates the admissible prior exactly on all allowed transcripts by multilinearity as in HDR2.

Even give the receiver the exact shifted angle at each step under this artificial law. It can prepare the requisite states and run its quantum strategy internally. For fixed revealed history the next angle has the corresponding conditional density translated by the chosen query, evaluated at past offsets obtained by subtracting the earlier queries. Prefix densities inherit the bounds by integration. Hence the gradient of its log density in any smooth field parameter is O_{K,m}(εD) when each query gradient has norm ≤D. Indeed differentiate the log ratio of two prefix densities at fixed history, each with at most m translated arguments. Auxiliary decisions of the simulator have parameter-independent kernels conditional on that history. Centered increments give total trace Fisher O_{K,m}(Nε²D²). Apply [808 LRF4](../phase-808-long-reference/FINAL-MEMO.md) and use g comparable to ε for fixed K. Away from threshold reveal the offsets instead. Each fresh copy has a smooth phase-rotation purification with generator norm at most one (rotate one code rail), hence squared derivative at most D². For K copies choose phases with derivative orthogonal to the purification at the parameter point by subtracting the mean generator. Under a classical query controlled by previous labels, append that purification in each branch. Derivative cross terms vanish by orthogonality and the added squared norm summed over parameters is ≤KD². Parameter-independent instrument dilations preserve the norm. Final Fisher trace is bounded by four times this total by differentiating measurement probabilities and Cauchy–Schwarz. This supplies the ordinary N lower rate.

The receipt checks the K=2 margin on a grid, root multiplicities and terminal frequencies. The proof supplies the continuous bounds. At matched incident particle count a single-harmonic protocol with separate clock steps still fails at π/2, whereas two synchronized copies succeed on the field there. This compares models with different synchronization resources. No claim of a benefit from entanglement follows. Next price unequal offsets across parallel channels and test whether a shared phase can be verified rather than assumed.
