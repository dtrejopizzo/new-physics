# CLOSED · A finite orbit bound without a spectral cutoff

## Record check

[1074 QMR2](../phase-1074-qubit-resolvent/FINAL-MEMO.md) bounds an individual restricted dyadic band. [1075](../phase-1075-coherent-scale-obstruction/FINAL-MEMO.md) disproves uniform normalized transfer and [1076](../phase-1076-bounded-modular-access/FINAL-MEMO.md) prices that example. [951](../phase-951-modular-secant-recovery/FINAL-MEMO.md) averages recovery maps. Here we vary the input observable and bound actual projection loss. [Search](bibliography/) incomplete. [Checks](checks/) are finite controls.

## MOL1 · PROVED · Finite orbit control

Take any unital von Neumann inclusion with faithful normal state as in QMR2, including type III. Fix real t, let ε=sup d(s), C=C(t) from QMR2, and h=log 2. Put

    B=A^(it)V−VD^(it),   f(u)=||B D^(iu) ξ||².

For ξ=XΩ with X self-adjoint in N, let q(u) be the squared real GNS distance of A^(it)V D^(iu)ξ to the accessible real space. Then q≤f since restricted time preserves that space. The varied observable σ_u^N(X) has the same operator norm. On EVERY interval I of length L>0,

    ∫_I f(u) du ≤ 8π C² ε² (L + 1/h) ||ξ||².

Proof. QMR2 gives ||B E_j||≤Cε on each half-open log band of width h. Center I at b and take a=min(h/2,1/L). Use weight w(u)=sinc²(a(u−b)), sinc x=sin(x)/x with value one at zero. On I this is ≥1/2 by the Taylor lower bound. Its integral is π/a and its Fourier transform vanishes for absolute angular frequency ≥2a by convolution of two interval indicators (including zero value at the endpoints of support).

Split ξ by even and odd band indices. Within either parity the weighted integrated cross terms vanish. Indeed different bands there are separated by at least h. Approximate the spectral evolution in each of two bands by finite sums at frequencies inside that band, using partitions of vanishing mesh. For every u the vectors converge in norm by the spectral theorem, and the integrands are dominated by a constant times w. Each finite cross term vanishes by Fourier support. Sum over finitely many bands then pass to the norm limit with the same domination. The squared norm of the sum of the two parities costs a factor two. Thus ∫ w f ≤ 2π C² ε² ||ξ||²/a. The bound follows from 1/a≤L+2/h. No pure point spectrum or averaging limit is required.

For a contraction, the fraction of I with distance ≥b₀>0 is at most 8π C² ε² (1+1/(hL))/b₀². In particular every connected interval entirely above threshold has length at most 8π C² ε²/[h(b₀²−8π C² ε²)] when the denominator is positive. These are modular parameters, not detector times or probabilities without an explicit randomization.

## MOL2 · PROVED · Uniform upgrade and a spectral price

For fixed t let Q be the supremum of q(0) over self-adjoint contractions. Let W be the supremum over the same probes and |u|≤1 of |q(0)−q(u)|. Then

    W ≤ Q ≤ W + 8π C² ε² (1+1/(2h)).

Indeed the probe class is invariant and losses are nonnegative. Average the difference on [−1,1] and apply MOL1. Thus along arbitrary inclusions with ε tending to zero, uniform bounded stability is equivalent to vanishing unit-interval oscillation of the loss. This is a diagnostic, not an independent proof that oscillation vanishes. If the loss form is invariant under restricted time, Q is O(ε²). A sufficient symmetry is an ambient state-preserving automorphism for each u extending σ_u^N. Its GNS unitary preserves the accessible real space and commutes with ambient modular evolution by intertwining the Tomita graph.

