# CLOSED · Equal transmission and different reconstruction exponents

## Record check

[984](../phase-984-clock-gain-pilot-law/) treats common gain and delay. [983](../phase-983-rare-coincidence-exponent/) gives a spectral law for the detected field. [981](../phase-981-finite-sea-rate/) gives real-kernel extrapolation. The distinction here is between the source target and an output target. [Design](DESIGN.md), [search limits](bibliography/). The discrete calibration test below was added after the known-filter analysis.

## EGD1 · PROVED · Experiment and result

Keep the full CAR, positive-band source [1,3], aperture I, fixed SPB3 pulses a,b and loss of RCEG1. The target is z=Im〈a,H b〉 for the source excess kernel before propagation. Take a stationary quasifree background of occupation exp(−c x^p) at frequency −x for fixed c,p>0, independent of an arbitrary gauge-invariant excitation on the positive band. Use N fresh shots, stable blanks charged, one observed line, at most two simultaneous real rows with STT3 caps, known positive terminal efficiency and no drift. Clocks are aligned. No access to the upstream field or filter environment. For frequency convention exp(iωt), put s=iω and compare

    T₀=1/(1+s),            T₁=(1−s)/(1+s)².

Both are real causal convolution systems. For a passive CAR realization mix the line and an empty ancillary line by the matrix with diagonal 1/(1+s) and off-diagonal s/(1+s). It is unitary at every real frequency. Optionally multiply the first output by (1−s)/(1+s)=−1+2/(1+s), unit modulus. These entries use only feedthrough and the causal impulse exp(−t) for t≥0. Discard the second output. Both detected blanks have exactly the same quasifree state with occupation exp(−c x^p)/(1+x²). In particular all blank statistics and all transmission intensities agree.

Let R_j denote minimax expected absolute error for the source target given the filter. Then

    R₀ = N^(−min(1,1/p)/2 + o(1)),
    R₁ = exp[−Θ(log N / log log N)].

No claim is made that every all-pass factor produces this separation. The second lower bound needs only vacuum and one-electron mixtures. Both filters are bounded away from zero throughout the signal band. The distinction is present even with exact parameter knowledge.

## EGD2 · PROVED · The local inverse

For T₀ the output field in the signal band recovers the input amplitude by 1+∂_t in the one-body transfer equation. Equivalently test the output excess covariance on a−a' and b−b', by integration by parts. This is a covariance identity for vacuum loss, not inversion of lost quantum states. The rows are real and compactly supported but their second weak derivatives need not be bounded.

To meet the drive caps, match polynomial moments through degree k of each such row f by w times a polynomial of degree k on I, w=(1−4t²)^3. In the orthonormal Legendre basis solve the weighted Gram system with right side the coefficients of f. By [CST3](../phase-975-concentrated-slew-tomography/) the inverse norm grows at most polynomially in k. Hence the approximating rows and their first two derivatives have polynomial sup bounds by the Legendre sup and Markov derivative bounds, and vanish with their slopes at the endpoints. Their band errors are at most poly(k)(3/2)^(k+1)/(k+1)! by orthogonality against the exponential Taylor polynomial. Take k=ceil(2 log N/log log N), making the target error N^(−2+o(1)). Apply STT2–3 to these real rows. All row norms and derivatives now cost at most polynomial factors in k; a common inverse polynomial scaling suffices for the terminal ODE. The extra factor 1/(1+x²) in the occupation costs at most a polynomial on the probe interval B≤n and preserves the anchor floor. Output injected occupations are contractions on the original band. This proves the exponent upper risk bound.

For the converse use RCEG3–5 at the output, with the altered occupation decreasing the tail and keeping a positive floor. Lift the signed perturbations to the input before taking positive and negative parts. On the signal band let V multiply by 1+iω. Pull the signed covariance back by V C V* and the signed pair block by (∧²V) B (∧²V)*. These give the required output moments under vacuum attenuation. Form the source one-particle and vacuum blocks as in FSR4. The trace budget changes by at most a constant since ||V||≤√10. For p>1 the unscaled output perturbation approximates 2i(t−r) on I² as in RCEG3. Its source target is tested against a−a', b−b'; the affine kernel is unchanged by (1+∂_t)(1+∂_r), so separation survives. For p≤1 the ordinary source-label lower bound applies directly. This completes the first law.

## EGD3 · PROVED · The nonlocal inverse is still estimable

