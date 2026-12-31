# A finite-sample separation against the five-mode phase witness

## Record check

[Design](DESIGN.md), [GU–GV](SHARED-ROW.md), [GQ](REFERENCE-LOSS.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). GU excludes endpoint randomization at fixed ports. Compare instead with an independent allocation at identical five retained modes per two sources. The calibration interval, weights and prior were chosen during analysis. Priority OPEN.

## AP1827GX · PROVED · Full output information

Take the two independent disk sources of GU. Use its exact fixed collection s,d,b,c,r. Allow arbitrary measurements on the collected state before any trigger or basis choice. The second source has lost its e orbital entirely. Tracing it deletes the logical off-diagonal, so that source is a parameter-independent auxiliary state. In particular the phase witness does not establish pooling of two independent phase signals.

Write η for common vacuum transmission, u=η/2. Move uniform loss after collection. Before loss the first source contributes exactly one particle on a₁,c and a flag d whose two values select opposite signs of the transverse coherence. Indeed its other orbital is b₁ or e₁, resolved in their sum/difference basis, with the difference output traced. The second contributes exactly one particle on p,r with relative sign selected by whether b is occupied. Both flags are diagonal even in the full output because the complementary flag modes were traced. Thus conditioning on d,b costs no information. Each detected flag independently gives coefficient 1 with probability u and −u/(1−u) otherwise, by averaging over lost positive flags. Call the coefficients v,t respectively. The conditional particles before their own loss have densities

    [1, v(x−iy) ]/2      [1, t]/2
    [v(x+iy), 1 ]        [t, 1]

on a₁,c and p,r. Relative signs use the order in GU. The flag probabilities are parameter independent.

### Exact block calculation

Put j=u² and h=u(1−u). In ordered modes s,c,r and pairs sc,sr,cr the single and pair sectors at the center are

    [u−j,  0, ht/√2]      [ j/2, 0, −jt/√2]
    [  0,u−3j/2,  0]      [   0,j/2,     0]
    [ht/√2,0,u−3j/2]      [−jt/√2,0,     j].

The x derivatives have only symmetric entries linking index two to indices one and three. Their two entry lists are v(h/√2,jt/2) and v(−jt/2,j/√2). To derive these, the four input pairs a₁p,a₁r,cp,cr project to 0,sr/√2,−sc/√2,cr. Push the product density through these columns with factor η². Subtract the resulting pair one-body marginal from the projected one-body matrix with diagonal u and entries sc=uv(x−iy)/√2, sr=ut/√2, cr=0. No higher sectors occur and the vacuum is constant. Rotating c changes the transverse phase while fixing the center, giving the same information in every unit direction.

For an isolated middle diagonal with neighboring 2 by 2 block, let the sum of that block and the middle diagonal times identity be H. With derivative couplings w, the SLD couplings are 2H⁻¹w by the anticommutator equation and the information is 4w*H⁻¹w. The sums are positive definite at η=4/5 even when a sector has a kernel. For (s,c,r) the first summed diagonal is 2u−5j/2=u at this efficiency only. Averaging both sectors over both flags gives directional information

    F_full = 498808/1443825.

Recording s occupation first removes the entries changing s occupancy, leaving the single cr and pair sc,sr slopes. Their combined information is (6/25)v²t² at this efficiency, averaging to 8/75. This is the optimal directional information with the residual quantum state available. Neither number assumes a common optimal measurement for both axes.

## AP1827GY · PROVED · Lower bound even with collective decoding

Use n=50000 independent pools and squared Euclidean disk loss. Even with known η=4/5, every estimator on the complete GU outputs has worst-case risk above 106/1000000.

The output is affine in θ since the second source coherence was traced. On the center support write S_θ(H)=(ρ_θ H+Hρ_θ)/2. For radius r<1 positivity at both unit endpoints gives (1−r)S₀≤S_θ≤(1+r)S₀ in Hilbert-Schmidt form. Common support follows from the same order on states. Writing the relative perturbation as A=S₀^(−1/2)(S_θ−S₀)S₀^(−1/2), the mean of (I±A)⁻¹ equals (I−A²)⁻¹≤I/(1−r²). Thus the mean directional SLD information at opposite points is at most F_full/(1−r²), since the derivative is constant. Product SLDs add by centering and measured information is bounded by SLD information by Cauchy-Schwarz.

