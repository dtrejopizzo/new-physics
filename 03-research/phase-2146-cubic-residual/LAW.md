# A sharp weak-radius coefficient from a cubic quantum residual
## Record check
[Design](DESIGN.md), [screen](bibliography/), [restricted optimum](../phase-2145-radial-control/LAW.md), [word transfer](../phase-2144-coherent-kick/LAW.md), [finite product bound](../phase-2143-weak-envelope/LAW.md). The full cycle decomposition and the symmetric primitive were chosen during analysis. Independent review pending.

## CR2146A · CONDITIONAL · Statement
Use CK2144A, all its ideal controls, the same fixed designs and order of limits. Write B_H for the classical sphere risk of CK2144C. We obtain

    lim_{H↓0} (B_H − limsup_n V_n(H))/H⁸
      = lim_{H↓0} (B_H − liminf_n V_n(H))/H⁸ = ‖R‖².

Below R is a finite real linear solve with the ordered Gaussian metric, one vector component per signal axis. The norm sums all components. This is a coefficient for weak signals on the retained experiment. Neither finite-radius minimax equality nor a hardware bound is asserted.

## CR2146B · PROVED · Finite metric
Use one balanced cycle as a site with faithful central state τ and m=n/24 independent cycles. On its real space E of centered Hermitian observables write K(U,V)=tr τUV, with real part the covariance and imaginary part half the mean commutator divided by i. Its complex matrix in any real basis is positive definite by faithfulness. Let X_i be the sum of the 24 loaded central scores divided by √24. Thus the normalized totals m^(−1/2) Σ X_i are exactly CK2144's scores. Put

    c_i(U)=Re K(X_i,U),   d_i(U)=2 Im K(X_i,U).

Use formal centered Gaussian fields Z(U) with ordered word expectations determined by CK2144D: the product of exponential means acquires the cross factor exp(−Σ_{i<j} K(U_i,U_j)). Wick powers are the coefficients of exp(i Z(U)+K(U,U)/2) in the frequency, with the usual i^k/k! removed. Thus real symmetric degree-k tensors have real inner product k! Re K^{⊗k}, and distinct degrees are orthogonal, by expanding the cross factor. Positivity is strict. Define R_i on degree three by

    ⟨R_i, :Z(U)^3:⟩ = −6 [ |d(U)|² c_i(U)+2d_i(U) c(U)·d(U) ]/180.

Polarization defines every entry. In particular this definition involves no choice of prior discretization or numerical optimization.

## CR2146C · PROVED · Unrestricted finite-product converse
Use the uniform sphere prior in WE2143D. For the operator trial take the Weyl-symmetrized polynomial

    T_i = H² X_i(total)/3 − H⁴ Sym[X_i(total)|X(total)|²]/45.

Here total denotes normalized sum. Its limiting quadratic risk is B_H+O(H¹²): the limiting X coordinates commute, have covariance aI and mean a h, and the trial differs from the posterior by O(H⁶) in root mean square by CK2144C. Polynomial moments converge by expanding independent bounded cycle words, or by differentiating the finite-word limit (the site Taylor proof is uniform on bounded complex frequency disks).

Write ρ for the central product and D_i=M_i−S_B(T_i) as in WE2143D. In the weighted norm there,

    D_i = H⁴ D_{i,4} + O_*(H⁶)

uniformly in m. The degree-two terms cancel exactly by the sphere second moment and the score equation. Odd powers vanish. To extend WE2143E to three insertions, expand each normalized sum on one side of the complex product and square its weighted norm. For k insertions there are 2k site labels and prefactor n^(−k). A pattern with b distinct sites and l singleton sites costs O(n^{b−k−l/2}) since each singleton gives a centered inner product O(n^(−1/2)), and other used factors are uniformly bounded by local faithfulness. The exponent is nonpositive. Unused factors cost at most exp(1). This proves the disk bounds and Taylor remainder as before, uniformly in sphere direction. The antipodal argument also gives B≥(1−H²)ρ. Hence the possible risk reduction from the trial is bounded by

    H⁸ Σ_i tr D_{i,4} S_ρ⁻¹(D_{i,4}) + O(H¹⁰).

