# Finite cost of universal deletion protection
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1945 C–D](../phase-1945-simultaneous-protection/LAW.md). Reopen 1945-3,4. Use a separable Hilbert space with full operator access. Work on the support of a nonprojection effect X with infinite rank in every spectral tail above 1−δ. Write λ=inf spectrum on that support, Δ=1−λ>0. Full calibration bounds the total deleted effect by eI, 0<e<1. Label count m excludes the original miss.

Normalize as in 1945. A design consists of E_j≥0 summing to I for j=1,…,m, with physical effects √X E_j √X. An attack consists of 0≤B_j≤E_j with T=ΣB_j and √X T √X≤eI. For each attack the supremum over normal inputs of deleted mass divided by original click mass is ‖T‖, since normalized vectors from ran √X are dense. Denote by R_m the infimum over designs of the supremum of this fraction over attacks. Uniform thinning always gives e. For m=1 the answer is min(1,e/λ), with division by zero interpreted as infinity: choose the spectral function min(1,e/X) and use X≥λI for the upper bound.

## AC1946A · PROVED · All-receiver lower bound
For m≥2 set h=1−Δ/m. Then

    R_m−e ≥ (Δ/m) min(e/h,1−e).

Choose a unit vector v in a bottom spectral band with X≤(λ+η)I there, 0<η<Δ. Thus I−X≥(Δ−η)|v⟩⟨v|. Some label E has a=⟨v,Ev⟩≥1/m. Its subeffect Y=|Ev⟩⟨Ev|/a≤E by Schwarz has norm c between a and one. Write b=‖√X Y √X‖. Then c−b≥(Δ−η)a by evaluating the rank-one expression. If b≥e delete only (e/b)Y on that label. The excess is e(c−b)/b with b≤1−(Δ−η)/m. If b<e mix the deletion Y with complete deletion, weighting Y by (1−e)/(1−b). The conjugated norm is at most e by convexity and the normalized norm exceeds e by (1−e)(c−b)/(1−b). Take η down to zero. This uses internal subeffects, not only scalar response losses.

## AC1946B · PROVED · Sharp low-budget curve
For every m≥2,

    R_m ≤ min(1,e/h).

Choose a reducing high subspace of infinite dimension with X≥1−η, leaving its complement as the low space. Use m−1 mutually orthogonal copies of the low space inside the high space. On the direct sum of the low space and its copies rotate the m coordinates by a scalar Fourier unitary. Each resulting label subspace has squared low fraction 1/m. Assign the leftover high space to the first label. Every label compression of X is at least (h−η) times the identity there, even if high copies do not reduce X, by the common high lower bound. Take E_j to be these orthogonal projections. Then T is block diagonal and

    e ≥ ‖√T X √T‖ ≥ (h−η) max_j ‖B_j‖ = (h−η)‖T‖,

by equality of the two product norms and compression to each block. Let η decrease to zero. For these projective normalized designs rank-one attacks on any unit vector of a block give the matching excess whenever the minimum compression approaches h. The lower bound in A agrees for e≤h/(1+h), in particular for e≤1/3. Thus in this range

    R_m=e/(1−Δ/m),     R_m−e=eΔ/(m−Δ).

For every fixed interior e the excess is of order 1/m. For e>h/(1+h) no claim of sharpness over general nonprojective designs follows.

## AC1946C · PROVED · When the infimum is attainable
For m≥2 and 0<e≤1/3 the exact value is attained iff the dimension of the eigenspace at one is at least (m−1) times the dimension of the eigenspace at λ. A missing eigenvalue counts as zero. This refinement of the design question was added after deriving the bounds.

For necessity take an actual bottom eigenvector v and η=0 in A. For each label of mass a≥1/m the second attack gives strict excess over the claimed optimum when b<e: indeed b>0 by injectivity, and 1−e≥e/h. In the first case equality requires a=1/m, b=h,c=1 and equality in the estimate for I−X. Applying this to every label shows all masses equal 1/m (none can exceed it). Thus E_j v lies in the unit eigenspace of E_j by ⟨v,(E_j−E_j²)v⟩=0, and E_j v−v/m lies in the top eigenspace of X by the equality for I−X. The maps √m E_j on the entire bottom eigenspace are isometries with orthogonal ranges because the other effects annihilate each unit eigenspace. Their direct sum embeds m copies, and the subspace of tuples with sum zero maps into the top eigenspace. This proves the dimension requirement.

For sufficiency first pair the bottom eigenspace with m−1 copies from the top and rotate as in B. If the top has infinite dimension, instead pair the entire complement of the top with copies inside it, finishing immediately. Otherwise the removed eigenspaces are finite and every remaining high tail is infinite. On the remaining space split the spectrum below h into countably many disjoint bands with lower bounds λ+δ_j>λ (the bottom eigenprojection has been removed). Reserve for each such band a mutually disjoint reducing supply of high directions with X≥h and X≥1−δ_j/(m−1), enough for m−1 copies. To see availability, split a tail above h into successive nonempty spectral shells tending to one, using absence of an infinite top eigenspace and infinite rank of every tail. Partition their indices into countably many infinite subsequences, discard initial shells below each required threshold and use their direct sums. Apply B separately on each low band and its supply. The compression is at least [(λ+δ_j)+(m−1)−δ_j]/m=h. Use the same m labels across these reducing blocks and assign unused reducing space to the first label. This realizes the bound. If λ=0 there is no bottom eigenvector on the support and attainment is automatic.

## AC1946D · PROVED · Continuum example and resource meaning
For X multiplication by t on L²(0,1), λ=0 and all upper tails have infinite rank. For e≤1/3 and tolerance ε>0 on the excess fraction with e+ε<1, the least label count is

    m_min = ceil(1+e/ε).

The necessary fixed-length record size for these m click labels is ceil(log₂ m) bits excluding the original miss. At e=1/5, excess at most 1/100 requires exactly 21 click labels (five bits). This optimizes uniform relative deletion across all normal states, not the state reconstruction error. The projectors may require arbitrarily complex coherent mode mixing. Label count alone does not price energy or bandwidth.

## AC1946E · NUMERICAL · Scope
[Script](checks/control.py), [output](experiments/control.txt). Rational checks cover both attacks and label rounding. The analytic proof supplies the infinite-dimensional guarantees. Exact unrestricted performance at larger budgets and implementability remain open.