Now 1/T₁=−s−3+4/(1−s). The last term acts on band amplitudes by 4 times the integral of exp(−u) times the wave at t+u over u≥0. Transfer the derivative onto the compact test pulse as above. The resulting two real tests have bounded L¹ and L² norms and right tails O(exp(−t)) outside I. Truncate them at time R/3 for growing R. The covariance error is O(exp(−R/3)) by the band contraction bound or the uniform kernel bound.

Use the polynomial continuation of FSR2 with m=floor(log N/(4 log log N)), R=m/1000. Its expected sup error for the real output kernel is exponentially small in m on radius R. To obtain the imaginary part on radius R/3 use the same Gaussian sign integral with parameter R/2 and integrate shifts from exp(−R/2) to R/2. Both shifted points remain inside the box. Bounded derivatives control the short omitted interval, Gaussian decay the long one, and the retained integral amplifies the sup error by O(R+log R). Thus the imaginary kernel has exponentially small expected sup error there. Integrating against the truncated tests proves the stated upper bound. This uses real singles and blanks only.

## EGD4 · PROVED · The inverse pole forces exponentially costly extrapolation

Let A,B be the unitary Fourier transforms of a,b on [1,3], with their entire extensions. Choose a fixed unit g on this band satisfying 〈g,A〉=0 but 〈g,B〉≠0 by independence. Write

    F(ω)=A(ω)/conj(T₁(ω))=A(ω)(1−iω)²/(1+iω).

Its numerator is nonzero at ω=i since a is nonnegative and nonzero. The best L²[1,3] error of degree n−1 polynomials approximating F is at least exp(−C n) for large n. Indeed for any such polynomial P form the polynomial difference between the degree n Taylor truncation of the numerator at zero and (1+iω)P. Its value at i stays bounded below. Its L² norm on the band is bounded above by √10 ||F−P||₂ plus exp(O(n))/n! from compact support. Evaluation at i costs at most exp(O(n)) times that norm by expansion in normalized Legendre polynomials shifted by 2 and the coefficient-sum bound of SPB2. Rearranging proves the lower bound.

Take h the normalized orthogonal residual of F after that projection and f=h/T₁ on the band. Then ||f||≤√10 and |〈f,A〉|≥exp(−Cn). But T₁ f=h has time norm on I at most exp(O(n))/n! by vanishing moments. Take as signed one-particle perturbation

    X=exp(iθ)|f〉〈g| + exp(−iθ)|g〉〈f|.

Choose θ to maximize the absolute imaginary source target: only the first term contributes since 〈A,g〉=0. The gap before normalization is ≥const exp(−Cn). Add a vacuum scalar −tr X, divide the positive and negative parts by a common fixed trace bound and pad both with vacuum. This realizes two probability states. Their detected excess covariance difference on I has trace norm ≤exp(O(n))/n! since one factor is the restricted h wave. Neither state has an excitation pair block. Consequently both single and coincidence differences are of this order by the sea cross formula OSR1, uniformly over the two rows and all real settings. The same lower argument even allows complex rows. Conditional coupling gives transcript variation ≤N exp(O(n))/n!, including adaptive choices. Taking n=ceil(2 log N/log log N) proves the second lower bound. No spectral edge on the real signal band or exact null mode was used.

## EGD5 · PROVED · Calibration does not eliminate the distinction

Suppose only the discrete choice j is unknown and the stated two responses are exact. A fixed real interior probe with transform nonzero on the band yields two nonproportional pilot overlap functionals, since their multipliers differ by a nonconstant all-pass phase. Choose a trusted normalized band pilot in the kernel of the first but not the second. The excess click probabilities differ by a fixed positive amount. With the same stable blank, O(log N) pilot and blank shots suffice to reduce misclassification to ≤N^(−2) by Hoeffding applied to both sample means at a fixed fraction of the known gap. Use the remaining shots for the selected estimator and clip to the physical target interval. This retains each conditional rate. Blanks alone cannot distinguish the two blank laws.

## Limits

The causal responses are explicit mathematical models with vacuum loss and fixed poles. The slower law is for a source-frame functional and a bounded observation interval; changing the target or widening access can change the conclusion. Unknown continuous dispersion, interacting transfer, physical calibrator errors and independent priority and proof review remain open. Next determine which inverse singularities can be cancelled by the selected observable and which force slow recovery.
