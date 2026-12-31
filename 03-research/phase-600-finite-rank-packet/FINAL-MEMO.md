# CLOSED · Exact delay count for unknown finite-rank band states

## Record check

[599-1](../phase-599-phase-information-loop/FINAL-MEMO.md) reopens for copies of one unknown state. [493](../phase-493-single-delay-phase/FINAL-MEMO.md) studies a phase family and [503](../phase-503-delay-complexity/FINAL-MEMO.md) a cardinal span and concentration. [Search limits](bibliography/README.md). Treat band sampling, finite Gram completion and phase retrieval as prior techniques. The rank threshold, calibration and stress cases require a full priority audit. No novelty claim.

## FRP1 · PROVED · Exactly r positive lags in the slice experiment

Let the one-electron envelope have known angular-frequency interval I of width W>0 lying above a sharp filled sea. Use the unitary Fourier transform and Lebesgue measure. The unknown density operator on L²(I) has rank at most r≥1. This allows arbitrary unknown eigenpackets in an infinite-dimensional band. The data are the time diagonal and the complex slices K(t,t−d) at selected positive delays, each on any known nonempty open time interval. Count distinct positive delays, with diagonal free, no energy readout. These are exact probability densities, not samples available at infinite precision on a single electron.

The minimum number guaranteeing injectivity on this class is **r**. A fixed sufficient choice is d=h,2h,…,rh with 0<h≤2π/W. If both times must lie inside the aperture of duration T choose rh<T. No lower hardware resolution limit is assumed.

Write K(t,s)=f(t)*f(s) with f a column of k independent band functions including eigenvalue square roots (use conjugate eigenfunctions and the reflected band if needed). All components extend to entire functions by compact spectral support and Cauchy–Schwarz. The slices are real analytic by conjugate reflection, so almost everywhere equality on the observed intervals implies equality on the whole real line. This is a uniqueness step only.

For every real t₀ the lattice values f(t₀+nh), n in Z, span C^k. A linear combination vanishing on this lattice has all Fourier series coefficients zero after absorbing the t₀ phase and extending its spectrum by zero to an interval of width 2π/h. Completeness of those exponentials implies it vanishes identically. In particular these samples determine each component.

We need consecutive samples to span. For j columns f(t),…,f(t+(j−1)h) the rank equals its maximum off a discrete exceptional set, by a nonzero analytic minor. Starting at rank one, if the generic rank does not increase on adjoining a column while still below k, then the original and once-shifted spans coincide generically: both have the same dimension as their union. Choose t₀ avoiding every integer translate of the exceptional sets. All successive spans then coincide on the two-sided lattice, contradicting the preceding paragraph. Thus almost every t₀ works simultaneously for every length-k window. This argument also applies to any competing state.

For two candidates choose such a common t₀. Length-r Gram blocks give the rank k for both. Match their first k columns by a single unitary. Each next vector is uniquely specified by its inner products with the previous k basis vectors, using the kth positive lag as well. Iterate forwards and backwards, using Hermitian symmetry. Fourier sampling now identifies both entire vector functions up to that same unitary, hence the same density. The measured lattice is a proof device, not an assumption of pointwise access outside the aperture.

For necessity take any m<r distinct positive delays d_j. Choose a nonzero real time envelope g with smooth compact Fourier support near zero, then modulate it into I, writing the result as u. Put

    P(x)=x ∏_j (x²−d_j²),    D(t,s)=i P(t−s) u(t) conjugate(u(s)).

This Hermitian kernel vanishes on every measured slice. The functions t^j u(t), j=0,…,2m+1, are independent and remain in band by Fourier differentiation. In that basis of synthesis vectors the coefficient matrix is i times a real skew matrix, invertible because reversing columns makes it triangular with nonzero binomial diagonal from the leading power. Conjugation pairs its eigenvalues with their negatives. Inertia is unchanged on the range by invertible congruence (express the independent columns in an orthonormal basis). Thus D has m+1 positive and m+1 negative eigenvalues. Trace is zero by the diagonal, equivalently by integrating the finite expansion. Its positive and negative parts divided by their common trace are distinct admissible states with identical data. This lower bound applies to the slice model, not to arbitrary joint instruments or additional energy data. See the [finite checks](checks/packet.py) and [receipt](experiments/packet.txt).

