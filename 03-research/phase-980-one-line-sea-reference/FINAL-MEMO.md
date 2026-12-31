# CLOSED · A reference inside one sea

## Record check

[979](../phase-979-real-counter-exchange/) excludes a single plane and supplies an independent line. [978](../phase-978-coherence-information-floor/) rules out a uniform real single-count floor for a particular source. Here every trial uses the same physical line and two real capture rows. [Design](DESIGN.md), [bibliography](bibliography/). The two-particle restriction in the converse and the polynomial rate exponent were obtained during analysis.

## OSR1 · PROVED · Finite menus have exact ambiguities

Take the sharp negative-frequency sea and an independent arbitrary number-conserving excitation state on band [1,3] with the other positive modes empty. Use the ordered real pulses a,b of [977](../phase-977-shrinking-phase-budget/), and target z=Im H_ab in the notation of RCE1. For any fixed finite menu of real row pairs on the unit aperture there are two such sources supported on sectors 0,1,2 giving identical joint count laws throughout the menu and different z. Thus no amount of adaptive repetition from this fixed menu gives uniform consistency. The pair of sources can depend on the menu.

Let E be the real span of all rows and a,b, with real orthonormal basis beginning with a,b. Its complexification of dimension m has linearly independent restrictions in frequency to [1,3], by entire continuation of compact time functions. Choose m smooth compact-band source modes with invertible overlap matrix T by density and orthonormalization. Denote the source one-body matrix by C and its two-body matrix on the exterior square by B (ordered wedge basis, diagonal entries joint occupations). In sectors at most two, B is exactly the two-particle block. H=T C T* and the projected excitation pair matrix is U=(∧²T)B(∧²T)*. These relations follow by expanding the projected annihilators, since all other positive modes are empty.

For the full field the pair matrix on E is

    ∧²A + L_A(H) + U,    L_A(H) = ∧²(A+H) − ∧²A − ∧²H,

where A is the sea compression. Indeed each entry is the expansion of a normally ordered four-field moment. The two crossed contractions and two direct contractions give precisely the linear term, with no factorization of B. Set δH_ab=i and δH_ba=−i with other entries zero. Invert the two congruences to prescribe δC and δB giving δU=−L_A(δH). Start with a strictly positive density on the direct sum of the three sectors. Change the two-particle block by tδB, the one-particle block by t times δC minus t times the one-body reduction of δB (reduction defined by testing each creation-annihilation product), and the vacuum mass to preserve trace. For small real t all blocks remain positive. Every real row sees zero single-count change and the entire pair matrix stays fixed. Singles and coincidence specify the binary pair law, also for physical attenuated rows completed by independent vacuum modes since normally ordered moments ignore the vacuum. Thus the transcript is unchanged but z moves by t. This includes any fixed finite bank, not an infinite randomized menu or three simultaneous counts.

## OSR2 · PROVED · Mirror probes with bounded curvature

On [0,1] let n≥1 and

    p_n(x) = (d/dx)^n [x^(n+2)(1−x)^(n+2)] / (n+2)! .

Extend by zero. Both endpoint values and first derivatives vanish. The second derivative on the interval is the shifted Legendre polynomial P_(n+2)(1−2x) by Rodrigues, bounded by one (e.g. the integral average of (cos θ+i sin θ cos φ)^(n+2) over φ in [0,π] at argument cos θ, obtained by expanding the Legendre generating function). Thus the value and first derivative are also bounded by one. Integration by parts kills moments of degrees below n.

Use u(t)=p_n(−2t) on the left half and v(t)=p_n(2t) on the right. The band-projection norms of each are at most δ_n=2^n/n! by exponential Taylor remainder on |ωt|≤3/2 and the unitary Fourier normalization. Yet the sea compression between them is i s_n with

    s_n = (1/(4π)) ∫₀^∞ F_n(l)² dl,   F_n(l)=∫₀¹ exp(−lx)p_n(x) dx.

This uses the RCE1 kernel and the Laplace integral of 1/(x+y); absolute integrability follows from endpoint vanishing. Integration by parts gives F_n(l)=l^n/(n+2)! times the integral of exp(−lx)x^(n+2)(1−x)^(n+2) on [0,1]. For l>0 it is at least

    l^(−3) [1−(n+2)(n+3)/l].

Indeed extend the factor (1−x)^(n+2) by zero past one and bound below by 1−(n+2)x, then integrate the two gamma moments. Hence with L=2(n+2)(n+3),

    s_n ≥ 1/(80π L^5).

The polynomial lower bound amid factorial band leakage is the essential separation. No finite probe is exactly band blind.

## OSR3 · PROVED · Uniform reconstruction for arbitrary excitation number

For signs e,f=±1 take rows κ(a+e u), κ(b+f v) with a common fixed small κ>0. Use two separate initially empty dots, real signed couplings and calibrated known efficiency η>0. On each sign pair take equal signal and blank samples. The rows are disjoint. Their unscaled values and first two weak derivatives have common bounds independent of n by OSR2. For each row w put c=w/(1−∫_t^(1/2) w²)^(1/2). For small κ the denominator is ≥1/2 and c,c',c'' are uniformly O(κ) by differentiation. Thus drive c+τc' and its derivative meet any fixed positive amplitude and slew limits for fixed response τ, with zero drive at endpoints. This uses signed real control with arbitrary precision and no hard spectral cutoff. The detector sensitivity is assumed independent of n.

