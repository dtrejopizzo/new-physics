# CLOSED · A thermal obstruction for two-mode imbalance readout

## Record check

[Design](DESIGN.md), [GS apparatus](bibliography/), [CPS1](../phase-110-causal-phase-swap/FINAL-MEMO.md), [SWR1–2](../phase-114-switch-response/FINAL-MEMO.md). The following bandwidth is a second moment of normalized collection modes about the chemical potential. A voltage waveform bandwidth, sampling rate and pole frequency have different definitions.

## TRF1 · PROVED · Sharp unrestricted-duration envelope

Let ν be frequency in cycles per second relative to the Fermi edge, ν_Θ=k_B Θ/h_P>0 and F(ν)=1/(1+exp(ν/ν_Θ)). Let two orthonormal incident modes span a plane with

    B² = (1/2) sum_i ∫ ν² |Fourier(f_i)(ν)|² dν < ∞.

This resource is invariant under basis changes in the plane. Let H be the compression of F. Allow arbitrary passive two-mode rotations conditional on either control branch, then any difference of two orthogonal occupation counts. Define b as the half difference of mean outputs between branches as in WGC1. Then

    |b| ≤ eigenvalue spread(H) ≤ tanh(B/(2ν_Θ)).

Indeed the one-body difference observable has eigenvalues ±1, so each rotated expectation lies between plus and minus the spread, and swapping eigenvectors attains both endpoints. This step needs only the one-body symbol. For the two eigenmodes average their Fourier probability measures equally to form a probability law μ. The difference of the two expectations of F is bounded by the μ average of |2F−1| by subtracting 1/2 in each expectation. Concavity and monotonicity of tanh on the positive half-line and Cauchy–Schwarz now give the claim.

Sharpness holds as a supremum for every B>0. Choose disjoint normalized flat spectral bands of half-width ε centered at ±sqrt(B²−ε²/3), preserving B exactly. As ε tends to zero, the mean occupations converge to their center limits since |F'|≤1/(4ν_Θ), with error per band at most (ε+|B−sqrt(B²−ε²/3)|)/(4ν_Θ). No finite-width pair attains equality since the absolute frequency cannot be almost surely constant for an absolutely continuous probability law. The warm bound becomes trivial in the zero-temperature limit for fixed B>0.

## TRF2 · PROVED · Finite aperture and competing resources

If both modes are supported within a common duration T, Cauchy–Schwarz bounds their Fourier intensities by T. Consequently |ν| under μ has density at most 2T. Its variance about its mean m is at least 1/(48T²): the probability of distance greater than u is at least 1−4Tu for 0≤u≤1/(4T), and integration against 2u gives the result. Thus the argument of tanh can be reduced to

    sqrt(B²−1/(48T²))/(2ν_Θ).

For finite second moment the zero-extended modes belong to H¹ with zero trace at the endpoints by Plancherel. The independent Dirichlet bound B²≥5/(8T²) follows by filling the first two sine eigenvalues as in BWF1. No finite-aperture optimality claim is made.

If both captured modes have common efficiency λ and independent port matrix J with 0≤J≤I, the stored symbol is λH+(1−λ)J. The spread is at most λ times the preceding bound plus 1−λ by eigenvalue comparison. A guarantee uniform over all J must in particular work for J=I/2, requiring λ times the preceding bound to reach the target. A polarized ancillary port can supply contrast itself. For λ=0 and J a rank-one projection a swap gives unit contrast even at arbitrarily small incident B. This excludes an interpretation as a universal ceiling on arbitrary ancilla-assisted devices. The bound is for the signed occupation imbalance, not arbitrary nonlinear bath decision rules.

## TRF3 · CONDITIONAL · Reference scales at 300 mK

[CITED setup](bibliography/) Waldie et al. used a 12 GS/s waveform generator with 5 GHz analog bandwidth, a 12 GHz bias tee and measurements at 300 mK. The reported apparatus was an electron pump and barrier detector. The following comparisons assume the proposed auxiliary electrons actually equilibrate at 300 mK and use the exact SI definitions of k_B and h_P.

* Ideal collection and |b|≥0.94 require B≥ν_Θ log(97/3)>21.68 GHz. If B itself were limited to 5 GHz, the ideal contrast would fall below 0.38. The generator specification alone does not impose that mode constraint.
* The sufficient CPS1 condition ν_Θ T≤1/8 requires T<20 ps at this temperature. The SWR1 choice of a first-order pole time T/1000 then corresponds to a 3 dB frequency above 7.95 THz. That pole choice is sufficient, not a necessary hardware threshold. The nominal 12 GS/s sampling interval exceeds the entire aperture.

The [rational check](checks/) uses upper exponential series bounds with a geometric tail. No equivalence between a digital control waveform and a mode response has been assumed. This comparison does not validate the proposed device or rule out frequency conversion, pulse shaping or a colder reservoir. Next test whether the register design needs exact knowledge of capture leakage.
