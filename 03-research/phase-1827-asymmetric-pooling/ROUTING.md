# Arbitrary routing between the two plus groups

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827AI–AJ](REGULAR.md) by removing separation of the global projection. Use [AP1827AG](UNEQUAL.md) away from the singular corner. The [exact replay](checks/routing.py) imports the reviewed regular certificate and verifies the [remaining parameter cover](experiments/routing.txt).

## AP1827AK · PROVED · Mixed routing cost
Keep the disk center, η=4/5 and half-budget experiment. In the flag and partner notation of REGULAR require only that the missed projection R have identical diagonal copy blocks

    x |u⟩⟨u| + y |v⟩⟨v|,    u=(a+c)/√2, v=(b+e)/√2,

on n active copies, in local branch bases. Other copies are wholly omitted. The bases need not coincide. In particular 0≤x,y≤1 and off-site couplings between u and v are allowed. Zero diagonal on their orthogonal complements implies R kills those complements by positivity. Write U,V for the two groups, and partition R on them as

    [ A   B  ]
    [ B*  C  ].

Here diag A=x, diag C=y and diag B=0. The last constraint will be essential. For x≥l>0 use the two-endpoint regularization of REGULAR for transfers within V only. The following observations remove the previous global separation hypothesis.

### Charge accounting
Classify matrix entries by the occupation changes of the flag and partner groups at each site separately. These charges are orthogonal under the diagonal center, with opposite charges paired on Hermitian projection. A donor of type D, V or C removes one particle from its assigned group. Type C also switches an orbital in the other group, preserving that group's count. Before endpoint replacement the four kinds of transfers therefore have the charges of a hop within flags, within partners, or in either direction between groups on distinct sites. Local terms preserve every group count.

In the corrected partner edge between sites i,j a test at endpoint i has flag charge −1 at i and partner transfer ±(e_i−e_j), where e_i now denotes a site count unit. This is exactly the row filter in regular.py. Replacing the flag by its actual missed lift adds a creation charge at another site k≠i because the diagonal copy block is as displayed. The flag part of the error preserves the original partner transfer and changes two flag counts. It overlaps none of the original transfers. The partner part leaves flag charge −1 at i and gives partner charge

    ±(e_i−e_j)+e_k.

For this to equal a single partner creation at a site other than i, the negative index must cancel. With the plus sign this would require k=j and leave creation at i, where there is no local cross transfer. With the minus sign it requires k=i, excluded. This proves orthogonality to every original transfer and local term, also for conjugate entries.

For a fixed endpoint i group its odd correction tests before replacing the flag. Distinct partner edges have disjoint individual partner occupation changes before this operation, so their squared test norms add. After replacement a nonzero flag charge identifies at most two possible endpoints including reversal. The state-norm commutator bound 4 and squared replacement length 2(1−x)/x thus cost at most 64(1−l)/l times the total squared correction norm. This argument does not assume disjoint partner edges after replacement. Hence the same regularized matrix M₁ of REGULAR applies to the within-partner transfers. All other transfers use M₀, since both orientations of an uncorrected hop are uncorrected.

### A common price for the partner rows
Projection idempotence gives

    ||B||²_F ≤ n x(1−x),    ||B||²_F + ||C−yI||²_F = n y(1−y).

The partner row fractions may vary by site. Nevertheless for the two-axis mean the **sum** of the two local donor coefficient outer products is site independent when using the same two quadratic programs at each site. Indeed each branch basis change rotates the two disk scores by an orthogonal matrix. Use that rotation on the two chosen real-linear test lists. Summing their quadratic costs over the axes removes the rotation, for both M₀ and M₁. The two physical donor orbitals carry equal factors 1/√2 with signs or phases, and recipient components have squared factors summing to one. Thus the partner cost in the summed dual trial depends only on the total fraction

    b = ||B||²_F/[n y(1−y)]

of its exterior column mass routed into flags. The actual trial uses the same weights before summation, not an average of independently optimized site optima. If b≤1/3 and M₀−M₁ is positive semidefinite, use M₁+(M₀−M₁)/3 as a common partner cost. The flag cost stays M₀. Completing squares with these common matrices gives a bound on the mean. All three positivity tests, including both signs of the reciprocal block, are checked by exact elimination. The zero exterior mass cases use the uncorrected comparison or constrained limits.

## AP1827AL · PROVED · Entire homogeneous plus square
With the above local blocks, for every global projection and unrestricted collective decoder, J≤5/9 for the normalized mean directional quantum information. This does not impose 5/9 separately on each axis.

Exchange groups globally if needed so x≥y. AP1827AG handles x≤47/50 or y≥1/2 without any separation. In the remaining strip write d=1−x.

* If y≤6d, use M₀ on both groups. Substitute d=(3/50)(1−s), y=6dt for 0≤s,t≤1. The cleared AP1827AG polynomial has separate degrees at most seven before substitution, hence at most (14,7) afterward. The exact tensor Bernstein coefficients are nonnegative on this entire parameter square.
* Otherwise b≤xd/[y(1−y)]≤1/3 because y≤1/2. Apply AP1827AK with the left endpoint of each certified x interval as l. The breakpoints in thousandths are 940, 950, 960, 970, 980, 985, 990, 995, 999, 1000. In each strip the fixed common matrices give a cleared polynomial of separate degrees at most seven. Its Bernstein coefficients after subdivision certify the comparison throughout the larger rectangle with y from zero to one half. The common price is invoked only where the mass hypothesis holds.

As in UNEQUAL the determinant factors are positive in the interior, and the unit endpoint follows by constrained convergence of the quadratic programs. The replay checks off-grid interpolation on the triangle and each strip. The per-active-site comparison is (4−x−y)5/18 in units η², and n(4−x−y)=2N. Summation proves the result. The conclusion also applies to recorded random selections among qualifying projections by averaging.

## AP1827AM · PROVED · Mixed example in the earlier negative rectangle
Take n=200 active sites with normalized Fourier columns U_j,V_j in the two groups, numbered from zero. Miss 197 pure U columns numbered 2 through 198 and 59 pure V columns numbered 2 through 60. Also miss

    (U₀+V₀)/√2,    (U₁−V₁)/√2.

These vectors are orthonormal by the Fourier geometric sum. Each local block has x=198/200 and y=60/200. The two mixed columns cancel on the local cross diagonal since the squared Fourier entries are constant. The off-site cross operator is (U₀V₀*−U₁V₁*)/2 and is nonzero by orthogonality. Retain 542 modes and add 71 wholly omitted copies for N=271. The example is inside the AP1827AH failure rectangle, with actual inter-group transfers allowed. The certificate excludes strict gain without computing its attained information.

## Remaining boundary
This theorem assumes a common pair of local weights and matched plus directions. It does not cover general four-mode compressions. Next address heterogeneous weights, where the partner donor coefficients need not be constant and total cross mass cannot be substituted directly.
