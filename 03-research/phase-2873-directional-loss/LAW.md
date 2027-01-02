# A uniform gap from two-sided occupation constraints
## Record check
[Design](DESIGN.md), [screen](bibliography/), [loss](../phase-2872-loss-envelope/LAW.md), [thermal contrast](../phase-2868-signal-price/LAW.md), [energy](../phase-2871-burst-contrast/LAW.md). Reopen 2872-7 by bounding both signs of the measured deficit. The result is uniform on the whole aperture class, including responses near the extremal plane. It uses small compressed contrast and loss. It does not isolate an additional penalty attributable solely to the Fermi sea. Bias chosen by rational scan.

## DL2873A · CONDITIONAL · Class and claim
Use two gauge-invariant quasifree endpoints with 0≤C±≤ηI, 0<η<1. Let Δ=C₊−C₋ have eigenvalues p,−n with 0≤p,n≤L≤η, L>0. A common sea plus one orbital per endpoint has this inertia, including zero eigenvalues. Let t=|y|<1 in the LE2872 mixture. Define k=(1−η)/L and ξ=1/(1+k). Then

    J(y) ≤ ||Δ||₁ / [(1−t)(2−ξ+ξt)].

Here ξ is a comparison coefficient, not the physical efficiency. When L=η this recovers LE2872. When L<η the bound improves strictly for nonzero contrast. No positive lower bound on either covariance is required.

## DL2873B · PROVED · Two-mode inequality
In the covariance difference basis let C=C₊ have diagonal a,b and off-diagonal z. Write P₁,P₂ for the two coordinate projectors. Then

    C−det(C)I ≥ (1−η)(bI−P₁),
    det(I−C) ≥ (1−η)(1−b).

The second inequality follows from (I−C)⁻¹≤I/(1−η) by its first diagonal element. For the first fix the eigenvectors. The difference is separately affine in each eigenvalue on [0,η]², so it is a convex combination of vertex matrices. At zero and ηI it is positive semidefinite by substitution. At rank one with eigenvalue η its diagonal is 1−(2−η)b, ηb, and determinant (1−η)²b² using |z|²=(η−b)b. The first diagonal is at least (1−η)². This proves the operator inequality even for complex z.

## DL2873C · PROVED · Both signs
Let N=ρ₋−ρ₊ and d=det C₊−det C₋=pb−n(a−p). Thus −ηn≤d≤pb. In the vacuum, one-particle and double sectors N equals p−n−d, dI−pP₁+nP₂, −d respectively. The vacuum difference is ≤p(1−b) since a−p≤1 and p−n−d=p(1−b)−n(1−a+p). If d≥0 take R=nP₂ supported on the single sector. By B, N≤R+pρ₊/(1−η). For d<0 let R have single block (n+d)P₂ and double weight −d. Again the same inequality holds since the remaining single block is nonpositive. Either R is positive with trace n or it is zero for n=0. Therefore N≤R+ρ₊/k. Interchanging the states and swapping the basis gives −N≤R'+ρ₋/k with R' positive of trace p. This argument needs no ordering between p and n.

## DL2873D · PROVED · Measured contraction
For measured probabilities a,b of plus and minus define V as total variation. On b>a write l=b−a. By C, a≥k(l−r)₊ for R weight r. LE2872C gives a deficit from the ideal normalized score contribution of at least γ(l−r)₊ with γ=(1−t)k/(1+t+2k). On a>b use the reversed inequality with R'. Summing gives

    (1−y²) I ≤ V−γ[(V−n)₊+(V−p)₊]
              ≤ (1−2γ)V+γ(p+n) ≤ (1−γ)(p+n).

Here γ≤1/2 and V≤p+n by the covariance trace comparison in SP2868D. Measuring the local logarithmic derivative proves A. For L<η the strict difference in coefficients follows by monotonicity in ξ. The margin vanishes relative to the original factor as t approaches one, so a uniform relative claim uses a compact label range.

## DL2873E · PROVED · Aperture and history
For the calibrated family, split K into central and exterior rows as in SP2868D. The central operator norm is at most √η and the exterior at most g=.000365. The incident covariance difference is a difference of contractions with central compression norm ≤.112072. Hence

    ||Δ||op ≤ η·.112072 + 2√η g + g² < .091

at η=.8. Take L=.091, ξ=91/291. This holds at every degree, across the entire thermal interval, and for every allowed burst. The corresponding factor relative to LE2872 is (2−η+ηt)/(2−ξ+ξt); it is increasing and below one throughout the paid labels t≤.96. No transfer assumes exact saturation of the Dirichlet bound.

## DL2873F · NUMERICAL · Risk
Use A in LE2872E with ξ in the denominator only, preserving actual transmission and source visibility .8 in all physical calculations. The [script](checks/control.py) checks the aperture cap and 420 vertex identities, repeats the padded BC2871 source computation and uses bias −.2955x. The [output](experiments/control.txt) bounds the score multiplier by .177388230. At expected mean pre-gate price ≤2.2 the covariance trace majorant is below .023105525 and the worst squared risk exceeds .00203874, above .002021337 for 100000 attempts even with collective adaptive readout. At 2.3 this certificate is inconclusive. Price is normalized and no additional per-attempt budget ceiling is imposed.

## DL2873G · OPEN · Attribution
The gain applies also to arbitrary backgrounds with the same caps. To identify a sea-specific effect, compare the actual endpoints with the same excitation columns and zero background at fixed receiver, checking whether adding the common covariance can either improve or degrade local score. Neither a universal direction of change nor sharpness of A for L<η is asserted.
