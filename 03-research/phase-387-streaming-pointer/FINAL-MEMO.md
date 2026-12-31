# CLOSED · One live field copy and an eight-qubit carry

## Record check

[386-1](../phase-386-joint-envelope/FINAL-MEMO.md) reopens for finite storage. [Search](bibliography/). Priority OPEN. Preserve the JEV1 comparator, JEV2 modes, common loss, pilot estimator and unknown disk. This prices persistent coherent dimension, not gates, per-copy workspace or accumulated classical bits. [Exact bounds](checks/) certify the approximation on these input states only. A preliminary 2·10⁻⁸ tail norm target failed. The final test uses 1.2·10⁻⁷ and a revised exponential tilt.

## STRP1 · PROVED · Sequential implementation

Write X_i for the first four-mode score operator of JEV2 on copy i, Y_i for its corrected second observable. Draw the axis order once. Initialize a pointer with real position amplitude ψ(q)=(2πs)^(−1/4) exp(−q²/(4s)), s=52. With momentum P=−i∂ on H¹ of the line, the spectral translation exp(−i X_i⊗P) shifts position by the eigenvalue of X_i. All field observables here are bounded on one finite Fock space. The product translates by the sum because the X_i commute across copies. Reading position therefore implements exactly the JEV2 first instrument.

After each translation measure Y_i sharply, add its value to a classical sum and discard that copy. Its spectral projections commute with all future couplings and with final pointer readout. Thus the record law is unchanged by deferring all these projections, and summing gives the same second observable law jointly with position. This commutation does not require X_i to commute with Y_i. Only the pointer persists.

Allow a centered independent random translation after each interaction, with moment generating function bounded by exp(t²/800) for all real t. These translations commute through the protocol and add one independent displacement to the final position only. Their total variance is at most N/400 for N=1414. Since E W²≤1 by JEV4 and 2Neλ>1300, the added mean squared error is at most N/(400·1300²). In the finite implementation below the noise is a random phase proportional to momentum index, not independent dephasing of individual qubits.

## STRP2 · PROVED · Distribution-dependent wrap control

Use period T=1472 in dimensionless pointer units (unrelated to physical aperture duration). For the unwrapped final position Q, the marginal is a sum of independent spectral draws of X_i plus the initial Gaussian and the displacement noise. This follows by deferring the second measurements. The individual spectral range is contained in [−1.46,1.46] since σ_x⊗D has paired eigenvalues and the sum of positive ones is Tr D=1.46. The centered absolute bound is 1.82 by JEV2. The absolute total mean is below 497. Per-copy variance is below .47 since JEV3 bounds it by V(D)+2λ²R² with V(D)<.4 (the u bound in the phase 386 check).

For t=.27 and integer j≥1 the probability of Q in either of the two cells centered at ±jT is at most

    2 exp(−A−(j−1)tT),
    A=t(T/2−497)−(t²/2)[.47N/(1−1.82t/3)+s+N/400].

Indeed for a centered draw bounded by b, the moment of order k≥2 in absolute value is bounded by b^(k−2) times its variance. Expand the exponential and use k!≥2·3^(k−2), then apply the exponential Markov bound in both directions. The [check](checks/register.py) gives 2 exp(−A)<(1.2·10⁻⁷)² and exp(−tT)<10⁻¹². Thus the outside norm of the joint state is at most 1.2·10⁻⁷ times (1−10⁻¹²)^(−1/2). These norm statements use any purification, with independent classical randomness included by a direct integral.

## STRP3 · PROVED · Finite spectral register

Periodize the amplitude by adding all translated cells in the central cell. This intermediate amplitude is not assumed normalized. Embedded by zero extension into the line, the difference from the original joint amplitude has norm below 3·1.2·10⁻⁷: bound the omitted outside part by STRP2 and the folded parts by the sum of the two cell norms per j, at most √2 times the paired norm summed geometrically. This bound controls correlations with the deferred second measurement as well.

Use Fourier indices n=−128,…,127 with k_n=2πn/T. The unnormalized coefficients of the periodized initial state in the orthonormal Fourier basis have squared modulus √(8πs) exp(−2s k_n²)/T by Gaussian integration and are positive real before translation. Initialize the normalized restriction of these coefficients in 256 dimensions. On arrival of copy i implement the controlled unitary with block exp(−ik_n X_i) on that copy. A displacement δ multiplies the register coordinate by exp(−ik_n δ). These operations exactly implement the truncated translated Fourier series since periodization commutes with translation. Dropping modes costs less than 10⁻⁷ in joint amplitude norm: with x=2s(2π/T)² the squared tail is bounded by

    (74/T) exp(−128² x)/(1−exp(−257x)).

The norm of each Fourier component is preserved by the controlled unitary. Normalizing at most doubles the combined norm error by the reverse triangle inequality. Hence any readout has total variation distance from the line experiment at most 2(10⁻⁷+3·1.2·10⁻⁷), using the pure-state trace distance bound and discarding the purification.

## STRP4 · PROVED · Readout and noise margin

An exact position measurement on this subspace can be implemented by choosing a uniform offset in [0,T/256), applying the corresponding diagonal phases and measuring in the discrete Fourier basis. Report the selected grid point starting at −T/2 plus the offset. This works because averaging the 256 squared grid amplitudes with grid-spacing weights integrates the restricted position density. Instead use 26 uniform random bits to round the offset down to a step Δ=T/(256·2²⁶)<10⁻⁷. Coupling to the continuous offset, the basis rotation changes output probabilities by at most Δ in total variation since max |k_n|<1. For the same grid label the position changes by at most Δ.

After the JEV4 calibration project the estimate onto the radius-R disk. This never increases loss and bounds it by 4R². Projection is nonexpansive and the squared loss on the disk is 4R-Lipschitz. Since |W|≤2, the total upper risk including random translations, truncation, normalization and finite readout is at most

    .000654 + N/(400·1300²)
      + 4R² [2(10⁻⁷+3·1.2·10⁻⁷)+Δ] + 4R·2Δ/1300
      < .000657.

Thus the JEV1 strict separation persists with a 256-dimensional carry, one live four-mode block at a time and the same 2000 pilot exposures. The carry can be encoded in eight qubits. The 1414 coherent interactions are still required by this construction.

## OPEN

The bound is sufficient, not a minimum dimension. It does not cover arbitrary register faults, reset failures or loss of individual control qubits. Cost the actual controlled rotations and test joint phase-invariant alternatives before drawing hardware conclusions.