Here the symmetric inverse norm is dominated by the weighted one. This converse allows arbitrary measurements, without assuming classical Gaussian sufficiency.

## CR2146D · PROVED · No missing directions in the converse
Each D_{i,4} is permutation invariant in the cycles and has at most three active cycles: the cubic state derivative, the second derivative times one score, or three scores. Outside the active set its factors are τ. Decompose observable space by subsets carrying centered basis elements of E, with identities elsewhere. Different subsets are orthogonal even for the complex product form. On symmetrized sums over k distinct cycles divided by m^(k/2), counting ordered distinct tuples, the real metric is exactly

    (m falling k)/m^k · k! Re K^{⊗k}

on symmetric tensors. The residual functional vanishes on subsets larger than three. Its real Riesz vector S_ρ⁻¹(D_{i,4}) is permutation invariant by uniqueness. Thus just these four fixed-size Gram blocks (degrees zero to three) determine its norm.

To identify the functional, test on exp(i Z_total(U)). Its component on each subset is obtained by expanding the one-cycle exponential as its scalar τ-mean times identity plus a centered part. The scalar to power m−k tends to exp(−K(U,U)/2), and the centered part times √m tends to iU. Consequently any subsequential limit of the bounded residual vectors gives that Gaussian factor times the sum of its degree-k pairings on U^⊗k weighted by i^k/k!. This finite-dimensional argument avoids a uniform inversion of the product density.

Independently compute the same test by taking the fourth H coefficient of the ordered word limit. This interchange holds on bounded complex H and frequency disks: expand each local matrix exponential and affine state, with bounded third-order Taylor remainder per cycle O(m^(−3/2)); the cycle first-order term vanishes by centering and normalization. Products converge locally uniformly, including derivatives by Fourier coefficient extraction on circles. In the limiting real Gaussian representation Z(U) has mean c(U)·h and noise covariance with X equal to c(U), so the posterior given X and Z(U) is g(X). Jordan multiplication of the trial with the exponential evaluates the average of its two translates X±d(U)/2 by the ordered phase rule. Subtracting this average from the posterior leaves at fourth order

    [ |d|² X_i + 2d_i X·d ]/180.

Testing against exp(i Z(U)) gives i times the corresponding expression with X replaced by c, times the centered Gaussian factor. Comparing homogeneous terms gives exactly B's cubic vector and zero lower degrees. Thus the finite converse coefficient converges to ‖R‖².

## CR2146E · PROVED · A Hamiltonian primitive
Restrict E first to centered sums of one-site charge-preserving observables. Centered interaction products, and off-charge terms, are complex orthogonal to these sums by independence and charge symmetry. Within the sums the species representation is

    U_j(B)=Σ_O B(O e_j)/√24,

where B is any triple of individually centered local matrices and B(v)=Σ v_l B_l. Proper rotation averaging gives K(U_i(B),U_j(C))=δ_ij tr-third Σ_l σ B_l C_l (trace-third means sum of traces divided by three). The orthogonal complement for the real part is also complex orthogonal: in a local real basis the loader patterns are the nine real entries of O, orthogonal under averaging, and both forms factor with the same loader dot product. This subspace contains X. Hence the cubic representer lies entirely in it.

Use a real covariance-orthonormal species basis. The functionals c,d act on species by inner product with L,D of RC2145B. The right side of B factors into a spatial tensor

    δ_ij δ_kl + δ_ik δ_jl + δ_il δ_jk

and a symmetric species tensor proportional to sym(L⊗D⊗D). The metric acts only on species apart from spatial identities, and commutes with permutations of the three slots. Inverting it preserves this factorization. In particular the solved species tensor is the same for each spatial component.

