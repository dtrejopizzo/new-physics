# CLOSED · A detector-only Gaussian certificate

## Record check

[Design](DESIGN.md), [screen](bibliography/), [shared contraction](../phase-1217-singular-port-certificate/FINAL-MEMO.md), [complementary hull](../phase-1212-matched-slater-reduction/FINAL-MEMO.md). Use the same ideal directional score with all strings, blind passive counting, two incident background electrons on four packet modes, one-body matrix I/2, and arbitrary added empty modes. Optimize the decoder and the entire matched convex Gaussian background. No component label is available.

## UP1218A · PROVED · Uniform test at equal ancillary splitting

Suppose the ancillary left Gram K=I/2. Write the left ancillary columns as V/√2, V an isometry into the output rows perpendicular to the unit signal s. Define for each unordered pair j<k the row

    f_y = s_j V[k,:] − s_k V[j,:].

Its effect E_y=f_y* f_y has mass a_y=Tr E_y. These effects sum to I by the exterior product isometry. Ignore zero effects, which contribute nothing, and put R_y=E_y/a_y−I/4. On the real space of traceless Hermitian four-by-four matrices compute

    λ = max_{Tr T²=1} Σ_y (a_y/4) (Tr R_y T)².

This is just the largest eigenvalue of a real second moment matrix. It involves no choice of input pair or decoder. Form the right version independently. With g_i=min(1,2√λ_i) the score satisfies

    H ≤ [√(1+g_L)+√(1+g_R)]/8.

Indeed by MR1212B fix an arbitrary complementary pair and put J=P−Q for its two orthogonal incident plane projections. Then Tr J=0 and Tr J²=4. On the left the right singleton vectors of SP1217A for the two branches are orthogonal because the right isometry preserves the two planes. Their squared norms are f_y P f_y*/4 and f_y Q f_y*/4: the antisymmetric two-column minor merely interchanges the two coefficients up to a sign. Thus the exact sum of two-vector Gram gaps is Σ_y (a_y/4)|Tr R_y J|. Cauchy–Schwarz bounds it by 2√λ, and the trace sum is one. Insert these bounds with p=q=1/2 and m=1 in SP1217A. All steps are uniform in the incident pair, so convexity covers every matched Gaussian mixture, even if selected after the receiver is known. Neither side divides by a signal amplitude. In particular λ_L,λ_R<49/324 suffice for strict exclusion of 1/3.

## UP1218B · PROVED · Ten outputs and refinements

Take five outputs per side with equal signal moduli and any orthonormal completion of the remaining four columns on each side. Absorb output phases so s is constant. Each a_y=2/5. The normalized effects are the lines of (e_k−e_j)/√2 in the four-dimensional complement, transported by the local isometry. The Gram matrix of the ten R_y has diagonal 3/4, off-diagonal zero for incident edges, and −1/4 for disjoint edges by squaring the vector overlaps and subtracting 1/4.

For completeness the disjointness matrix A has eigenvalue 3 on constants. On edge functions u_i+u_j with Σ u_i=0 it acts by −2, since every remaining vertex appears twice. On the orthogonal complement of all such vertex functions and constants every vertex sum vanishes, hence the sum over disjoint edges equals the original edge entry by inclusion-exclusion. This gives eigenvalue 1 there. Thus the largest Gram eigenvalue is 5/4 and the weighted second moment has λ=1/8 by equality of nonzero spectra of a matrix product and its reversed product. Therefore

    H ≤ √(1+1/√2)/4 < 33/100 < 1/3.

For the rational comparison use 1/√2<71/100 and square. The more precise bound is below 327/1000 by the same comparison. Splitting any row into proportional rows with squared factors summing to one preserves the entire effect distribution up to proportional refinement. Pairs inside a split row give zero. This supplies arbitrarily large finite receivers.

For a nonproportional extension append dark rows with zero signal and replace V by the vertical stack of √(1−r)V and √r U for an arbitrary four-column isometry U. The bright pair effects retain factor 1−r, dark pairs vanish, and the mixed pairs give effects r |s_j|² U[k,:]* U[k,:]. For the weighted second moment of any rank-one resolution the eigenvalue is at most 1/4 because ⟨T⟩²≤⟨T²⟩ on each normalized line and the mean projector is I/4. Hence λ≤(1+r)/8. Any r<17/81 works on both sides, including different choices of U. At r=1 with U a coordinate basis the test gives g=1, despite zero actual interference because the signal has disjoint output support from the background. The criterion is sufficient only.

## UP1218C · PROVED · Uniform tolerance of unsaturated splits

Keep both local isometries and replace the ancillary input map by the stack of V_L √K and V_R √(I−K), with ||K−I/2||≤ε≤1/4. Its distance in operator norm from the balanced map is at most √2 ε by scalar rationalization on each side. For a normalized incident determinant the two embedded wedges differ in norm by at most 2√2 ε by telescoping the two orbitals. Wedging the common signal preserves the norm. The expectation of a reward operator of norm at most one changes by at most twice this, hence the same uniform upper bound plus 4√2 ε holds after optimizing matched mixtures and reports. For the ten-port family ε≤1/1000 still gives strict exclusion since 327/1000+6/1000<1/3. This permits arbitrary orientations of the splitting perturbation and does not require a branch-specific alignment.

## OPEN

These estimates exclude all matched Gaussian preparations for specified receiver geometries. They do not establish a separation inside the same ten-port receiver, where the optimal coherent reward has yet to be determined. The benchmark 1/3 is available in a different six-port geometry. Large λ, general unbalanced splittings and full physical calibration remain open.