Take independent prior coordinates of density 15(1−x²/b²)²/(16b) on [−b,b], b=3/25. This square lies inside the disk. Direct integration gives prior information 10/b² per coordinate. The error in each coordinate has expected product one with the joint data-prior score by integration by parts (the density vanishes at the endpoints). The prior and conditional scores are orthogonal. Cauchy-Schwarz and prior symmetry therefore bound the sum of mean squared errors below by

    2 / [n F_full/(1−2b²) + 10/b²] = 35056071/323927246875.

This lower bound applies to the minimax problem with unknown common η in [.79,.81] as well, by taking its fixed .8 subexperiment.

## AP1827GZ · PROVED · Independent passive upper bound

Use three ports on one source and two on the other, no cross-source mixing. Choose a uniform independent coordinate i on each source and each trial. In the (a,c) and (b,e) rail pairs use balanced bases whose relative phases sum to 0 or π/2. The signs A,D of the two occupied ports before loss then have probability (1+AD θ_i)/4 by expanding the ab and ce amplitudes. For the second source independently reverse one sign convention with a fair sign S, giving (1+AD S θ_i)/4. Let I,J be independent Bernoulli(η) survival indicators in each source. Write q=.8 for a fixed design constant, never the unknown efficiency.

* Three ports. Observe IA (both first ports) and B=J 1{D=+1} (one second port). Form h₃=IA(2B−q) and H=2IB, where I=|IA|.
* Two ports. Observe C=I 1{A=+1} and B=J 1{D=+1}. Form h₂=S(2C−q)(2B−q).

Let X=h₃ e_i+h₂ e_l with the two respective random coordinate vectors. For m=η(2−η)+(η−q)² summing the signs and loss indicators gives, conditional on each chosen coordinate,

    E h_j=η² θ_coordinate,     E H=η²,     E(H h₃)=(2−q)η² θ_i,
    E h₃²=ηm,    E h₂²=m²,     E H²=2η².

Indeed each port indicator has marginal η/2 and the independent sign reversal averages out the second source correlation in the squared statistic. The first statistic multiplied by H selects A with D positive and both particles surviving. Averaging axes gives E X=η²θ. Independence across sources gives

    E||X−Hθ||² = ηm+m² + [η⁴/2+2η²−2(2−q)η²−η⁴] ||θ||².

The bracket is negative throughout the interval. Project ΣX/ΣH onto the disk, returning zero at zero denominator. On ΣH≥.95nη² bound the numerator error by its unconditional second moment n(ηm+m²) after squaring, divided by (.95nη²)². Otherwise squared error is at most four. Since ΣH/2 is binomial with mean nη²/2 the bad probability is at most exp(−nη²/1600)<10^(−8). This follows by applying Markov to the negative exponential with tilt −log(.95), using 1+x≤exp x and .05+.95 log(.95)≥.05²/2.

Using η≤.81 for numerator bounds and η≥.79 for the denominator gives uniform risk below 99/1000000. This estimator prices the common loss nuisance from its own record. No control drifts, dark counts, gate costs or interacting baths are modeled.

### AP1827HA · NO-GO · Receiver comparison

The independent design strictly beats even the minimax risk of the full GU collection at this budget and calibration interval. The conclusion also holds at η=.8 alone. It does not decide other five-mode planes, the general pooling frontier, or the utility of GU for detecting conditional coherence.

[Exact checks](checks/five_risk.py) · [Output](experiments/five_risk.txt). The direct determinant expansion independently checks the pair signs. The estimator enumeration checks the scalar moments at endpoints and center. An initial assertion doubled E(H h₃) by confusing a coordinate contribution with a doubled random-axis estimator. The final vector calculation includes the axis average once. No fit to simulated outcomes is used.
