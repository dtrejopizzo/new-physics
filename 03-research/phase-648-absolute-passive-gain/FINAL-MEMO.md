# CLOSED · Absolute two-port advantage and its energy cost

## Record check

[647-1](../phase-647-passive-amplification/FINAL-MEMO.md) reopens with absolute contrast. [Search limits](bibliography/README.md). The energy obstruction and separated sine pulses were added after the variational argument. [Exact constant checks](checks/absolute.py), [receipt](experiments/absolute.txt). Priority open.

## APG1 · PROVED · Sharp envelope

Keep PAM1's single sharp chiral sea in a unit time window and states cos(t)Ω+sin(t)Φ for a unit neutral one-pair vector Φ. Let M be the best local single-occupation probability slope in absolute value at zero, and M₂ the best two-plane event slope, including arbitrary joint POVMs. Then

    sup_Φ (M₂−M) = 1/(2√2).

The same supremum holds for fixed simultaneous counts plus classical processing and for finite mean energy with no common cap. At ±t the absolute contrast gain is multiplied by |sin(2t)| and equal-prior success gain by half that factor. The direction is allowed to vary in the supremum; both receivers always see the same states.

Fix a plane, diagonalizing the sea compression C there with occupations c,d. Let its covariance derivative R have diagonal x,y and off-diagonal z. Put j=dx+cy, l=(x+y)/2, r=√(((x−y)/2)²+|z|²). By PAM1's minor derivative the empty, one-particle and double blocks of the density derivative are j−2l, R−jI (up to transpose), j. Its half trace norm is

    max(|l|,|j−l|)+max(r,|j−l|).

Every measurement is bounded by this and counting in the eigenbasis of R attains it. A plane occupation already attains |l|+r. Subtracting that value leaves a nonincreasing function of r, so replacing z by zero upper bounds the possible gain. In that diagonal problem the four signed entries are j−x−y, x−j, y−j, j. Each individual entry has magnitude at most a|x|+b|y| where a=max(d,1−d), b=max(c,1−c). Sums of two entries give ±x, ±y or ±((1−2d)x+(1−2c)y), the last subject to the same bound. Thus subtracting max(|x|,|y|) gives gain at most (a+b−1) min(|x|,|y|), including for the original plane relative to M.

For a plane eigenmode u the centered occupation vector on Ω is the pair made of its positive and negative projections, of norm √(c(1−c)). The two such vectors are orthogonal since the plane diagonalizes C. Set α=|1−2c|, β=|1−2d|, q=(α+β)/2. Bessel's inequality for the real slopes yields

    x²/(1−α²)+y²/(1−β²) ≤ 1.

Endpoints have zero corresponding slope (nonzero interval modes actually have both frequency signs). By strict convexity of 1/(1−α²) on [0,1), gain is bounded by q√((1−q²)/2)≤1/(2√2). Equality in this last optimization requires q=1/√2.

## APG2 · PROVED · Continuum sharpness and divergence

Use the [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) Appendix A unitary representation of C on the whole window as multiplication by λ in (0,1) with Lebesgue measure. This is the negative-frequency sea compression (a Fourier sign reversal only reverses the spectral coordinate). Take two orthonormal modes on disjoint λ intervals shrinking to c₀=(1−1/√2)/2. Then c,d→c₀ and ||(C−c₀)u||→0 for either mode. Set Φ equal to the sum of the two normalized centered occupation vectors divided by √2. Thus x=√(2c(1−c)), y=√(2d(1−d)), and the event of any click scores (1−d)x+(1−c)y.

On the full local one-body space the derivative is the sum over modes u of

    (|(1−C)u⟩⟨Cu| + |Cu⟩⟨(1−C)u|)/√(2c_u(1−c_u)),

where c_u is the corresponding mean. This follows by restricting the full pair outer products. It tends in operator norm to one half times the moving plane projection, so M→1/2. The gain tends to the asserted value. Cutting both excitation frequencies off at finite positive lower and upper bounds and renormalizing approximates each Φ in norm, uniformly changing every event slope by at most twice the vector error. This proves sharpness with individually finite energies.

Conversely take near-saturating directions and near-optimal planes. The inequalities above force α,β→1/√2 and |x|,|y|→1/2 by compactness, strict convexity and saturation of the Bessel budget. Thus Φ approaches the signed sum of the two normalized pair vectors divided by √2 in norm (the real projection exhausts its norm). Also M−||R_plane||→0. The full derivative is consequently within o(1) of the signed version of the displayed sum; the compressed derivative on the plane is asymptotically diagonal, so M→1/2. Each column on an eigenmode u has diagonal entry of magnitude tending to 1/2. Its orthogonal component must tend to zero by the full norm bound. In the displayed formula this component is, up to sign,

    (1−2c_u)(C−c_u)u / √(2c_u(1−c_u)).

The other mode has zero contribution on u by plane diagonality. Thus both modes become approximate eigenvectors. They tend weakly to zero: any subsequential weak limit along converging c_u would be an eigenvector, excluded by the multiplication representation. Restriction from the finite window to any bounded frequency interval is Hilbert–Schmidt. Hence the normalized particle and hole factors lose all bounded-frequency mass, since their normalizing denominators stay positive. The same holds for Φ on every bounded total excitation energy sector by norm approximation. Its mean energy therefore diverges. A fixed finite energy cap strictly lowers the supremum. This argument does not give a rate.

## APG3 · PROVED · Finite-energy alternative

Take two width w=1/10 disjoint subintervals at opposite ends of the unit window. On each use √(2/w) sin(πu/w) for local coordinate 0≤u≤w, extended by zero, with a common positive-frequency modulation. Choose the least nonnegative carrier giving negative-frequency mass 1/4. Such a choice exists between 0 and 2π/w by continuity: the unshifted spectrum is symmetric and its second moment is (π/w)² by the weak derivative, giving the endpoint tail bound by Markov. The absolute frequency RMS after modulation is ≤3π/w.

The off-diagonal sea compression is bounded by w/(2π·.8)<.02 from the separated Cauchy kernel and the L¹ bounds √w. Diagonalize the plane, obtaining c,d in [.23,.27]. The derivative norm of every normalized combination is still ≤30π by disjoint supports. Use the normalized equal pair sum of APG2 in this basis. Its mean energy is at most

    30π(1/√.23 + 1/√.73) < 310

in ℏ/T units by Cauchy–Schwarz on each projected factor. The cross energy terms vanish by orthogonality of the opposite factors. On the entire frequency line the derivative interchanges the two orthonormal particle and hole pairs with weights 1/√2, hence M≤1/√2<.708 by compression. The any-click event needs no basis rotation since it is the complement of plane vacuum. It scores at least 2·.73√(2·.23·.77)>.866.

At t=±π/4 this gives success above 93.3% versus below 85.4% for every single local occupation, a gap above 7.9 percentage points. Each state has mean energy below 155 ℏ/T. For the continuous family |t|≤.03 the same event slope remains above .806 while all individual absolute slopes are below .768 by PAM3. These are ideal source and capture statements. The projected particle and hole spectra are not compactly supported. The detector envelopes have finite RMS bandwidth, not a hard frequency cutoff.

## OPEN

Find a quantitative frontier at fixed energy, include state synthesis, finite efficiency and nuisance calibration, and test continuous estimation risk. This is not a comparison with every signal-subspace architecture. The special 645 source remains separate.
