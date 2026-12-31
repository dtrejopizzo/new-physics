# CLOSED · Finite readouts and binary discharge together

## Record check

[Design](DESIGN.md), [screen](bibliography/), [CP1263](../phase-1263-centered-phase-routing/FINAL-MEMO.md), [NB1262](../phase-1262-neutral-block-routing/FINAL-MEMO.md). Keep their sine input, equatorial survivors, fixed p>0, d/√N→λ>0, relative rail charge, ideal invariant instruments and free classical feedback. Use CP1263 parameters B,m,n,L,K and its balanced pilot. All claims are asymptotic. Call a bound negligible if it is O(n^−A) for every fixed A. We eliminate sharp shift injections during the stream. A fixed initial translation remains.

## FS1264A · PROVED · Coarse shift readouts preserve the centered calculation

First allow unbounded charge and neutral integer j. At block b<B let α=b/B and define R_b=l+sum of bits through bm−floor(bm/2). Sample the absolute target s_b on Δ times the integers, Δ=floor(L/log n), by a diagonal instrument with amplitude

    exp(−(s_b−c)²/(4L²)) / √Z(c),    c=R_b−(1−α)j,
    Z(c)=Σ_{s in ΔZ} exp(−(s−c)²/(2L²)).

R_b is the current charge corrected by the known cumulative emission offset. Keep the continuous angles for now. Uniformly in c,

    Z(c)/(√(2π)L/Δ) = 1 + O(exp(−2π² L²/Δ²)).

