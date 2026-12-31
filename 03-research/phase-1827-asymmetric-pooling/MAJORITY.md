# A sharp three-output law for arbitrarily many disk sources

## Record check

[Design](DESIGN.md), [GJ](FINITE-ANGLES.md), [GA](POOLED-FIBRES.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). The earlier rank table optimizes a single source. Here the retained plane can cross all sources. The majority extension and the two-axis flag estimate arose after design. Priority OPEN.

Use the center of the common equatorial disk with N independent four-rail sources, vacuum efficiency η=4/5 and passive collection. Write W=tr F/(2η²)=NJ for the sum of directional SLD informations in bank units. Reduce to a literal k-plane on the source space before uniform loss by removing empty extensions as in 1819. Any subsequent fixed contraction only decreases information. All bounds below concern the entire retained quantum state.

## AP1827GK · PROVED · At most two outputs

Ranks zero and one are blind since the one-body density before loss is I/2. At rank two the double probability before loss is affine q(θ) by [GA](POOLED-FIBRES.md), and the single sector is (1/2−q)I. Thus 0≤q≤1/2 and its gradient length s is at most min(q₀,1/2−q₀) at the center. After loss the four probabilities are

    η²q, η/2−η²q, η/2−η²q, 1−η+η²q.

The Fisher trace is η⁴s² times the sum of their reciprocals. At zero probability omit a constant zero cell. For each affine denominator the bound using s=min(q₀,1/2−q₀) peaks at 1/4, since x²/(a+bx) is increasing for a≥0 and positive denominator, using distance x from the nearer endpoint. Hence W≤25/72, attained by the single-copy balanced receiver of 1819.

## AP1827GL · PROVED · Majority decomposition at rank three

Let L_i be the three output rows restricted to source i before loss and a_i≥b_i≥c_i the eigenvalues of L_i L_i*. Put

    w_i=a_i b_i+a_i c_i−b_i c_i.

We prove W≤(5/6) Σ w_i ≤5/6. The state decomposition is proved here and its Fisher estimate in GM below.

First the squared amplitudes of the normalized exterior product of the three output rows define a probability distribution on triples of input coordinates. The generating polynomial for the number in site i is det(I+(z−1)L_i L_i*) by Cauchy-Binet. Thus probability of at least two there is ab+ac+bc−2abc=w_i+2bc(1−a), dropping indices. These events are disjoint. In particular the weights sum to at most one.

### Moment identities before loss

For a single four-mode source, let ρ be the determinant-pair disk state on exterior degree two. Its second normal moment is ρ and the centered correction is ρ−I/4. Its third logarithmic moment vanishes. Indeed the product of I/2 with ρ in the wedge convention of GA is I/4 on triples (one complete branch per triple, opposite coherences killed), and (I/2) cubed divided by three is I/4. The raw third moment is zero. By GA the collected pair moment Q and triple probability p satisfy

    Q=I/4 + Σ (∧²L_i)(ρ−I/4)(∧²L_i)*,
    p=tr Q/2−1/4.

In the three-mode hole basis the exact pair sector is R=Q−pI. The single sector is its transpose under the fixed signed hole identification. Indeed the one-body marginal of the pair sector is tr(R)I−Rᵀ, and the full one-body density is I/2. The vacuum and triple probabilities both equal p, with tr R+p=1/2.

### Positive normalized components

Factor L_i through a three-plane followed by a square map with squared singular values a,b,c, completing zero rows orthogonally if needed. On the intermediate plane the compressed pair state has trace 1/2 because precisely one mode was omitted and its occupation is 1/2. Thus four times the compressed correction equals C=2σ−I with σ a density on three pair coordinates. Write D for the exterior square of the square map. Its squared singular values are ab,ac,bc. Put Z=DCD*. The isolated component with Q=(I+Z/w_i)/4 is physical throughout the disk. To see this it suffices to show

    tr Z ≥ −w_i,       tr Z−2⟨v,Zv⟩ ≤ w_i  for every unit v.

The first follows from tr σD*D≥bc. For the second let H=D*(I−2vv*)D have eigenvalues x≥y≥z. Then tr CH≤x−y−z. Rank-one interlacing gives y≥bc. Also x−z≤ab+ac by bounding the two extreme Rayleigh quotients in absolute value by the corresponding quadratic forms of D*D on two orthogonal vectors. This proves both inequalities, which are exactly positivity of p and R. When w_i=0 the exterior map vanishes.

Consequently the actual pre-loss state is a mixture of these components with fixed weights w_i and the remaining weight on the constant maximally mixed three-mode state. This construction uses positivity of a disk of density matrices. It does not assert a passive implementation of each component.

## AP1827GM · PROVED · Two-axis contraction for the three-mode family