For a real Wick polynomial f in these fields the first variation i[f,X_i] in the ordered calculus is differentiation in the i-th spatial copy of direction D, by the exponential rule. Differentiation lowers Wick degree by one. Every symmetric species three-tensor is a contraction of a symmetric four-tensor with D≠0: in a basis along D prescribe entries with at least one first index from the desired slice and set the rest to zero. This is consistent by symmetry. Multiply that four-tensor by the symmetric spatial tensor displayed above and adjust the scalar for the derivative factor four. This gives a real Wick quartic f with

    i[f,X_i]/3 = R_i  simultaneously for all i.

No assertion that the species fields mutually commute is used.

## CR2146F · PROVED · Attainment in the coefficient limit
Approximate f by real finite Fourier sums of the fields, interpreted by Weyl ordering. Specifically take centered frequency differences of the Wick generating exponential at zero for each polynomial coefficient, pairing opposite frequencies for Hermiticity. The commutators divided by three converge to R in the real metric because the two-word kernels with their linear commutator factors are entire, so mixed finite differences converge to the mixed derivatives. Fix the mesh before taking either limit.

Implement each such generator F by exp(−i H² F) before the three pointers with the same frame averaging and posterior as CK2144. The finite-word proof of RC2145C still applies: within each left and right word combine frequencies with their ordered scalar phases retained. Absolute sums with polynomial length weights converge. The real covariance of an independent basis of fields is uniformly positive by faithfulness. Phase, response and covariance parameters are smooth across the bath. Thus the same derivative bounds as CK2144E hold, including derivatives of word phases (at most quadratic length cost). The limiting worst risk is on the base sphere for small H for each fixed mesh.

In the limiting word calculus the transformed estimator differs from g(X) by H⁴ Q_i+O(H⁶), Q_i=i[F,X_i]/3. To see the risk coefficient explicitly use the quadratic risk identity of WE2143D in expectation form. The linear residual on a fixed Fourier word is H⁴ times its pairing with R plus O(H⁶) by D, and the same holds for polynomial insertions by frequency derivatives. Replacing the trial by g changes the residual by O(H⁶). Expand the transformed estimator through H⁸ using the amplitude series and the Taylor polynomial of g through degree seven. The omitted terms are O(H¹⁰) in first and second moment norms by Gaussian moments of the shifted polynomials and the factorial word bounds (the Taylor error is bounded by C H¹⁰ |X|⁹). Each of the H⁶ and H⁸ correction terms is a finite polynomial-word combination and therefore pairs with a residual of order H⁴. The quadratic cost of the change is H⁸‖Q‖²+o(H⁸). The gain coefficient is consequently

    2⟨R,Q⟩−‖Q‖² = ‖R‖²−‖R−Q‖².

Taking arbitrarily fine fixed meshes proves A with C–D. The mesh need not be uniform in n or H.

## CR2146G · NUMERICAL · Independent two-species check
Restrict species to x=L/√a and p=D/√w. Their ordered covariance is i r with r=√(w/(4a)). In these standardized fields use vector Wick polynomials U=:x |p|²+2p(x·p): and V=:x |x|²:. By B the functional equals −√a w/180 times classical Wick pairing with U. The [exact contractions](checks/control.py) give the real Gram entries 90(1+2r²), −90r² and 30 respectively. Thus projecting on this pair already certifies

    ‖R‖² ≥ a w² / (360 (1+2r²−3r⁴)).

The central solve and rounding bounds are RC2145G's. The denominator increases on the checked interval for r². [Output](experiments/control.txt) gives lower bounds 70583 and 97345 in units of 10⁻¹² at .90 and unit capture, over 2.16 times the single-triple supremum in both cases. These are lower bounds on the solved coefficient, not its full numerical evaluation.

## CR2146H · OPEN · Next decision
Enclose the full species inverse, audit the cycle-to-word and primitive arguments independently and price control amplitudes. The theorem does not imply measurable advantage at 100000 shots. Independent priority remains open.
