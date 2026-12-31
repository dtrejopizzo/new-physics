# CLOSED · Smooth likelihood charts and a bounded time record

## Record check

[407-1](../phase-407-dependent-alphabet/FINAL-MEMO.md) reopens for curved records. [Search](bibliography/). Priority OPEN. TV is half the variation norm. Use DAL1's classical channel convention and exact reference preservation. The interpolation construction below is additional to the fixed-point design. [Arithmetic](checks/).

## CRV1 · PROVED · A smooth chart replaces ambient dimension

Suppose the observation carries a measurable coordinate u in [0,1]^k and each alternative likelihood relative to the reference s equals X_i(u). Assume nonnegative continuously differentiable likelihood functions on this cube, normalized under s, with gradient norms bounded by G and gradients H-Lipschitz in Euclidean norm, uniformly over i. No density or independence assumption on the coordinate law. There is a channel through m^k letters with maximum TV at most

    k(H+2G)/(4m²).

Constant functions require only one letter. For finite observations and finitely many alternatives use the fixed-encoder minimax formula and regularized worst linear tests g_i(a) of [DAL1](../phase-407-dependent-alphabet/FINAL-MEMO.md). In particular 0≤g_i(a)≤λ_i and Σ λ_i=1. At a given observation a set

    W_a=Σ_i g_i(a) ∇X_i(u_a),    α=H+2G,    Z_a=(H+α)u_a+W_a.

Each W coordinate has absolute value at most G. Each Z coordinate lies in a common interval of length 2α. Use DAL1's continuous bin assignment with tolerance τ in these k coordinates. The regularized adversary and assignment are continuous in the encoder, hence a fixed encoder exists. At this encoder use the reversed reference coupling to bound the dual minimum for its selected test as in DAL1.

For two observations a,b write Δu=u_a−u_b. Taylor expansion at a for the term multiplied by g_i(a), and at b for the term multiplied by −g_i(b), gives

    Σ_i (g_i(a)−g_i(b))(X_i(u_a)−X_i(u_b))
    ≤ Δu·(W_a−W_b)+H ||Δu||²
    = Δu·(Z_a−Z_b)−α||Δu||² ≤ ||Z_a−Z_b||²/(4α).

Each remainder costs at most H||Δu||²/2 by integrating the gradient along the segment. Take two independent conditional draws given one letter and halve the expectation. The left becomes the sum of conditional covariances. The right is bounded by k(2α/m+2τ)²/(16α) since each coordinate is confined to a single enlarged bin. Send τ to zero as in DAL1. The final decoder comes from minimax, not necessarily the reversed coupling.

For general observations discretize u into boxes of diameter η and use a representative coordinate per nonempty box. The finite proof also works for unnormalized X_i values: output and input masses for each i agree, so the positive-part norm formula still holds. Preparing the conditional reference in each box realizes the approximating experiment. The L¹ change in each likelihood is at most Gη. Contractivity and the triangle inequality add at most Gη to TV. Remove this slack by the weak-star compact encoder and output sublaw argument in DAL1. For an arbitrary family of alternatives the same compact feasible space has closed individual risk constraints, so the finite intersection property gives the result simultaneously for all labels. For finitely many charts one can transmit the chart label and apply the unnormalized bound conditionally. This theorem is an upper bound for the specified smooth parameterization, not an equality for every support of dimension k.

## CRV2 · PROVED · A continuum electron record with an explicit encoder

Use an ideal one-excitation positive-energy channel L²((0,∞),dE), measured by zero extension and the unitary energy-to-time Fourier transform with kernel exp(−iEt/ℏ)/sqrt(2πℏ), followed by time detection on a bounded interval and the complementary no-click effect. This is a normalized POVM by Plancherel. It models an excitation-selective detector. No interacting sea rejection, universal time operator or finite device coupling is inferred.

Fix spacing Δ>0 in energy, T=2πℏ/Δ and aperture |t|≤T/2. Use n≥2 disjoint normalized rectangular packets of common width Δ/2 starting at E₀+jΔ, E₀>0, j=0,...,n−1. Allow any density matrix ρ on their span. With u=t/T and sinc x=sin(x)/x continued at zero, direct integration of each rectangle gives click density

    q(u) X_ρ(u),   q(u)=sinc²(πu/2)/2,   X_ρ=v(u)*ρv(u),
    v_j(u)=exp(2πiju).

