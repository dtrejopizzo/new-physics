# CLOSED · A spectral obstruction for the original phase encoder
## Record check
[Coverage](bibliography/). Reopen 1465-4. DERIVED throughout. One real quadrature at disk center on a known good load, with disclosure before measurement. No extra hidden sign.

## OP1466A · PROVED · Uniform deficit from a forbidden direction
In a finite full-rank charge block σ (unnormalized), let σL+Lσ=2σ' define the Hermitian score. Suppose a simple eigenvalue has unit vector u with squared overlap at most c<1 with every allowed normalized refined effect direction v. Write g for its distance to the remaining spectrum. For rank-one effects weighted by w, the score loss is the sum of w times ||√σ(L−x)v||² for classical scores x, by expansion and completeness. This is at least λmin(σ) times the weighted sum of spectral variances in v, by minimizing over real x. The variance as half the mean squared difference of independent spectral draws is at least g²h(1−h), h=|〈u,v〉|². Since Σwh=1 the loss is at least

    λmin(σ) g² (1−c).

For passive number counting with Slater ancillas and feedback, refine every branch to terminal occupations as in [1456](../phase-1456-passive-gap/FINAL-MEMO.md). Backwards, rotations preserve determinants, occupied projection contracts then reinserts an orbital, vacancy projects each factor, and fixing ancillas contracts then projects. Thus nonzero refined two-particle directions are simple wedges. They form a compact unit set by the closed minor equations. A nonsimple u gives c<1. Granting charge disclosure and arbitrary readout elsewhere only enlarges the bound by the other blocks' Fisher optima. Coarsening cannot increase information by Cauchy-Schwarz. Unrestricted number-preserving measurement attains the full value by resolving each score.

## OP1466B · PROVED · Occupied port reduction
Use lexicographic pairs of orbitals 0 through 3. Choose balanced amplitudes (1,s/2,s/2,−s/2,s/2,1)/2 with s=√2. Norm is one and Pfaffian zero. This is the determinant of (e0+(e2−e3)/√2)/√2 and (e1+(e2+e3)/√2)/√2. Apply orbital weights (1,−1,2,−2) with fifth root ζ to power j as in 1464, then phase θ on orbital 0 with mean phasor t real. Average j uniformly over 0,d. Cyclic shifts are passive rotations and negation conjugates the model, so d=1,2 cover every pair.

Mix each mode independently with identical gauge-invariant bath ports of occupation p by a splitter of intensity transmission λ, then apply vacuum efficiency η. Put a=ηλ, b=η(1−λ)p, q=b+a. Assume 0<b<q<1. Identical product baths are invariant under orbital rotations since their weights depend only on charge. In the occupied basis of each input determinant u the output is product with probabilities q on occupied and b on empty orbitals. For two detected particles with 0,1,2 occupied-plane hits the weights are b²(1−q)², qb(1−q)(1−b), q²(1−b)². Interpolating gives

    B=b²(1−q)² I + ab(1−q) dΓ(Z) + a² uu*,

where Z=UU* is the plane projector for skew amplitude matrix U, and dΓ sums the one-body action over both slots. Average B before θ over j. Its two diagonal blocks split by presence of orbital 0 give σ, its off-block entries give σ', by phase covariance. All blocks are faithful. With j fully known the spectator decomposition of 1465 A gives a mixture of two determinants in one common quadrature basis with weights (1±t)/2. Bath and loss preserve diagonality there, so passive counting saturates.

## OP1466C · PROVED · Both two-setting branches lose strictly
Take η=4/5, λ=p=1/2. Let f(X)=det(XI−L), D=adj(XI−L). If every simple eigenline were Slater, f would divide f' Pf(D e_i) for every column i. Indeed each simple root kills the Pfaffian, and at multiplicity m≥2 the adjugate vanishes by Hermiticity while f' has order m−1. Here Pf(v)=v01 v23−v02 v13+v03 v12.

This necessary monic division identity survives reduction modulo 41 with ζ→10 and s→17. The fifth cyclotomic field has unique quadratic subfield Q(√5) (cyclic group of order four and ζ+ζ⁻¹ solves x²+x−1=0), hence adjoining √2 imposes no further relation. Conjugate first by reversing j. Rational denominators are units and the score system is invertible modulo 41 by [exact elimination](checks/local.py), so localization and monic division commute with reduction.

The [certificate](experiments/local.txt) finds rank five at X=6,9 respectively. Left and right null vectors have pairing 9,38 respectively, so the derivative is nonzero by the trace of the rank-one adjugate. Right Pfaffians are 23,24, so a nonzero adjugate column violates the division identity in each case. Thus at least one simple spectral direction is forbidden in each physical model. Apply A. The modular roots themselves are not physical scores.

## OP1466D · PROVED · Genericity and limits
At fixed η,λ above, all but finitely many p in (0,1) retain both strict gaps. A nonzero remainder coefficient for each distance is rational in p with score denominator nonvanishing inside. Its numerator has finitely many roots. Likewise at fixed tested channel almost every posterior on any support of size at least two works: specialize to a pair on its closed face to show a nonzero numerator, then use iterated univariate root counting and Fubini on simplex coordinates. This gives no uniform gain near full disclosure. It does not certify a particular cold carrier, zero bath, or experimental budget. Next bound the forbidden overlap and spectral separation at independently calibrated continuum occupations and compare the resulting deficit with calibration error.