## FRP2 · CONDITIONAL · One fixed passive receiver and a retained bit

Split the input coherently into a direct time port and r delayed interferometers of positive known weights summing with the direct weight to one. In each interferometer split again equally for quadratures 0 and π/2, then use equal short and delayed paths and a balanced final splitter. Conditional on the selected bank and quadrature, the two port densities are

    [K(t,t)+K(t−d,t−d) ± 2 Re(exp(iφ) K(t,t−d))]/4

with the choice of Fourier sign absorbed in φ. This follows by applying the two shifted amplitudes to each eigenpacket and summing. All ports and time bins are jointly read on disjoint output rails. Time restriction retains no-click probability. The ideal network has 1+4r resolved ports and no injected coherent reference. Stationary splitters and delays commute with the filled-sea energy projection. As in [594](../phase-594-chiral-fringe-network/FINAL-MEMO.md) assume a positive-energy excess detector, with the time POVM applied to that sector. This band selection followed by gating is not a bare local finite-temperature counter.

At the very same ports, discarding the splitter sign removes every cross term. Distinct packets formed by modulating a narrower envelope to disjoint bands then have identical remaining records. Retaining the sign makes the phase data accessible. This is a comparison with coarse-graining the same receiver. It is not an advantage over all possible receivers with matched port count.

An unknown shared quadrature offset β rotates all recovered slices. A parallel zero-delay copy of the four-port cell recovers exp(iβ) from its complex contrast divided by the time diagonal wherever nonzero, in exact data. This costs four more ports and positive input weight. In contrast, unknown per-lag offsets proportional to delay can absorb a carrier shift exactly: multiplying a packet by exp(iωt) multiplies each slice by exp(iωd) and preserves the diagonal. An interior-supported packet and a small shift give an explicit nuisance ambiguity.

## FRP3 · NO-GO · Even an energy marginal need not rescue an aliased grid

For W>2Ω, Ω=2π/h, choose a unit narrow-band envelope u with its band and the translates by Ω and 2Ω disjoint inside I. Put z=exp(iΩt), choosing the direction of translation to fit the band. The pure alternatives

    u(t)(1 ± i z + z²)/√3

have identical energy densities by disjointness and identical time densities because the polynomial is z times (2 cos(Ωt) ± i). All integer-h slices agree since z is periodic. Their squared overlap is 1/9 by orthogonality. These are genuine Pauli partners even with arbitrarily many delays on this coarse grid. This sufficient failure regime does not claim a sharp threshold with energy data.

## FRP4 · NO-GO · Identification alone gives no uniform finite-shot precision

Fix a bounded aperture and the calibrated passive receiver. Take orthogonal unit packets u,v with disjoint smooth spectral supports inside I. For 0<p<1 consider

    ψ_θ(t)=√(1−p) u(t) + exp(iθ) √p v(t−L).

All states share an energy density. Even on the whole line every fixed shifted product between u and v(·−L) vanishes in L¹ norm as L grows: approximate both in L² by compactly supported functions and apply Cauchy–Schwarz to the two errors. Thus any fixed finite slice bank loses the phase uniformly in total variation, including its no-click bin. At p=1/2 the states at 0 and π are orthogonal. For any fixed N the product law distance is at most N times the single-copy distance by telescoping. Consequently worst expected trace distance (half trace norm) is at least 1/2 for any estimator on this class: integrate the triangle inequality on the common part of the two laws and let L grow. For fixed smaller p the lower bound is √(p(1−p)). This does not address classes with an independently bounded time moment.

There is also local collapse. Write the accepted amplitude as a+exp(iθ)b_L on the direct sum of port time spaces, with b_L the weighted delayed component. Its squared norm tends to zero on the bounded aperture. Click Fisher information is at most 4‖b_L‖² by the derivative of squared modulus. No-click adds at most 4‖a+exp(iθ)b_L‖²‖b_L‖² divided by the no-click probability, whose limit is at least p. Thus accessible Fisher tends to zero while the pure input tangent has squared orthogonal norm p(1−p), giving pure-state Fisher 4p(1−p). No shot budget including 100000 yields a uniform positive fraction without additional restrictions.

## OPEN

Under a measured localization or conditioning promise, derive quantitative stability and calibrated minimax rates at fixed counter cost. Determine which part survives interleaved thermal sea and interacting counter statistics without a preceding ideal excess filter.