The missing mass is one minus this integral over [−1/2,1/2]. The reference ρ=I/n has X=1. All likelihoods on the click branch are trigonometric polynomials up to harmonic n−1. Their real affine span has dimension 2(n−1): small Hermitian perturbations of I/n on entries (0,j) give both sine and cosine, and the no-click probability is fixed by normalization. The likelihood profile as a function of a click still runs on one smooth curve. The derivative bounds G=2πn(n−1), H=4π²n(n−1)² follow by expanding the entries, using Σ|ρ_ij|≤(Σ sqrt(ρ_ii))²≤n by positivity. Translate u by 1/2 for CRV1 and assign no click a dedicated symbol.

Here is a direct alternative to computing the fixed point. For M≥3 use M−1 equally spaced nodes including endpoints, step h=1/(M−2). On a click choose a neighboring node with piecewise linear hat probabilities w_j(u). Decode j by drawing from density q w_j / a_j with a_j=∫q w_j. Retain the separate null letter exactly. The channel fixes the reference and reconstructs the click likelihood as Σ w_j times the corresponding cell means of X_ρ under q w_j.

Taylor expand these means at u. The integrated absolute remainder is at most H h²/2 since the two positions in the same hat differ by at most 2h, and more precisely their mean squared difference under independent conditional draws is twice the variance. The variance is at most h² by the range, and Σ a_j=∫q≤1/2. For the linear term, node interpolation reproduces u exactly. Thus only the conditional mean shifts from each node matter. At interior nodes z_j symmetry cancels constant q, leaving

    |∫(v−z_j) q(v) w_j(v) dv| ≤ Lip(q) h² ∫w_j.

The endpoint terms together are at most h²/2 since each endpoint hat has area h/2 and q≤1/2. The bound Lip(q)≤π/2 follows by writing sinc(πu/2) as the average of exp(iπu x) for uniform x in [−1/2,1/2] and differentiating the squared modulus. Hence worst TV is at most

    [G(π/2+1/2)+H/2] / [2(M−2)²].

## CRV3 · PROVED · Matching lower exponent and an invisible state direction

Use the two superpositions of packets 0 and 1 with equal amplitudes and relative phases chosen to give click likelihoods 1+cos(2πu) and 1+sin(2πu). These alternatives may be pure. Relative to the reference the no-click likelihoods lie in [0,2] as well, since the click mass of the reference is at most one half. For the vector X of these two likelihoods a click traces the unit circle about (1,1).

Any reference-preserving channel through M labels induces a conditional independence coupling of input and reconstructed observations U,V given the label. Thus E||X(U)−X(V)||² is at least the squared quantization error to the M conditional means, as in DAL2. A ball of radius 1/M covers at most fraction arcsin(1/M)/π ≤1/(2M) of the circle for M>1: a ball smaller than the unit radius cuts an arc shorter than a semicircle and its chord is at most twice the ball radius. The union therefore contains click mass at most 1/4 because q≤1/2. Total click mass is at least 2/5 by sin x/x≥1−x²/6 on |x|≤π/4. Even ignoring the atom, squared error is at least 3/(20M²). For each alternative the test X_i/2 in [0,1] gives TV at least one quarter of its squared displacement by equal reference marginals. Hence

    worst TV ≥ 3/(160 M²),    M≥2.

The [receipt](experiments/curve.txt) checks local Taylor inequalities and constants. This lower bound allows sacrificing null events, provided the full reference is preserved. It applies to compression of the measurement law, not arbitrary quantum operations before time detection.

Orthogonal individual band packets all have the same record including the null atom. Any state preparation based only on this record gives the same state for two such packets, so at least one half trace distance is ≥1/2 by the triangle inequality. Thus even exact recovery of the entire time law does not constitute state tomography. A second physically priced measurement that distinguishes the invisible directions is needed.

## OPEN

Can several known passive settings on fresh electrons lift the degeneracy of the translated bands while keeping the one-dimensional compression exponent? Count settings, transmissions and sampling error separately.