There is also a necessary spectral cost independent of the 1075 architecture. For a contraction with distance ≥b₀ at zero and Cε>0, every union of m dyadic bands with m≤(b₀/(2Cε))² leaves at least b₀²/16 of the squared GNS norm outside. This follows from QMR2 by Cauchy–Schwarz and the triangle inequality. In particular put m=floor((b₀/(2Cε))²). For m≥1 the symmetric interval [−floor(m/2)h,floor(m/2)h) occupies at most m bands. The absolute first moment of log D in ξ is at least floor(m/2) h b₀²/16. The negative tail matters because ||D^(1/2)ξ||²=||X*Ω||²≤1 already bounds the positive log moment by one. This cost is modular, with no assumed conversion to energy. A uniform first absolute moment bound therefore rules out fixed leakage.

## MOL3 · PROVED · Sharp order for contractions

Use two matrix blocks with common M₂, densities proportional jointly to diag(1,1+z) and diag(1,1−z), 0<z≤1/2. The restricted state is tracial, hence the orbit is constant. For the common Pauli X the two evolved upper entries are (1±z)^(-it). Real projection uses weights p=(2+z)/4 and 1−p, so

    q(u)=p(1−p) |(1+z)^(-it)−(1−z)^(-it)|².

This divided by z² tends to t² for fixed nonzero t by differentiability. Meanwhile ε≤2z. In each matrix entry and reference transition the two scalar polarizers have form (sr−1)/(sr+1) where r is a ratio of density entries. Their difference is at most half the difference in log r by differentiation, hence at most 2z by integrating 1/x over [1−z,1+z]. Choosing the first block output as common approximation bounds the off-block norm by that difference, uniformly over ratios. Thus even bounded observables preclude a universal o(ε²) mean squared estimate.

## Next decision

Can a contraction concentrate a fixed loss into a vanishing part of its modular orbit despite the state normalization and required negative log moment? Test arbitrary spectral multiplicities and the distinction between bounded observables and scores from bounded labels. Priority OPEN.

## MOL4 · PROVED · Pointwise transfer for bounded Bayesian targets

Post-design consequence of the spectral price using [824 BRS1](../phase-824-bayes-restriction/FINAL-MEMO.md). Let X be the separate restricted optimal quadratic score of a real label in [−1,1] with faithful prior mean. At every u,

    √q(u) ≤ ||B D^(iu) XΩ|| ≤ (2+4/√3) C(t) ε.

Indeed the first moment functional b satisfies −w≤b≤w. On the restricted GNS space the form b(Y*Z) is represented by a commutant self-adjoint contraction H. The diagonal inequality bounds the Hermitian form on the dense GNS vectors, and moving left multiplication across the form gives commutation. Put η=HΩ. By the score equation ξ=XΩ is the real orthogonal projection of η onto the Tomita fixed space. It satisfies ξ=2(1+D)^(-1)η.

For detail let S=J D^(1/2) be the closed restricted Tomita operator. The commutant vector obeys S*η=η by testing the defining adjoint relation on the algebra core, hence Jη=D^(-1/2)η. Thus ζ=2(1+D)^(-1)η belongs to Dom D and Sζ=ζ by JDJ=D inverse. For any S-fixed x, Re⟨x,Dζ⟩=Re⟨Sx,Sζ⟩=Re⟨x,ζ⟩, proving the projection formula.

On j≥0 use ||E_j ξ||≤2·2^(−j)||E_j η||. On j<0 use ||E_j ξ||≤2·2^(j/2)||E_j D^(-1/2)η||. By Cauchy–Schwarz the sums are bounded by 4/√3 and 2 respectively since both input norms are ≤1. QMR2 applies by absolute summation uniformly along the orbit.

For sharp order in MOL3 choose first moment b with block density Pauli X divided by eight in each block. Both signs are dominated by the ambient density (minimum eigenvalue at least 1/8), giving positive subnormalized states (w±b)/2 with labels ±1. The restricted score is Pauli X divided by two, preserving the lower order. This settles the pointwise question for bounded-label optimal scores, including type III. It does not bound arbitrary contractions or full shared-record risk.
