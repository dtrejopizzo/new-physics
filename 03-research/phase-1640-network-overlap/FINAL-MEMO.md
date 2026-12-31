# CLOSED · A common-row information inequality
## Record check
[Screen](bibliography/). Reopen [1639](../phase-1639-cycle-effects/FINAL-MEMO.md) with a single interferometer per train as in [1636 B](../phase-1636-raw-stream/FINAL-MEMO.md). Split and center post-analysis. Priority OPEN.

## NO1640A · PROVED · Simultaneous edge tests
Condition on vacuum and full survival. Use the definitions and weighted score inequality of [1629 A](../phase-1629-storage-information/FINAL-MEMO.md), including G=15−128 I₁. Fix the network, K total Slater electrons including eight inputs. Match all sixteen y by toggling the first disk bit. Write d,d' for the cell weights of an edge. The eight edges have Σ(d+d')=15 and Σ dd'/(d+d')=47/15 by direct enumeration. Each edge joins different cells. Let x,z be the common output columns of the changed rail pair and set
    s=Σ |x_j z_j|,   δ=Σ ||x_j|²−|z_j|²|.
Then 0≤s≤1 and δ≥2(1−s) by the scalar minimum bound.

First G≥Σ d_y D_y with D_y defined in 1629 B. For the real count sum with coefficients sign(|x_j|²−|z_j|²), let Δ_y be its A minus B mean. By the centered variance inequality of 1636 B,
    D_y ≥ Δ_y²/(4K+Δ_y²).
On each edge |Δ_y−Δ_y'|=2δ because the other orbitals cancel. Reduce the two absolute values if necessary to numbers u,v summing to 2δ≤4. Monotonicity and weighted Cauchy give
    d D_y+d' D_y' ≥ (d u²+d' v²)/(4K+16) ≥ [dd'/(d+d')] δ²/(K+4).
This uses all edges with the same physical columns.

Second write h(a,b)=ab/(a+b), zero at the origin. At one outcome let W₀ be total w across cells. In the 1629 inequality replace r by one and P by W₀ to lower bound G. A termwise replacement of cell weights by vertex weights need not hold. To handle pooled cells use the following summation instead. For cell c let A be its total weight and B the weight outside. The matching sends its members to distinct outside vertices, hence
    Σ_{y in c} h(w_y,w_y') ≤ h(A,B)
by superadditivity (Cauchy on h(a,b)=a−a²/(a+b)) and monotonicity. The cell contribution is at least d_c h(A,B). Consequently G dominates the sum over edges and outcomes of (d+d')h(w_y,w_y').

By concavity this overlap dominates the average of the corresponding A and B overlaps. For neighboring A determinants choose the complex count sum L with unit coefficients aligning their single-replacement matrix elements. Its transition has modulus s. Center at the midpoint of their means. The two centered second moments are each ≤K+1 by 1636 B. If their outcome probabilities are a,a', triangle and Cauchy give
    s² ≤ (Σ |L_centered| √(aa'))² ≤ (2K+2) Σ h(a,a').
The B pair obeys the same bound using its own phases. These are tests of the same full count record. Summing yields
    G ≥ max{ (188/(15(K+4)))(1−s)², 15s²/(2K+2) }.
Thus disjoint intensities force imbalance and identical intensities force overlap. Taking any split in [0,1] and the smaller of the two values there gives a uniform bound by opposite monotonicities. Revealing random seeds and conditioning on past trains preserves it. Within-train adaptive networks are outside this argument.

## NO1640B · NO-GO · A uniform likelihood floor cannot reach budget with this gap
At K=8 use split .528, yielding g=726/3125. Consider the [1638 B](../phase-1638-global-risk/FINAL-MEMO.md) lower certificate with any regular van Trees prior supported where every source state dominates (1−α) times the null, 0≤α<1. Use the same weighted pairing, upper score n(15−g)t⁸/[128(1−α)] and joint comparison U≥1920/t⁸ in scaled units. Even dropping prior cost and vacuum loss requires α<g/15 to have strict separation. But the p=q=0 word block has relative eigenvalues 1±M₀₀ and M₀₀≥0. Hence that coordinate lies in [0,α]. Integration by parts against its centered value gives prior score second moment ≥4/α² by Cauchy and variance ≤α²/4. Its weight is one. For n=25000 the resulting scaled lower certificate is at most 225n(g/15)²/4 < 340, below U even at unit transmission. This rules out tuning any such prior within this proof, not an experimental separation. A state-dependent score estimate or a different risk argument is required.

## NO1640C · NUMERICAL · Global transfer
[Exact controls](experiments/local.txt) give a factor above ten over the 1636 gap at K=8. Apply 1638 with c=.009, a=c/30 and g replacing 1/44. The frame proof of 1637 A extends here since 6c<1 and 30(c/10)=3c. At ten trillion trains the scaled joint upper is 2894.093 and passive lower 2899.267. This is a sufficient count, not a minimum. At 25000 the budget remains unresolved. Next test state-dependent information directly, retaining the complete network constraint and dropping the common likelihood floor. All gates OPEN.
