# One unavoidable filled port limits the whole diameter experiment
## Record check
[Screen](bibliography/), [VE2775](../phase-2775-vacancy-envelope/LAW.md), [CO2773](../phase-2773-coherence-price/LAW.md). Reopen 2775-7 by moving a common channel before the frame selection. The intermediate particle number sectors must be retained even when the original added excitation was a single electron.

## FL2776A · CONDITIONAL · Access
Keep VE2775A with η=4/5, sharp sea first. Write R=ηA, P=I−R, U=√η P^(−1/2)B, H=U*U. In the auxiliary vacuum-plus-particle experiment the particle vectors are U(1,±i)ᵀ/√2. At midpoint the vacuum probability is v=1−tr H/2. All real coordinates below use the conjugate-reflection real form. We bound information per accepted copy before applying the common paid calibration factor.

## FL2776B · PROVED · Channel order
Let g be a real unit vector and 0<λ<1 with λgg*≤R. Set T=(I−λgg*)^(1/2). The filled-port channel with transfer T sends a covariance K to TKT*+I−TT*. It mixes just g with a filled fermionic slot. Follow with transfer C=P^(1/2)T^(−1) and another filled input. This is a contraction since P≤T² implies C*C≤I. The product transfer is P^(1/2), and the noise telescopes to R even without commutation. Applying to each quasifree endpoint and then selecting any frame gives exactly the original state by VE2775B. The mixture follows by linearity. Hence the intermediate state dominates every allowed readout by pullback of effects. Any modes outside span(U,g) at that stage are vacuum.

Choose u the second column of U, q=〈u,Ru〉, n=||Ru||², g=Ru/√n, λ=n/q. Cauchy–Schwarz on R^(1/2) gives the required order. Since R≤ηI, λ≤η. Positivity of n and q is checked below. No inverse of the gapless sea is used.

## FL2776C · PROVED · Sector decomposition
Put h=U*g, H₀=H−hhᵀ, t=1−λ, L=√t I+(1−√t)gg*. For input particle w, split it into its g component and perpendicular part. Rotating g with the filled slot by a determinant-one real rotation leaves double occupation unchanged. With the ancillary slot still occupied the remaining vector is Lw. With that slot empty it is √λ g∧w up to a common sign. Vacuum input yields vacuum with probability t and g with probability λ. The global ordering sign in the second branch has no effect because the input is number invariant.

Thus sector zero is constant. Sector two is a subnormalized pure-endpoint mixture with Gram λH₀ (wedge removes the parallel component). Its information contribution is 2λ det H₀/tr H₀ by VE2775C. Sector one at coherence x is

    D (I+xJ) D*,   D=[LU/√2, √(λv) g],   J=Y ⊕ 0,

where Y is Pauli Y. Its real Gram M has top block (tH+λhhᵀ)/2, last column above the diagonal √(λv/2)h and last diagonal λv. No renormalization of sectors is made. The two varying blocks have constant trace because the skew derivatives have zero trace against real symmetric Grams.

## FL2776D · PROVED · Exact one-sector cost
Work on the three-dimensional span where D is invertible, as certified by positive H₀, t and λv. Write the symmetric logarithmic derivative as D^(−*) X D^(−1). The score equation becomes

    X M^(−1) + M^(−1) X = 2J.

For a vector z let [z] denote cross product by z. For real symmetric N, [z]N+N[z]=[(tr N I−N)z], by checking diagonal N and rotating by a proper orthogonal matrix. Thus with N=M^(−1), X=i[z], J=i[e₃], one has z=2(tr N I−N)^(−1)e₃. The contribution tr(JX) equals 4 times entry 33 of that inverse. The metric is positive since each eigenvalue is a sum of two positive eigenvalues of N. Adding sector two gives an upper bound for the original experiment, not an attainable receiver. If λ=0 this inversion is invalid and the original VE2775 bound must be used. A singular H₀ likewise requires restriction to support.

## FL2776E · NUMERICAL · Infinite aperture-mode calculation
Let G=B*B and F=B*AB. Since U*RU=H−ηG and U*R²U=H−ηG−η²F, q and n are the respective second diagonals and h is the second column of H−ηG divided by √n. The [replay](checks/control.py) uses the [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) raw moments with weights 1, λ_spectral and 1/(1.25−λ_spectral). For the middle weight the moment generating function is (1+z) times half the unweighted function, by beta integration, hence coefficients 1/2,1/2. Interval inverses use adjugates with positive denominator checks. The [output](experiments/control.txt) encloses λ near .541266, sector one near .128817 and sector two near .056106. Their sum is below .18493. No discretization of the selected plane or assumed real symmetry of the detector enters this bound.

## FL2776F · PROVED · Consequence and thermal transfer
For this diameter at zero temperature the ratio to ideal signal-plane information is below .18493/.17810<1.039 by CO2773D. This includes arbitrary finite complex frames at the same uniform attenuation, since the intermediate experiment precedes every selection. On independent copies the same product-score argument and common-bias submodel as VE2775C apply. For any fixed two-mode frame, VE2775E adds at most 6η(b+2s) to the sharp bound, yielding below .18954 through θ=1/75. Relative to CO2773E this is below 1.07, with the same 22500 d calibration factor. The warm extension here covers two-mode information and does not claim this continuity constant for arbitrary mode count.

## FL2776G · NO-GO · Scope decision
A ten-percent relative information improvement over the complete ideal signal plane is impossible in the stated cold two-mode family. This threshold is a diagnostic, not a redefinition of the macroscopic goal. It does not compare with a slew-limited signal-plane implementation. The bound neither excludes other packets nor controls resources with access to the discarded ports. Further polishing this particular design cannot resolve IV. Next test whether changing the source can escape the filled-port ceiling at fixed band, aperture and attenuation with a nonvanishing absolute signal.
