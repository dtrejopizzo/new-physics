# Stability of the simultaneous ceiling under heterogeneous omissions
**Correction 2026-12-30** AP1827F omitted a local vacuum term. See [counterexample and replacement](CONCENTRATION.md). See also the [two-axis repair](TRACE-REPAIR.md). Original reasoning preserved below.

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827E](MIXED.md) by changing the first local omissions. The radius below is a conservative choice after bounding the external error.

## AP1827F · RETRACTED
Keep the continuous disk center and η=4/5. On each active copy omit one local unit vector whose squared weights on the two branches are (1+x)/2 and (1−x)/2, with independently chosen |x|≤3/100. Allow arbitrary passive mixing and retain a rank m plane among the triples, with unrestricted collective decoding. For either unit direction the quantum information is at most (8/45)m. At m=2N this gives normalized J≤5/9. Equality requires and suffices that the plane consist of whole triples from exactly balanced sites only. This is a sufficient neighborhood, with no claim about its maximal radius.

### Center and tangent
Use local orbital rotations to align the omitted components with a,c in [FLAGS](FLAGS.md), absorbing phases into the partner swap. Write y=√(1−x²). Expanding the two original wedges in the omitted vector and its orthogonal complement gives the following weights for empty,b,d in units 1/25:

    flag 0     3    6+4x    6−4x
    flag 1     2    4−4x    4+4x.

Indeed the retained partner singles receive the original single weight 2 and the omitted share of the pair weight 8. The flagged singles receive the complementary pair share. The two off-diagonal tangent entries have the balanced phases and amplitudes 4y and −4y respectively. Thus the local tangent is y times its balanced value and the diagonal center lies between 1±δ times its balanced value for δ=3/100. All sites have unchanged support.

### A dual on retained columns
Use the real Hermitian column norm squared Tr ρ T², with ρ the actual product center. For a Hermitian orbital matrix A define a real functional U(A) by summing the donor rows of the AP1827E dual with coefficients A in place of P. More explicitly each entry pairs [T,a_j] with C_i/g_i in the real part of the complex inner product, using **balanced density on the donor site**, actual density elsewhere, and multiplier y of that donor. Here C_i and g_i are balanced commutators and their squared norms. Use the coefficient convention of [PD1815](../phase-1815-pooled-deficit/FINAL-MEMO.md), so a missed projection forms linear combinations of missed annihilators along every row.

For the retained projection K, U(I−K) vanishes on every even retained T by commutation. On a full local identity block the AP1827E formula gives exactly (45/8) times the balanced score functional, multiplied here by y with actual spectator states. Indeed B=I and f=1 give 3/(2g)=45/8. Hence U(I) is 45/8 times the actual tangent functional by the product rule. The directional information is therefore at most (8/45)² times the squared dual norm of U(K), by the symmetric score variational formula. Even tests suffice by parity averaging.

### Local cost
At each site the diagonal orbital entries of K produce only partner swaps, with cost unchanged apart from y². In fact the squared dual norm for Hermitian tests on a pair of columns divides the squared combined functional coefficient by the **sum** of the two input weights, unchanged here. The balanced local estimate therefore bounds this part by

    y² [ (45/8)(||B_diag||²_F + f²) − (15/8)||B_diag−f I||²_F ].

Off-diagonal partner entries instead give occupation-diagonal functionals. Mixed entries transfer between flag and partners. These three sectors remain mutually orthogonal. The latter two costs together are bounded by (15/4)/(1−δ) times their squared coefficient mass, by the balanced local estimate with zero diagonal followed by norm comparison. Every local functional annihilates identity, so distinct sites remain orthogonal with the actual product weights.

### External cost
Group entries by unordered site pair. Different groups are orthogonal and orthogonal to local terms by site charge change. Spectator weights integrate to one. Equivalently one may order the two sites first by a fermionic permutation, since the dual is even and the center diagonal. Let W be the sum of squared coefficient moduli in a group after multiplying rows by y.

First use balanced norms on both sites. With balanced recipient too the cost is at most (39/8)W by AP1827E. Its external proof allows independent coefficients in both directions because the reverse cross terms vanish even before imposing a relation on coefficients.

Changing only the recipient density in each functional adds an error of squared balanced dual norm at most (33/4)δ² W. To see this, use the unprojected columns before Hermitian projection. For a supported recipient creation the two contributions of the commutator have the same phase by CAR and magnitudes proportional to the recipient weights before and after creation. Each weight changes relatively by at most δ. For unsupported creation only the initial weight contributes. Thus the error amplitude is bounded by δ times the balanced amplitude. Ordered entries have disjoint matrix positions before projection, since charge flow determines donor and recipient and occupation changes distinguish the orbital indices. The balanced raw cost per entry is

    [e_j(1+R_j)²+d_j]/g_i ≤ (11/5)/(4/15) = 33/4

in the notation of AP1827E. Projection cannot increase that norm.

Finally change the test norm to the actual two-site norm, whose square is at least (1−δ)² times the balanced square. The triangle inequality gives cost at most

    W [ (√(39/8)+δ√(33/4))/(1−δ) ]² < (45/8) W.

For a rational check bound the roots above by 2208/1000 and 2873/1000 respectively and square after substitution. No factor depends on batch size.

### Summation and saturation
Since y≤1 and ||K||²_F=m, summing proves the claim. Strict external and off-diagonal penalties force all those entries to vanish at equality. Each remaining block must be scalar and zero if y<1. Idempotence leaves exactly whole balanced triples, which attain the bound by direct addition. The argument bounds both directions independently and does not assert simultaneous finite-copy attainability by one classical decoder.

## Open boundary
This handles first omission weights from 48.5 to 51.5 percent. It does not require equal imbalances or a shared phase basis. A delocalized missed plane can lack any local vector. Next seek a retained-column certificate without a mandatory local trace, checking its cost at the independent equality planes first.