Let J_ef be the signal minus blank coincidence probability divided by η²κ⁴. Form the signed average Σ ef J_ef/4. Then

    Σ ef J_ef/4 = −2 s_n z + O(δ_n)

uniformly over the entire source class. To see this, set x=a+e u, y=b+f v. The blank cancels the sea determinant. The remaining direct terms are A_xx H_yy and A_yy H_xx. In each the coefficient of ef contains at least one probe in H. The crossed term −2 Re(A_xy conjugate(H_xy)) contributes −2 s_n z from A_uv H_ab with the stated conjugation. Every other mixed-sign contribution contains a probe in H. Finally the excitation-only four-field term has a probe in every surviving monomial. Each such field on the active band has CAR norm at most δ_n, all other individual fields are bounded by one, and the number of terms is fixed. This argument requires no Wick property of the injected electrons and no bound on their number.

Divide the negative signed average by 2s_n. For N independent trials with equal allocation to the eight groups up to rounding, bounded Bernoulli variance gives uniform expected absolute error

    O((n+3)^10 (N^(−1/2) + 2^n/n!)).

Taking n=ceil(log N/log log N) for large N makes the second term inside parentheses N^(−1+o(1)) by the factorial bound. Thus one line and two real counts suffice for error O(N^(−1/2)(log N/log log N)^10). This is an upper bound, not an optimal logarithmic penalty. For each budget there are still only four signal settings. Their shapes must evolve for this construction. OSR1 places no uniform lower bound on the size of their ambiguity as n changes.

## OSR4 · PROVED · Exponent and boundaries

A lower bound Ω(N^(−1/2)) already follows by taking an interior mixture of two positive-band orbitals with distinct z (existence by dense aperture restrictions as in [976](../phase-976-local-coherence-rank/)). Even observing the component labels on each trial cannot distinguish mixing probabilities 1/2±c/√N with vanishing error for small fixed c: the single Bernoulli affinity is √(1−4c²/N), the product affinity stays bounded below, and total variation is bounded above by the square root of one minus squared affinity by Cauchy–Schwarz. The target gap is proportional to N^(−1/2), giving the lower bound by integrating against the common part. Thus the optimal polynomial error exponent is exactly 1/2.

The result relies on the sharp filled sea with unrestricted negative-frequency support, ideal calibrated pulse shapes and fixed band support for all excess particles. Blank subtraction cancels the sea-only determinant but does not estimate the denominator. Independent systematic errors can be amplified by up to the polynomial inverse-reference factor in the bound. No finite advantage at 100000 shots is inferred. Next test a physical ultraviolet roll-off or a finite precision budget and decide whether the logarithmic loss is necessary. Priority and proof audit remain pending.

## OSR5 · PROVED · Post-design blank calibration

The denominator need not be supplied numerically by an oracle. For x,y as in OSR3 the real aperture rows give sea diagonals ||x||²/2 and ||y||²/2 and cross entry i S_ef. Since |p_n|≤x²/2≤1/2 on the unit interval and a,b have positive overlap through the sea kernel, one may ensure uniform sign by replacing u,v everywhere in OSR3 with γu,γv for γ=1/32. Indeed the change from A_ab is bounded by 2γ+γ² using contraction, so S_ef≥7/66−2γ−γ²>1/32. The signed coefficient is now γ²s_n.

The scaled blank coincidence gives ||x||²||y||²/4−S_ef². Subtract its empirical estimate from the known first term, clip below at (1/32)² and take the positive square root. This Lipschitz map gives expected absolute error O(N^(−1/2)) per setting. Take the ef coefficient and clip below at γ²/(80π L^5). The result estimates γ²s_n with the same absolute error order. Divide the signed negative signal contrast by twice this estimate. Subtracting the true target before division bounds the numerator error by the earlier error plus twice |z| times the denominator coefficient error. Since |z|≤1 and clipping guarantees a deterministic lower bound, the OSR3 rate survives with the same eight groups and no sample splitting. The gain and row norms remain calibrated inputs. This costs potentially large constants.

## OSR6 · NUMERICAL · Independent integration check

The [script](checks/probes.py) and [receipt](experiments/probes.txt) check n=1 through 12. On the triangle y≤x put y=xt and integrate x first. The monomial pair with powers k,j contributes (h_j+h_k)/(k+j+1) on the square, with h_j the integral of t^j/(1+t) from zero to one. The first check incorrectly expected the log 2 coefficient to cancel and failed at n=1. Retain h_0=log 2 and use h_j=1/j−h_(j−1). The first 60 terms of twice the atanh series at 1/3 underestimate log 2 by at most 3/3^121 by geometric summation. Rational lower bounds confirm OSR2 in this finite range only.
