# CLOSED · Spectral leakage consumes a fraction of the information budget

## Record check

[1034](../phase-1034-duration-transport-law/FINAL-MEMO.md) route 1034-1 reopens with exact compact support. Use [1033 ATF1–4](../phase-1033-absolute-transport-frontier/FINAL-MEMO.md) for the uniform transport bounds and [1025 RAF1–2](../phase-1025-rms-aperture-frontier/FINAL-MEMO.md) for the interval transform. [Design](DESIGN.md), [search](bibliography/), [checks](checks/leakage.py), [receipt](experiments/leakage.txt). The joint scaling and the frequency split were selected during analysis. No priority claim.

## CSL1 · PROVED · Sharp compact-pulse leakage exponent

Use unitary Fourier transforms. For a unit pulse supported on the centered interval of length one write M for the mean absolute frequency and ε for negative frequency probability. Exact ε=0 is impossible since the Fourier transform extends to an entire function by compact support. As ε tends to zero the minimum cost in the infimum sense for leakage at most ε is

    M_min ∼ (2/π) log(1/ε).

Here are details of the first-moment converse. Let T restrict a whole-line time function to that interval and map it unitarily into the log-ratio chart of RAF1, orienting the Fourier variable s so negative frequency probability on the restricted pulse is the integral of 1/(1+exp(2πs)) against its chart power. For any whole-line H¹ input u the derivative calculation there gives ||(Tu)'||≤||u'||/4+||u||/2. No endpoint trace is needed as the chart sends endpoints to infinity. T is an L² contraction.

For r>0 the squared bound is the form of the input Fourier multiplier B=(1+r)ξ²/16+(1+1/r)/4, while the output squared derivative has multiplier A=s². For t>0 minimize ||u−v||²+⟨v,Bv⟩/t pointwise to obtain the form of B/(t+B). Taking Tv as output trial bounds the analogous A expression on Tu by that minimum. Integrate with dt/(π√t), using ∫ x/(t+x) dt/(π√t)=√x over the positive half-line. Thus for unit u with first moment M,

    ∫ |s| |Fourier(Tu)|² ds ≤ √(1+r) M/4 + √(1+1/r)/2.

For compact unit input Jensen bounds leakage below by half the exponential of −2π times the left side. Take r tending slowly to zero, for instance 1/log(1/ε), to get the converse. The upper construction is the chart Gaussian of RAF2 with R=log(1/ε), variance R^(−1/2) in chart position and 2πS=R+R^(4/5). It is supported in the interval after inverse chart and zero extension. Leakage is ≤exp(−2πS+π²√R/2) and the RMS frequency is ≤(2/π)R(1+o(1)), hence also bounds M.

## CSL2 · PROVED · Compact-source frontier

Use the signed ATF experiment at fixed positive temperature and fixed η>0, either transport price, q∼1/L, a=e/(2cq). Require the normalized outgoing memory column g to be supported in time on the centered interval of length H. Its negative frequency mass is at most ε. Write

    τ=aH → ∞,    τ=o(L),    log(1/ε)/τ → β≥0.

For β<π/2 the optimal information divided by J₀,₂ of DTL1 converges to 1−2β/π. For β>π/2 eventually no admissible preparation exists, also for an infinite ratio. At equality any feasible sequence has vanishing normalized information. The result is for the single-mode RMS-priced detector, or the entire aperture at D infinite. Source time support is imposed on the column, not on an arbitrary factorization of the unitary.

Rescale to unit time support, writing u(y)=g(y/H)/√H in frequency. By DTL2 its mean absolute frequency is O(τ), and the moment inside |y|≤H/L² is ≤(1+o(1))τ. Put B₀=exp(√(τL)). Cut u to |y|≤B₀. The discarded norm is O(√(τ/B₀)), exponentially smaller than exp(−Cτ) for every fixed C. The inverse transform of the retained part, restricted again to unit time, thus has norm 1−o(1) and negative spectral norm at most √ε+O(√(τ/B₀)). Apply the CSL1 interpolation inequality to the retained part BEFORE time restriction and Jensen to its normalized chart output. It follows that the retained first moment is at least (2β/π−o(1))τ for finite β (use r=τ^(−1/2)); for infinite β use any fixed smaller exponent. This reserves the cost inside the low-frequency region without assuming frequency truncation preserves time support.

