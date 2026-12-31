# CLOSED · Exponential exact memory cost in total counts

## Record check

[Attribution](../phase-208-source-attribution/FINAL-MEMO.md), [one-port capture](../phase-200-occupied-line-loader/FINAL-MEMO.md), [sources](bibliography/), [finite sign check](checks/). Route 208-1 reopens with a resource cut. Priority OPEN.

## RFM1 · PROVED · A strictly positive cross kernel

On the free chiral line in arrival time, let the angular-frequency covariance be F(ν)=1/(1+exp(βν)) for any fixed β>0, or the negative half-line projector at zero temperature. Choose m orthonormal earlier modes supported on a compact subset of negative times bounded away from the cut at zero. Use their unitary reflections t↦−t, without complex conjugation, as later modes. In the corresponding ordered basis the covariance has the form

    [ A     iB  ]
    [−iB    I−A ]

up to a common sign of i, with B strictly positive. Indeed reflection reverses frequency and F(−ν)=1−F(ν). The earlier-to-later block in positive distances x,y from the cut has, up to phase, kernel

    k(x+y) = 1/[2β sinh(π(x+y)/β)]
           = (1/β) Σ_{j≥0} exp(−(2j+1)π(x+y)/β).

For the Fourier inverse with exponential exp(iνs), s>0, integrate F'(ν) exp(iνs) along a rectangle of height 2π/β. The vertical sides vanish by exponential decay. Periodicity gives the factor 1−exp(−2πs/β) on the real integral. At iπ/β the derivative has double pole coefficient 1/β with no simple term, so the residue after multiplication is i s exp(−πs/β)/β. Divide the resulting integral by −2π i s to obtain the off-diagonal kernel. At zero temperature use the damped half-line integral as in CSW1, giving k(s)=1/(2πs).

The thermal series represents a sum of positive rank-one forms. If a linear combination f of the earlier modes has zero quadratic form, its integrals against exp(−πx/β) times all powers of exp(−2πx/β) vanish. On the compact distance interval the change of variable is one-to-one and the weight strictly positive, so polynomial density forces f=0. The zero-temperature kernel has the corresponding positive Laplace integral over all decay rates. Vanishing almost everywhere in the rate implies vanishing everywhere by continuity and gives the same density argument. Also 0<A<I: this follows at positive temperature from the symbol, and at zero from the entire Fourier transform of a compactly supported nonzero function, which cannot vanish on a half-line.

## RFM2 · PROVED · Full rank at every finite cut

For subsets I,J of the m indices let R(I,J) be the expectation of the product of early occupations on I and late vacancies on J. Expanding the vacancies and using Wick determinants amounts to replacing the selected late rows of the compressed covariance by rows of identity minus covariance. Thus

    R(I,J) = det [ A_I       iB_IJ ]
                 [ iB_JI     A_J   ].

In particular the two off-diagonal signs now agree. Write E_I for coordinate inclusion, B_IJ=E_I* B E_J, and H_I=B^(1/2) E_I A_I^(−1) E_I* B^(1/2), taking H_empty=0 and empty determinant one. The Schur complement and det(I+UV)=det(I+VU) give

    R(I,J) = det(A_I) det(A_J) det(I+H_I H_J).

The last determinant equals the sum over k=0,...,m of the Hilbert–Schmidt products of exterior powers ∧^k H_I and ∧^k H_J: expand the determinant in principal minors, use multiplicativity and Hermiticity, with zeroth power scalar one. This is a Gram matrix. It is strictly positive definite. In any nonzero dependence take the largest subset size k with a nonzero coefficient and look at exterior degree k. Smaller sets vanish. For sets of size k the vectors there are nonzero multiples of rank-one projectors onto (∧^k B^(1/2)) e_I. These underlying vectors form a basis by invertibility, so their outer products are independent by inverse congruence. This contradicts dependence, including k=0.

Group m=2n modes into n pairs on each side, with disjoint windows and matching reflected groups. Retain only total charge per pair. Summing subset rows with a prescribed vector of cardinalities per pair gives the product of binomial coefficients of early total counts. The identical column aggregation uses late hole counts. The aggregation has 3^n disjoint nonempty row supports and therefore preserves strict positivity on this smaller space. The binomial functions of a count in {0,1,2} form a basis by triangularity. Reversing the order of late windows only permutes columns. Hence the actual early-versus-late probability table of total counts has rank exactly 3^n. The [rational example](experiments/reflection.txt) tests row signs and aggregation in a finite covariance model; it is not used for continuum strictness.

## RFM3 · PROVED · Operational memory lower bound

Allow independent fresh isotropic quasifree registers and exact equal transmission η>0 within each pair as in OLL1. On each occupation the pullback is η n + (1−η)p I, with p the register occupation. Products on distinct modes transform by substitution since the independent diagonal ancilla modes remove every unmatched term. Hence the count-binomial basis transforms triangularly with diagonal 1,η,η² per pair. Further independent equal analyzer loss acts in the same way. Parameters may differ by pair. Charge-preserving gates and rotations before analyzer loss do not affect totals. Thus the rank result survives these controls. It does not presume that the overlapping loader of CHO2 implements exact reflected rows.

A sequential replacement with only a d-dimensional quantum system bridging the cut factors the probability of past and future strings as tr(σ_past E_future), with subnormalized conditional states and effects of the entire future experiment. The real space of Hermitian matrices has dimension d². Therefore d≥3^(n/2). A purely classical replacement requires at least 3^n distinct states, and a hybrid with b classical labels and quantum dimension d per label requires b d²≥3^n. These bounds count all shared randomness, retained records and pre-distributed correlations crossing the cut. A free clock may specify the schedule, but may not store past-dependent information. A product substitute already fails at n=1.

The result concerns exact simulation. A nearly singular table can have full rank at arbitrarily small nonzero transmission or very high temperature. No finite data precision or uniquely fermionic attribution follows. Next price approximation by an explicit small-memory substitute.
