# Exact bins, approximate laws and the role of negative mass

## Record check

13 December 2026. See the [precommitted task and subsequent checks](DESIGN.md), [search](bibliography/), [routes through 036-22](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [QM1](../phase-032-three-packets/MARGINALS.md), [SD1–2](../phase-033-single-shot/DUAL.md), [the dual budget](../phase-035-alphabet/ASSIGNMENT.md) and [EY1–3](../phase-036-early-request/STABILITY.md). Project and literature queries included absolute error, deficiency, dual negativity, clipping, total variation, common output mass and quantifier elimination. The issue reopened by approximate sampling is the distinction between a large deficit at a single point and the probability carried by such points. The error model, feasible interface and .08 retention are unchanged throughout.

## XMA1 · PROVED · A test in terms of signed measures

Work in finite dimension d. For a particular calibrated reader with $d^2$ linearly independent report effects $M_j$ let $D_j$ be their trace-one Hermitian duals, so $\mathrm{tr}(D_jM_l)=\delta_{jl}$. For one normalized target POVM A, including its specified dilution, define the signed conditional laws
$$
 r_j(B)=\mathrm{tr}(D_j A(B)),\qquad n_j=r_j^-(\Omega).
$$
They have mass one. Densities always exist relative to the scalar trace measure. On a finite partition $\mathcal B$, the negative mass of the binned signed law is $\sum_{B\in\mathcal B}[-r_j(B)]_+$. It can vanish while $n_j>0$. This criterion depends only on the two experiments. It is invariant under common unitary conjugation, report permutations and measurable invertible output relabelings.

Let e be the infimum over positive normalized decoders of the worst-state TV error for A with that reader. Then
$$
 \max_j n_j/\|D_j\|_1\ \le e\le\
 \left\|\sum_j n_j M_j\right\|_{\rm op}. \tag{1}
$$
For the lower bound, an error e' implies that the residual on every event has operator norm at most e'. Evaluate on $D_j$ and choose the negative set of $r_j$. The actual conditional probability must be nonnegative. Take the infimum. For the upper bound, replace each signed law by its positive part divided by $1+n_j$. Its half variation distance from the original is exactly $n_j$ by the disjoint positive and negative sets, the established single-row projection cost [XMP0](bibliography/). Sum the errors with the report probabilities of any state and take the largest eigenvalue. No optimality of this particular correction after averaging is assumed.

If $r_j(B)\ge0$ on every bin, preserve every bin probability by the same operation within each B. More precisely the positive part on B has mass $r_j(B)+r_j^-(B)$. Scale it down to $r_j(B)$, using zero for zero mass. The correction still costs exactly $n_j$ and removes no other trial. The two corrected marginal laws can be drawn independently given the report. In particular, a zero cost recovers the exact sign criterion of SD1. The maximum over the two axes commutes with the minimization over their separate decoders by this coupling. An extra requirement on their joint correlation would change the problem.

## XMA2 · PROVED · Uniform drift envelope

Use the same coordinate conventions as [EX1–2](../phase-036-early-request/PX.md) and [QN1–2](../phase-032-three-packets/NINE.md). Let A now denote the rounded nine-row *response*, with columns of its inverse represented by physical Hermitian duals $D_j$. The rounded response need only preserve trace. Write $A'$ for the true calibrated grouped response. With superscript t denoting transpose, put $L=(A'A^{-1})^t-I$. Its rows sum to zero. If their half one-norms are bounded by $\eta<1/2$, then the perturbed response is invertible by the convergent Neumann series. The scores for any fixed normalized target direction satisfy $g=(I+L)g'$, whence
$$
 \|g-g'\|_\infty\le\eta\,\mathrm{osc}(g')
 \le\frac{\eta}{1-2\eta}\,\mathrm{osc}(g).
$$
The first step follows by subtracting the midpoint of the score range from every entry. The second uses the triangle inequality on the range. The estimate is valid for signed scores of either sign.

Here the cost scale is $C=12.5$. With $w$ the packet amplitude row including any common spectral envelope, $G$ the true Gram and $B_j$ the coefficient matrix of $D_j$ in packet coordinates, write
$$
 \mu=wG^{-1}w^\dagger/3,\qquad
 g_j=11.5+w B_j w^\dagger/\mu .