For any affine positive family of the displayed form, put t=2p and M=2R, so tr M=1−t. The pre-loss density consists of two copies of the scalar t/2 and two copies of M/2 up to the hole transpose. Use t also for its center value and g for its gradient. Then |g|≤min(t,1−t).

### Conditional information

The affine state t⊕M on the disk is the image of the equatorial qubit by a completely positive map. Here is a finite proof. Write it on the circle as A+zB+bar(z)B*. A positive block matrix with diagonal sum A and upper block B exists. Indeed the cone of such pairs is closed by the trace bound on positive preimages. A separating dual test would have positive block matrix with equal diagonals Y and off-diagonal Z, pairing by tr YA+2 Re tr Z*B. Positivity forces Z=√Y K√Y for a contraction K by the block quadratic inequality on the support. Every contraction is a convex combination of unitaries by singular value decomposition and averaging diagonal signs. Spectrally resolve each unitary. The pairing is then a sum of positive tests of the circle polynomial at phases, ruling out separation. Factoring the positive block matrix gives a completely positive map on the equatorial input with this polynomial as output (choose the off-diagonal convention for z and multiply the blocks by two). Its diagonal block traces may differ. For the following argument trace preservation away from the equator is unnecessary.

More precisely, apply that construction just to M. For the resulting map let its effect be E=hI+u·σ with h=1−t and transverse entries −g up to axis convention. Factor the map into filtering by √E and a trace-preserving channel on its support by dividing the Kraus operators on the right by √E there. For h>0 the normalized conditional state τ=M/h at the center, continued as M(θ)/tr M(θ), has directional SLD information at most

    det E/h² ≤ 1−|g|²/h².

Indeed diagonalize E with polarization length l=|u|/h. At the center the filtered qubit has Bloch vector (0,0,l). A unit input tangent v becomes (√(1−l²)v₁,√(1−l²)v₂,(1−l²)v₃) after normalization. Solving the anticommutator in this diagonal basis gives transverse squared speed plus longitudinal squared speed divided by 1−l², hence 1−l². A rank-one filter gives constant conditional output. The final channel contracts information by pulling back tests and using the second-moment inequality.

### Loss and the flag

Reveal whether the input was in the vacuum/triple group or the single/pair group. Forgetting this flag can only decrease information. The first conditional output is constant. In the second group, after uniform loss, the pair sector is u₀τ and the single sector is u₀τᵀ+v₀I with u₀=η²/2 and v₀=η(1−η)/2. The remaining probabilities are constant. This follows by adding the single contribution from losing one particle of a pair, η(1−η)(I−τᵀ)/2.

The single sector contributes at most u₀²/(u₀+2v₀) times the information of τ. In an eigenbasis of the single-sector score let x_i be the diagonal probabilities of τᵀ and d_i their derivatives. It suffices to prove

    Σ d_i²/(x_i+c) ≤ Σ d_i²/x_i /(1+2c),    c=v₀/u₀.

Here zero cells have zero derivative. For x_i≤1/2 the comparison holds termwise. If p>1/2 is the largest cell and q=1−p, the deficit coefficient on every other d_i²/x_i is at least c(1−2q)/[(1+2c)(q+c)]. Their sum of d_i²/x_i is at least d_p²/q by centering. This pays the excess on p since q(q+c)≤p(p+c). If q=0 all derivatives vanish in this basis. The classical information of the chosen basis is bounded by the SLD information, unchanged by transpose.

Thus the conditional cost factor is B=u₀+u₀²/(u₀+2v₀)=8/15. Including the flag, the average directional information is at most

    |g|²/(2th) + B(h−|g|²/h) ≤ B.

For the last inequality if 1/2−Bt>0 use |g|≤t and 1/2≤B, otherwise discard the nonpositive correction. At t=0 or 1 the flag is constant. This completes GL by revealing the mixture label and dividing by η². Equality is attained by retaining the balanced three-plane of a single source.

### Scope

The result controls arbitrary source counts for output ranks up to three and survives subsequent collective decoding across independent banks by score additivity. For two sources rank eight is trivial by input information. Intermediate ranks need separate work. [Rational checks](checks/majority.py) · [Output](experiments/majority.txt). The finite grid is a diagnostic only.

## AP1827GN · PROVED · Two-copy rank bookkeeping

For seven retained modes use the donor inequality of [A](TRACE.md) before its half-budget summation. It uses only that the missed operator is a projection. A rank-one miss has local traces t_i≤1 summing to one. Its costs satisfy c_i≤(43t_i+32t_i²)/25≤3t_i, hence W≤2−Σ t_i/6=11/6<35/18. At rank eight W≤2. Together with GK–GM, a two-source violation of W≤5k/18 therefore requires k in {4,5,6}. This is a necessary condition only.