Indeed periodize the Gaussian over Δ. Integrating its Fourier coefficients gives exp(−2π² k²L²/Δ²) times the constant coefficient, with the nonzero terms bounded by the geometric series using k²≥|k|. Completing the square, the overlap for centers c,c' is the continuous overlap times Z((c+c')/2)/√(Z(c)Z(c')). The relative error is negligible even after B products.

This estimate transfers all CP1263B moments without summing exponentially many errors. Expand the powers of the estimator into products of single-slot trigonometric tests of modulus one. Each monomial marks at most 4(K+2) distinct slots. Integrating all unmarked pointers forces equal bits there. For a fixed marked pair the initial reference cross sum is at most one by Cauchy-Schwarz, and the neutral packets match after the final Fourier integration as in CP1263A. The centers depend only on the input histories, so summing the common shift outcomes factors. The absolute total before overlap factors is bounded by 2 to the number of marked slots by fair input normalization. Since the sum of absolute polynomial coefficients is exp(O(K)), the total change is negligible. In particular this argument does not assume exact Gaussian noise after discretization.

## FS1264B · PROVED · Delayed release and compression

Set s_0=s_{−1}=0. In block b emit the count

    C_b=floor(bm/2)−floor((b−1)m/2)+s_{b−1}−s_{b−2}

by emitting successive differences of floor(t C_b/m) for t=1,...,m. This is known before the block. After block b the charge relative to the initial offset is R_b−s_{b−1}. Hence the measurement in FS1264A needs only the current charge and classical information. On an unbounded virtual ladder allow arbitrary integer increments for impossible schedules. Changing the emission timing translates all charges by the same amount on a record, preserving final charge equality and all center calculations.

Put h=ceil(L log n). Outside negligible probability all of the following hold simultaneously in the diagonal experiment.

* |j−l|≤h and |s_b−c|≤h at each measurement.
* Every block prefix count differs from half its length by at most h.

For the lattice tails use the uniform normalizer estimate at L and √2 L after extracting exp(−h²/(4L²)). For the counts use the independent bounded increment estimate of NB1262A and m=O(L²). The diagonal calculation applies to tests on charge, j and targets because integrating the slot pointers kills differing bit strings and charge equality then forces equal l.

Now |s_b|≤d+2h+B(h+1) by a crude bound, but the alphabet can be reduced further. With negligible failure all full cumulative centered counts are also bounded by √n log n, by the same tail estimate. Thus |s_b|≤S=ceil(3d+4h+2√n log n), only O(log⁵ n) lattice values. Since S=o(m), all counts C_b are feasible. For b≥2,

    |s_b−s_{b−1}| ≤ h+1+(d+h)/B+2h ≤5h

eventually. For b=1 use |l−(1−1/B)j|≤h+(d+h)/B to obtain the same bound. At the start of block b≥2 the charge differs from (1−(b−1)/B)j by at most 6h using the previous center and the one-block delay. In the first block it starts at l. Within a block it changes by at most h+5h+2 by the floor rule. Thus [−16h,d−1+16h] suffices. Reject any exterior target, impossible schedule or ladder exit, and pass subsequent bits through on failure. The slot map takes q,x to q+x−y with the pointer character of CP1263A and a definite outgoing y. A boundary rejection can be made on the combined weight before emission, conserving charge by passing the bit on failure. No charge shift is applied at a target measurement.

For compression the virtual conditional neutral amplitude at fixed l, bits and targets is a product of Gaussians times the inverse square roots of Z. Replacing those normalizers by constants changes the normalized vector by negligible norm uniformly, by FS1264A. The resulting Gaussian has the variance parameter of CP1263C. Its center differs from l by at most

    |j−l| + h Σ_b (1−b/B)/(1+Σ_b (1−b/B)²)

on the diagonal good event, with j here the sampled latent label. The ratio is bounded by an absolute constant for every prefix of blocks, since the first half of the included coefficients are at least 1/2. Thus CP1263C's periodization estimate still applies. Integrating the slot pointers before each projection again removes cross terms between different strings. Project after initialization and each target onto the same neutral Fourier space on [−d,2d] with indices |k|≤ceil(log⁸ n). The virtual discarded norms, including the charge and target failures above, sum to a negligible quantity by the contraction telescoping argument of CP1263C. This justifies simultaneous truncation even though the projected neutral updates need not commute. Implement the finite successful maps directly and complete the failure effects within each input charge sector.

## FS1264C · PROVED · Finite angle grids and resource bound

In the compressed finite instrument with continuous angles, each slot probability density jointly with any fixed other records has Fourier degree at most one in that slot angle, since the two bit amplitudes use characters 0 and −1. There is no angle feedback before the report. The final neutral Fourier density has degree at most 3d in ψ by the integer interval length. The estimator moments used in CP1263B have degree at most D=4(K+2) in any individual angle and in ψ, since every monomial contains at most four factors from Z or its conjugate and each factor has total absolute angular degree at most K+1 in the slot angles prior to correction.

Choose an even slot grid size M=2(D+2) and terminal grid size F=3d+D+1. Uniform quadrature is exact on every required successful moment by character orthogonality, since the product degrees are strictly below the grid sizes. Failure probabilities are preserved as well, with separate bounded loss charged on failure. This reasoning integrates the polynomial bounds used to control arg Z, without assuming that arg itself is a polynomial. Each slot grid can be implemented by drawing one of M/2 antipodal bases uniformly and recording a binary sign, since each pair alone cancels the off-diagonal character. The final Fourier POVM is normalized on the compressed subspace by the same quadrature. The output angle is a function of finitely many records.

Consequently the CP1263B proof and collective lower bound give

    N sup_θ risk → π²/λ²+1/p,     W=d−1+32h,     W/√N→λ.

One outgoing bit per survivor suffices, with neutral multiplicity at most 2 ceil(log⁸ n)+1 on the retained ladder plus classical flags. Two M-bin histograms, counts, schedule, target registers and terminal outcome need O((K+1) log N) classical bits excluding control tables and arithmetic. The target alphabet grows polylogarithmically and the terminal grid grows as √N. Binary outcomes require a growing menu of settings. This is finite readout at each N, with ideal matrix elements. Neither finite gate accuracy nor a bandwidth bound follows.

## OPEN

Test whether fixed neutral multiplicity can implement the needed translation, or prove a converse outside the monotone classical model. The [finite check](checks/finite.py) tests floor timing, target reconstruction and character aliasing. It does not certify physical feasibility or priority.
