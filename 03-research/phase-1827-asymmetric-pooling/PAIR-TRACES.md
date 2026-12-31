# An exclusion without a local missed mode
## Record check
[Design](DESIGN.md), [screen](bibliography/). Test [AP1827F](IMBALANCE.md) before the first trace and reopen [AP1827A](TRACE.md) using branch-resolved data. The constant trace-difference cut and the example were chosen after deriving the envelope.

## AP1827G · NO-GO for direct retained substitution
In the original four-mode copy take the [PD1815](../phase-1815-pooled-deficit/FINAL-MEMO.md) commutator functional G with the branch-swap commutators as donors. For even retained estimators G(K)/2 represents the score, since G(I)=2L on supported columns by the two removals per pair and the missed part vanishes in pairing. Here K is the retained projection. Merely projecting this representative onto Hermitian columns and taking its squared norm fails.

Indeed retain the complement of u=(a+c)/√2 in [FLAGS](FLAGS.md). The projected G(uu*) has squared norm 3h by the local cost in TRACE with t=1 and z=1/2. In detail the two swap amplitudes are both 1/2, the two moved columns end outside support with amplitudes of modulus 1/2, and the partner single transitions have conjugate amplitudes of modulus 2 with weight h/4. These contribute h/2,h/2,2h respectively. Its pairing with L is h. Therefore G(K)/2 after projection has squared norm 2h−h+3h/4=7h/4. Normalized by 2h this gives 7/8 instead of the required 5/6. Repeat twice and omit one whole copy to realize the half budget. The failure concerns this representative only.

## AP1827H · PROVED · Sharp cost envelope
Use the same fixed passive half-budget experiment and center as TRACE. On each copy take a singular value decomposition of the cross block Z of the **missed** compression Q. Match the corresponding left and right basis vectors, including the null spaces. Let u≥v be the two traces of Q on these paired two-planes, t=u+v and m(w)=min(w,2−w). Any such choice works. Then the exact maximum of the AP1827A cost c among contractions with these paired traces is

    C(u,v) = t²/2 + 43t/25 − 43(u²+v²)/50
             + 41 [m(u)²+m(v)²]/25.

Indeed on a pair with diagonal entries a,b and singular value σ, positivity of Q and I−Q implies σ²≤min(ab,(1−a)(1−b))≤m(a+b)²/4. Also Tr Q²≥(u²+v²)/2+z by dropping off-diagonal terms within each branch and minimizing diagonal squares. Insert these bounds in c=t²/2+(43/25)(t−Tr Q²)+5z using z=2Σσ². Both bounds are attained together by direct sums of two-by-two blocks with equal diagonals w/2 and off-diagonal m(w)/2. Sharpness refers to the cost at fixed paired traces, not to the physical information.

### Consequence
No strict gain over 5/9 is possible if on every site at least one condition holds:

* t≤1 or t≥29/8,
* u−v≥1 and t≤5/2,
* (5t−2)C(u,v)≤9t².

The first and last follow from TRACE. For the middle condition write s=t−1 in [0,3/2]. Then u≥1+s/2 and v≤s/2. At fixed t the expression for C uses m(u)=2−u and m(v)=v. Its derivative in v is 164/25−39(u−v)/25, positive since u−v≤2. Thus

    c ≤ C(1+s/2,s/2) = 3 + 11s/50 + 89s²/100,
    9t²−(5t−2)c ≥ s(234+523s−445s²)/100.

The concave bracket has endpoint values 234 and 69/4, both positive. The comparison is strict for s>0. The test applies independently to heterogeneous sites, with arbitrary mixing between copies and collective decoding. It does not require the first trace in AP1827F.

### Physical stress case
Take two copies. In matched plus/minus coordinates of the two pairs let Q have eigenvalues (99,51,49,1)/100 in that order. Construct the missed projection with diagonal blocks Q,I−Q and both off-diagonal blocks √(Q(I−Q)). It squares to itself and has rank four by trace. Both compressions and their complements are strictly positive, so **neither plane contains a nonzero vector supported on a single copy**. The common singular basis can be chosen with paired traces 3/2 and 1/2 on each site after ordering. Thus C=411/100 and J≤1−2/C=211/411<5/9. This is a bound on normalized information, not an attained value.

For comparison b=5196/10000 and z=2304/10000 here, satisfying both necessary gain tests in [PW1825A](../phase-1825-pooling-window/FINAL-MEMO.md). The exact TRACE cost itself also excludes this example. The envelope eliminates the need to know b and z separately.

## Boundary
Equal paired traces can hide strongly unequal branch diagonals. A failure of this cost comparison is inconclusive. Next test a separate dual weight per singular pair while keeping the common intact swap term, especially for small positive v at u near one.

## AP1827I · PROVED · Separate donor weights
For each paired plane k let t_k be its trace, z_k=2σ_k² and b_k the trace of Q−Q² on it. Put

    d_k=5z_k+(43/25)b_k,     D=Σ_k t_k²/d_k.

Omit zero traces and take D infinite for positive trace with zero denominator. The guaranteed normalized loss per site is at least D/(2+D), interpreted as one at infinity. Average these losses over sites.

Indeed scale donor rows of TRACE by real w_k on each pair. The pairing in units h is p=Σ w_k t_k. The intact swap entries still project to their mean, costing p²/2. All cross-branch entries within one copy connect matched indices by the chosen singular bases, so the moved and single costs are bounded by 5Σ w_k² z_k. Same-branch off-diagonal creations vanish as in PD1815. External costs sum to at most (43/25)Σ w_k² b_k by row orthogonality. For p=1 the least remaining cost Σ d_k w_k² is 1/D by weighted Cauchy–Schwarz, attained by weights proportional to t_k/d_k or by the free row in the infinite case. Applying the site scaling in TRACE gives (1/2)/(1/2+1/D), as claimed. A site with zero trace contributes zero.

### Strict improvement on a delocalized plane
Repeat the two-copy projection construction above with eigenvalues (99,41,59,1)/100. Each site has paired traces 7/5 and 3/5 in some order, z_k=1682/10000 and b_k=2518/10000 for each pair. Both d_k equal d=159262/125000. The scalar cost 2+2d exceeds 9/2, so AP1827A alone does not exclude gain. But D=(58/25)/d exceeds 8/5 and therefore J≤2/(2+D)<5/9. Again neither plane contains a local mode.

### Residual obstruction
At the envelope extremizer with u=1 and v positive and small, D=2/5+v/(43/25+39v/50). The required D for loss (5t−2)/18 is 2(5t−2)/(20−5t). At t=1 both equal 2/5 but the right derivatives are 25/43 and 4/5 respectively. The latter is larger. This is a failure of the local comparison, not a physical advantage. Next use constraints coupling donor sites near this singular boundary.
