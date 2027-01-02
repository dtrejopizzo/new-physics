# Common pairing unlocks two-counter gain at fixed normal aperture data
## Record check
[Screen](bibliography/). Reopen [2752-7](../phase-2752-sector-gap/LAW.md) by changing the source. Its sector argument uses a common scalar trace measure because the two conjugate sectors have opposite spectra. The different normalized transfer factors are retained in SG2752C. Its commutation hypothesis is lost here. This internal scope check is not an independent audit. Unlike [2639](../phase-2639-pair-reference/LAW.md) the anomalous difference is zero. Priority open.

## CP2753A · CONDITIONAL · Contract
Take exactly the pre-loss normal aperture covariances K±=A+|u±〉〈u±| of [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), equation labeled sea, and its common efficiency η=4/5. Change the two even quasifree aperture states by the same anomalous covariance. Compare unrestricted passive orbital mixing and two final occupations with quadratic mixing and the same two bits. Both have the same source, available modes and attenuation before mixing. The active operation requires a stable phase relative to the source. No equality of reference or hardware cost is asserted.

## CP2753B · NO-GO · Full-line control
For an even state the Nambu covariance has blocks K,F,F*,I−conjugate(K) in row order with F skew. It lies between zero and identity by positivity and the CAR. Squaring gives FF*≤K−K². Thus the original full-line projections cannot carry pairing at fixed global normal data. This obstruction does not transfer to the window.

## CP2753C · PROVED · Common directions
Write J for zero extension, P₊ for the positive-frequency line projector, and f± for the unit band-limited incident orbitals. Thus I−A=J*P₊J and I−K±=J*(P₊−|f±〉〈f±|)J. A and I−A are injective since a compactly time-supported L² function has entire Fourier transform and cannot vanish on a half-line unless zero.

Use the linear space

    L={ A(I−A)h : h perpendicular to both A u± }.

For w=A(I−A)h and any v we have |〈w,v〉|≤||(I−A)h|| √〈v,K±v〉 by A≤K±. Also P₊JAh is perpendicular to f± by construction. Hence |〈w,v〉|≤||Ah|| √〈v,(I−K±)v〉 by moving I−A onto the line.

L is dense. Indeed a vector k annihilating L has A(I−A)k in span{A u±}, hence (I−A)k is the restriction of a linear combination f of the two incident orbitals. The positive-frequency function P₊Jk−f vanishes on the window and thus vanishes everywhere. For completeness, the Cauchy integral of such an L² function against 1/(t−z) is analytic off the real axis by Cauchy–Schwarz. On one half-plane it is zero by one-sided Fourier support (expand the kernel as the convergent Laplace integral of plane waves and use L² Fourier duality). Since the density vanishes on an open interval, the integral extends analytically across its interior by domination away from the support. It therefore vanishes on both sides. The difference across heights ±ε is a nonzero constant times Poisson convolution, which tends to the density in L² by the multiplier exp(−2π ε|ν|). This proves the assertion. Now the entire transform of Jk vanishes above the compact incident band, forcing k=0.

## CP2753D · PROVED · State construction
Choose the optimal orthonormal passive modes x,y of Paper 02, with event x occupied and y empty. Choose unit g in L with 〈y,g〉 nonzero by density, then a unit z in L perpendicular to g,x,y,u₊,u₋ by finite codimension. Write h_g,h_z for their preimages in C. Put F=ε(g zᵀ−z gᵀ), choosing phase so the post-loss expectation of a_y* a_z* is real positive H=η|ε| |〈y,g〉|. Transposes use the conjugate Hilbert space convention.

For both labels |〈v,F conjugate(w)〉| is at most

    |ε| (||(I−A)h_g|| ||Ah_z|| + ||(I−A)h_z|| ||Ah_g||)
        × √〈v,K±v〉 √〈w,(I−K±)w〉.

Choose any nonzero ε making the first line ≤1. The block quadratic form is nonnegative by twice-product and the complement follows by particle-hole conjugation. This gives genuine even quasifree aperture states: on every finite mode span the real skew Majorana symbol is a contraction, hence orthogonally reducible to two-dimensional blocks with parameters in [−1,1]. Independent modes of occupations (1±parameter)/2 in that basis realize Wick moments. The moments agree on nested spans by the same two-point kernel, defining a positive norm-one functional on the dense local CAR union and its completion. A full-line extension can use an independent even quasifree complement, with changed global normal kernel. No positive-energy scattering preparation or finite-energy extension is established.

## CP2753E · PROVED · Passive ceiling
For any orthogonal passive output pair, the coincidence is the determinant of its normal compression plus the squared modulus of its anomalous entry by Wick expansion. The latter term cancels between labels after the same attenuation. All four probability differences therefore equal their unpaired counterparts by subtraction from singles and normalization. Thus the global passive success stays exactly at the Paper 02 optimum. This does not assert equality of the individual laws.

## CP2753F · PROVED · Strict quadratic advantage
Let the post-loss normal difference in x,y be diag(δt,−δu) with δ=ηd and t,u>0, and write A_x,A_y,A_z for midpoint occupations after loss. All contrast entries involving z vanish. Keep x, rotate y to c a_y−s a_z* for c=cos θ,s=sin θ, completing with c a_z+s a_y*. These satisfy CAR and arise by an even pair rotation. The rotated second occupation has midpoint c² A_y+s²(1−A_z)−2csH and difference −δu c². Both its normal and anomalous cross entries with x have zero label difference, so their Wick contributions again cancel.

For the same decision event the signed probability difference divided by δ, relative to its value at zero, increases by

    2tH cs − L s²,       L=t(1−A_z−A_y)+u A_x.

The derivative at zero is strictly positive. In fact maximizing this expression gives (√(L²+4t²H²)−L)/2 by the double-angle identity. The resulting success increment above the global passive bound is δ(√(L²+4t²H²)−L)/4. This is an achieved increment, not a global paired optimum. Dephasing the relative setting uniformly cancels the linear term. By SG2752 the unpaired control has L≥0 for this same rotation because the occupations are unchanged. The theorem gives no macroscopic lower bound.

## CP2753G · NUMERICAL · Controls
[Exact finite CAR check](checks/control.py) uses rational half-angle tangents and explicit density matrices to independently test F's event identity, including reversed angles and zero pairing. The first control used the wrong sign for the vacuum-pair matrix element and failed its direct expectation assertion. Creation in the chosen bit order yields a positive matrix element. [Corrected output](experiments/control.txt) passes 63 cases. The continuum existence proof is C–D.