$$
The actual signed density is $\mu g'_j/C$. Use $du$ on energy and $ds/(2\pi)$ on time, omitting the common Fourier normalization inside w. Null rows give zero. The oscillation is at most $3\max_{j,l}\|D_j-D_l\|_{\rm op}$. The [matrix checks](CERTIFICATE.md) give a lower envelope valid simultaneously for all allowed calibrations,
$$
 r'_j\ \ge\ .08\, w H_j w^\dagger,\qquad
 H_j=\widehat B_j+\frac{11.12}3\widehat G^{-1}. \tag{2}
$$
Hats denote the printed overlaps. The same inequality controls a pointwise sign, any finite bin and an integrated negative mass. These tests answer different questions.

## XMA3 · PROVED · Freezing a decoder

For the nominal calibrated response, suppose the positive parts of the signed densities have a common nonnegative subdensity of mass at least c. Write $m=\max_j n_j$. The corrected probability densities from XMA1, even when corrected bin by bin, have pairwise common mass at least $c-2m$. Indeed each is obtained from its own positive part by deleting mass at most m. For any two labels, the sum of the two deletions bounds the loss from the common subdensity, even if their supports differ.

Changing the report probabilities by TV at most $\delta$ then changes the output by at most $\delta(1-c+2m)$, capped by $\delta$. Subtract the common part of the two report distributions. Normalize the two residual parts and compare the resulting mixtures by averaging over all pairs of labels. This proves the required form of the [Dobrushin bound](bibliography/). It holds for a frozen nominal decoder with arbitrary drift within the ball, independent of whether drift is estimated. No information about drift reaches that decoder.

## XMA4 · PROVED · Refinement without an invertibility assumption

The optimization in [EY1](../phase-036-early-request/STABILITY.md) has converging finite bounds on this model. This is an existence algorithm. The numerical bracket in [the decision](FINAL-MEMO.md) comes from separate, much smaller certificates.

Take any finite partition as in EY3. For rational matrices in orthonormal coordinates, the predicate that the binned risk is at most b has the form
$$
 \exists S\quad\forall M'\ \text{in the raw ball}\quad
 \exists D_E,D_T\quad
 -bI\preceq\sum_{k\in J}\left[(D_a S M')_k-A_{ak}\right]\preceq bI
 \quad\text{for all axes a and subsets J}.
$$
Here A includes dilution. S is fixed with dedicated rejection, and D denotes stochastic kernels, not signed duals. A column convention is used for probability vectors. The raw TV constraint also uses all subsets and both order bounds. Each constraint is polynomial in real and imaginary parts by principal minors. All domains are compact. The minima and maximum are attained because the objectives are continuous on products of compact sets. For rational data, bisection is possible by real quantifier elimination [XMP2](bibliography/). No matrix inverse appears in this predicate.

For computable physical data, approximate the nominal POVM and both targets to within $\xi$ in uniform TV by rational POVMs. One can first mix with a small full-support uniform output and then round entries with the last effect completed by subtraction, since the strictly positive slack allows this. The finite LF4 sums, Gram normalization and finite integrals have constructive error bounds by [QN2](../phase-032-three-packets/NINE.md) and [ACS1](../phase-035-alphabet/SPECTRA.md), refining quadrature and arithmetic for larger windows. Fourier tails can be completed by normalization for one exterior cell, or integrated to increasing finite cutoffs with EY3 controlling the two remainders.

The raw balls with the same radius $\delta$ differ by at most $\xi$ in Hausdorff distance. A point of either ball lies within $\delta+\xi$ of the other center. Mix it toward that center by $\xi/(\delta+\xi)$ if necessary. This moves it at most $\xi$ and preserves positivity. The case of two zero tolerances is immediate. Contraction through both kernels and the triangle inequality show that the finite optimum changes by at most $2\xi$. For rational bisection interval $[l,u]$, the true full-line value therefore lies between
$$
 \max(0,l-2\xi)
 \quad\text{and}\quad
 u+2\xi+.08\max\{150h,\ 2b_T+75^2/R^2\}.
$$
Here $b_T$ is the maximum bounded time-cell width in s, h is the energy width in u and R the time cutoff. The estimate follows from EY3 and converges as $u-l,\xi,h,b_T,1/R$ tend to zero. Computation cost is not controlled. This does not turn resolution estimates into gate bandwidths.