Since log B₀=o(L) and log H=L+O(log L), the low range contributes only o(√(eL)) to ATF3's constant amplitude. Indeed below a use the norm bound and from a to B₀/H use weighted Cauchy–Schwarz with log length o(L). Above 1/L² up to one the log length is O(log L). Between B₀/H and 1/L² the rescaled moment left is at most (1−2β/π+o(1))τ. The ATF3 refined amplitude and covariance bounds give the stated converse just as in DTL2. This argument uses a common leakage constraint on the column even for preparations that redistribute other orbitals.

## CSL3 · PROVED · Exact time support construction

Fix ρ>0 and b>β with ρ+2b/π<1. Use a unit chart Gaussian core as in CSL1 at R=bτ. Its first moment is ≤(2b/π+o(1))τ and its negative mass ≤exp(−bτ). Add to it in scaled frequency the tail

    w(y)=√(τρ/(2L)) χ(|y|)/|y|,

where χ is a smooth step product supported between 2B₀ and H/(2L²), one between 4B₀ and H/(4L²), with derivative bounded by a constant divided by its argument. Both signs are used. Its squared norm is O(τ/(LB₀)), first absolute moment (ρ+o(1))τ and integral (1+o(1))√(2τρL). These follow by integrating the first and second cutoff powers with logarithmic measure.

To enforce support multiply the inverse tail transform by a fixed smooth time bump supported inside the unit interval and equal to one near zero. This convolves w with a Schwartz kernel of integral one, preserving the integral and not increasing the norm for a bump bounded by one. The change has negligible weighted norm: for shift z the L² norm weighted by √|y| of the translated difference is bounded by

    |z| ( ||√|y| w'||₂ + √|z| ||w'||₂ )

by integrating the derivative along the shift. The two derivative norms are O(√(τ/L)/B₀) and O(√(τ/L)/B₀^(3/2)). Integrate against the absolute kernel. The weighted cross term with the core is o(τ) since the core moment above B₀ is O(τ²/B₀) by its RMS bound. The norm of the sum is 1+o(1). After normalization the negative spectral norm is at most (1+o(1))(exp(−bτ/2)+O(√(τ/(LB₀)))), below √ε eventually. The source is exactly time limited.

Rescale back to physical frequency. The normalized first moment is at most a(ρ+2b/π+o(1)), with only o(a) above 1/L² by the same weighted estimates. Rotate with p=q/⟨g,Vg⟩=2q(1+o(1)). ATF4 gives cost ≤e by the strict slack for either price. In the informative band B₀/H to 1/L² the weighted errors just bounded have o(√(aL)) integrated amplitude by Cauchy–Schwarz. The other bands contribute negligibly as in CSL2. Since V tends uniformly to half in that middle band, the squared constant amplitude is asymptotic to ρ times the signed ATF optimum. Taking the supremum over ρ proves attainment to leading order. The single exchange acts only on memory and the compact mode. This is not a demonstration of causal synthesis by a dot.

## CSL4 · Consequences

PROVED · A fixed positive leakage allowance retains the full signed leading term in this duration regime. Even leakage tending to zero can do so when log(1/ε)=o(τ). Thus classifying a receiver by small negative input probability alone does not recover the strictly positive benchmark. At β=π/4 the optimal leading term equals that ideal benchmark, which itself has no nonzero compact implementation. The calibrated risk follows from ATF4 when the reduced information times total trials diverges.

OPEN · Very small leakage on the scale exp(−constant times L), bounded τ, actual emitter dynamics and independent serial timing require separate analysis. Next test a causal single-level exchange whose time ordering changes the port outside the desired column.
