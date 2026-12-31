# CLOSED · Spectral criterion for exact radial decisions

## Record check

Reopen [1135-2](../phase-1135-radial-record-factorization/FINAL-MEMO.md) for unequal spectra. Keep the three [1082](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) sign scores. [Checks](checks/) test the cone inversion and moment control. [Search](bibliography/) incomplete.

## RSC1136A · PROVED · A necessary and sufficient spectral test

Let W>0 on a finite complex space, U from three dimensions into that space, UU*≤W. Take signed moments D_ij=c U C_ij U*, C_ij symmetric matrix units for i<j, c=1/8. These are feasible, for example by assigning the eight sign triples s weights (W+Σ s_ij D_ij)/8, positive by the row sum bound. Write r=2c/√3 and solve WX+XW=2r UU* by the positive integral in 1135A. Then 0≤X≤rI. The upper bound Tr XWX on explained payoff is attained exactly when for every positive eigenvalue t of X,

    G_t = U* P_t U = Σ_v a_tv vv*,     a_tv ≥ 0,

where P_t is its spectral projection and v ranges over the four real sign triples of product +1. Equivalently G_t must be real with equal diagonal b and the four numbers (b+Σ_{i<j} v_i v_j (G_t)_ij)/4 nonnegative. This inversion follows from orthogonality of the four sign characters.

Indeed the payoff gap is the POVM integral of the trace pairing with the positive operator

    (s−X)W(s−X) + 2 U (rs I−c Σ x_ij C_ij) U*,    s=||x||.

This follows by expansion as in 1135A. At s>0 the second inner matrix has a kernel only for x_ij=s v_i v_j/√3, then exactly the line through v. Equality in the angular bound requires all three coordinate moduli equal, all relative phases real up to signs, and positive alignment with x. The indicated sign matrix has simple top eigenvalue. Equality in the first term forces support on P_s. On ran P_t for t>0 the map B_t=U*|ran P_t is injective since r P_t UU* P_t=t P_t W P_t. Consequently any attaining POVM must resolve each positive radius with effects mapping under B_t into the four lines. Summing their images yields the cone test. Conversely each term with positive coefficient has v in ran B_t. Apply the left inverse of B_t on that range to lift the four positive terms by congruence. They sum to P_t and the prescribed reports kill both gaps. Report zero on ker X. This also covers singular G_t. Compactness of POVMs on the compact report cube in finite dimension (entrywise weak convergence of bounded measures, preserving positivity and normalization) makes failure a strict gap.

## RSC1136B · PROVED · Independent channels

Suppose W is a direct sum of W_j on three orthogonal rails and U maps column j to u_j on rail j. Allow extra spectators. The test is exactly equality of the three scalar spectral measures

    μ_j(S)=⟨u_j,1_S(W_j)u_j⟩.

In fact X splits into X_j and G_t is diagonal. The cone test says the spectral weights of u_j for X_j coincide. There is no missing mass at zero by the equation for X. Each positive eigenspace on a rail is one dimensional by injectivity. In its eigenbasis choose phases with u_j coordinates √b_t. The entire positive block is determined by

    (W_j)_{ts}=2r √(b_t b_s)/(t+s).

The zero eigenspace decouples by the same equation. Thus the three active pairs are unitarily equivalent. Conversely equality of μ_j identifies the cyclic parts of W_j by matching normalized projections of u_j at each atom. The remaining orthogonal complements carry zero X, and 1135A applies. Unequal spectator spectra are unrestricted.

## RSC1136C · PROVED · Electron interpretation and strict failure

Take 1135B with reducing register and separate rail odds F_j>0, head vectors h_j of unit norm, without replication. The head updates have output columns n_j=(I+F_j)h_j. The determinant scalar on head inputs is diagonal in rail coordinates, hence its signed off-diagonal trace vanishes. By the same rank-one formula and linearity,

    W_j=β F_j+u_j u_j*,   u_j=√(dpa/3) n_j,
    β=d(b+a Σ_j [1−p⟨h_j,n_j⟩]/3)>0,

with d,a,b,p from 1135B. Signed moments are exactly c U C_ij U*. A common independent register state only multiplies the value by its trace, since partial expectation in that normalized state implements a rail POVM for any joint POVM.

The condition in B is equivalent to equality of the spectral measures of h_j for F_j. Indeed matching the active pairs allows subtraction of u_j u_j*, division by the common β and recovery of h_j by applying (I+F_j)⁻¹ to the rescaled column. These operations preserve the cyclic parts in finite dimension. The converse follows by the forward formula.

For a strict counterexample use atoms ε times 1,2,3,4 in all rails. Assign head probabilities (3,7,1,5)/16 on rail one and (5,1,7,3)/16 on rails two and three. Their difference is proportional to (−1,3,−3,1), so mass, first and second moments agree exactly while third moments differ. This matches both vacuum coefficients and update norms but fails B. Take ε=D⁻⁴ and give all leftover spectator and register modes odds ε. Trace dilution and the minimum leakage condition of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) hold eventually. The strict gap is at each finite dimension. No uniform gap or failure of aperture necessity follows.

## RSC1136D · PROVED · Coupled scores need not replicate

Take U an invertible three-by-three matrix with U*U=I+vv*/4 for one tetrahedral v. Set W=2UU*. Then X=rI/2. The single Gram matrix passes A since I is the average of the four outer products. Yet W has unequal eigenvalues and the columns are nonorthogonal. This is an abstract decision model. Moreover Tr X=r Tr(W⁻¹UU*)≤3r holds generally. Whenever A passes in the electron setting with a common independent register and the occupation floor of 1135C, its radial deficit argument still works: the squared trace cost on V is at most Tr X²/D²≤3r²/D² by the first marginal. Thus saturation suffices for the aperture bound.

## Next decision · OPEN

When the cone fails, can one bound the trace of the actual optimal report second moment without comparing to a loose radial upper bound? This is needed for unequal active spectra in the dense regime. Non-dilute backgrounds, hardware and independent priority remain open.
