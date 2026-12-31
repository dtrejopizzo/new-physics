# A spectral obstruction independent of branch alignment

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827I](PAIR-TRACES.md) with unrestricted complex missed vectors per donor, using [PD1815A–B](../phase-1815-pooled-deficit/FINAL-MEMO.md) and the external discount in [TRACE](TRACE.md). The pinching argument, batch averaging and symmetric interval were selected after analysis. [Regression](checks/spectral_donors.py), [output](experiments/spectral_donors.txt).

## AP1827AX · PROVED · Optimized row majorant
Use the disk center, η=4/5, rank 2N missed projection and arbitrary passive geometry of TRACE. For each four-mode diagonal compression Q define

    α=43/25,  W=w(Q),  w(x)=x/[α+(5−α)x],
    Z=P_A W P_A + P_B W P_B,   f(z)=z/(1−5z),   D=Tr f(Z).

The two branch projections sum to identity. Use infinity at z=1/5. Each normalized directional information, hence also the mean J, is bounded by the average of 2/(2+D) over sites.

### Proof
Use annihilator coefficient coordinates as in PD1815. For each donor i independently use any missed coefficient vector with local part v_i. Its least exterior squared norm is v_i* (Q⁺−I) v_i on ran Q: the map from the missed space to local coordinates has product with its adjoint Q, so the minimum-norm lift is its adjoint times Q⁺v_i. Different rows need not be orthogonal. Conjugate coefficients in the dual as in PD1815A.

For i in branch L write E=P_L. The pairing in units h is the real part p of the sum of diagonal coefficients. Project the two intact swap entries onto Hermitian columns. For real branch traces their cost is p²/2. For general traces the imaginary difference contributes a nonnegative extra cost. Distinct moved and single transitions cost at most five per squared opposite-branch coefficient by PD1815B. Across sites use the orthogonal C discount α from TRACE, valid for arbitrary complex coefficients by the wrong-branch rule. Thus the remaining row cost majorant is

    v_i* H_L v_i,   H_L=α(Q⁺−I)+5(I−E)

as a form restricted to ran Q. Site representatives are orthogonal by the same charge accounting. With p=1 the minimum sum of these row costs is the reciprocal of the sum of e_i* H_L⁻¹ e_i with inverses extended by zero off ran Q. This follows from weighted Cauchy–Schwarz, taking rows proportional to H_L⁻¹ e_i with a common real factor. Each diagonal is real, so the imaginary cost vanishes. If a null direction exists it lies in branch L at eigenvalue one of Q and can supply the entire pairing at zero row cost by using its rank-one projection. Zero Q supplies no pairing.

On ran Q the form is W⁻¹−5E with E compressed. Factoring out W⁻¹/² and summing the geometric series gives E H_L⁻¹ E = f(E W E) on L. Convergence holds unless E W E reaches 1/5, precisely the null case above. Summing gives D. The site loss from the optimized scalar multiplier is (1/2)/(1/2+1/D) as in TRACE. This is exact optimization of the stated majorant, not of the Fisher information.

## AP1827AY · PROVED · Worst orientation for this certificate
Order the eigenvalues w₁≥…≥w₄ of W. Then

    D ≥ 2 f((w₁+w₄)/2) + 2 f((w₂+w₃)/2).

Indeed Z=(W+SWS)/2 with S=P_A−P_B. Minimize Tr f((W+U W U*)/2) over all unitaries. If necessary first scale W by a factor below one. At a minimum, writing V=UWU*, variation by conjugation of V yields [V,f'((W+V)/2)]=0 by cyclicity and arbitrary skew-Hermitian generators. Differentiation under the trace follows from the convergent power series. Since f' is strictly increasing on this interval, V commutes with W. In a common eigenbasis the minimizing permutation pairs the largest with the smallest by convexity: swapping two similarly ordered partners cannot increase the sum, by integration of the increasing derivative. Reverse order is attainable by choosing S to exchange eigenvectors 1,4 and 2,3, since this involution has two signs of each kind. Scale back by monotone limits. This is an orientation extremum for one compression, with no assertion that every collection of local orientations is globally feasible.

## AP1827AZ · PROVED · Sharp symmetric window for the row test
Let u be the arithmetic mean of all 4N eigenvalues of the local W matrices. Jensen first gives D≥4f(Tr W/4). The resulting upper function g(v)=(1−5v)/(1−3v) is decreasing and concave, so another Jensen step gives J≤g(u). Thus a gain requires u<2/15. This condition uses arbitrary spectra and branch bases, including nonaligned sites.

If every local Q has spectrum in [a,1−a], 0≤a≤1/2, the mean of all local Q eigenvalues is 1/2 by rank. Concavity of w places it above its endpoint chord, so

    u ≥ (w(a)+w(1−a))/2 = (1075+4100s)/(2(5375+6724s)),   s=a(1−a).

At a=1/2 use the constant spectrum. Hence 34604s≥5375 suffices for J≤5/9. At a=1/5 one gets J≤35389/64239, strictly below 5/9.

Sharpness for this test follows using two copies. Choose Q with blocks I/2 on both branch diagonals and (1/2−a)I on the cross block. Use Q and I−Q as site diagonals and √s I as the intersite block. Squaring gives the same projection, of trace four. Both pinched W matrices are scalar at the chord mean, attaining both Jensen comparisons. At a=1/5 the earlier paired D is only 2500/1813, below 8/5, whereas the optimized D is 57700/35389. At a=19/100 the optimized row bound exceeds 5/9 on this dilation. This is a limit of the certificate only. No physical gain follows.

The example is not restricted to matched plus omissions: Q has rank four for interior a. The unresolved region includes highly polarized local spectra. Next test whether D and V lowering rows can be included without losing the branch orientation comparison.
