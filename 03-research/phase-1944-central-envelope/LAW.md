# Exact central loss envelope
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1943 A–D](../phase-1943-factor-protection/LAW.md), [1941 A](../phase-1941-frame-criterion/LAW.md). Reopen 1943-1,4. Use normal Jordan decomposition, standard form and ordinary commutative Radon–Nikodym calculus for finite normal functionals. Central ratios below are bounded after multiplication as specified. No direct integral or measurable selection of fiber refinements is used.

## CE1944A · PROVED · Statement and unavoidable loss
Let M be any von Neumann algebra with center Z. Fix an effect X, normal state ρ, p=ρ(X)>0. Let g be the least central positive majorant of X. For any central effect b, define h=min(1,b/g) on the support of g and zero elsewhere. For refinements F of total X and positive submeasures D≤F as in 1943,

    min_F max_{D(Ω)≤b} ρ(D(Ω)) = ρ(hX).

One F works simultaneously for all b. For any F the attack D(A)=hF(A) is legal since h is central and hX≤hg≤b. The matching upper bound follows in B–D. For nonoptimal F the inner supremum is attained: use the compact product argument of 1937 A for all sets, finite additivity and domination, with the closed total bound and normal objective.

The majorant exists by taking the decreasing net of finite minima of central effect majorants (split by the central comparison projection). Write P=supp X. The increasing bounded limit Y=lim X/(g+1/n) satisfies X=gY, 0≤Y≤P and supp Y=P. Indeed the support of g is the central support of P by minimality. For every 0<δ<1 the spectral tail of Y above 1−δ has the same central support as P. Otherwise g could be decreased to (1−δ)g on a nonzero central part of that support.

## CE1944B · PROVED · Central partition lemma
Say that an effect R is balanced for δ if δ(zR)=0 for all central projections z. As in 1943 let bδ(E)=sup_{0≤T≤E}|δ(T)|. For positive normal φ,ψ and δ=φ−ψ there is for every ε>0 a finite decomposition R=Σ E_j with

    Σ bδ(E_j) ≤ ‖z↦δ(zR)‖_{Z_*}+ε.

If R is balanced, all pieces can be chosen balanced.

First take R balanced. Put μ=φ+ψ. We prove the extraction step of 1943 A with central balance. Pull both δ and μ back through √R on M, keeping the same center, and assume μ(R)>0. Denote the pulled functionals by δ',μ'. If δ'=0 use R. Otherwise the positive and negative Jordan parts have the same nonzero restriction to Z, hence their support projections have the same central support. Their linking corner is nonzero by the central support argument of 1943 A. Choose equivalent nonzero subprojections u,v in the respective supports and w*w=v, ww*=u.

In uMu take α(T)=δ'₊(T), β(T)=δ'₋(w*Tw). Both are faithful. Represent α by ξ and β by ζ in standard form. By cyclicity approximate ξ arbitrarily closely by η=b*ζ with b in uMu, rescaling to equal norms. Let A,B be the central distributions of ξ,η under z↦zu. Their difference has norm at most (‖ξ‖+‖η‖)‖ξ−η‖. Let L be their common lower density (minimum relative to A+B). Multiply ξ,η by central contractions r,s respectively, the square roots of dL/dA and dL/dB. The losses in squared vector difference from the originals are at most (A−L)(1),(B−L)(1), since (1−√t)²≤1−t. Thus rξ and sη approach one another, both with squared norm L(1) approaching α(u)>0.

For a=ru ± sw*b and T in uMu, δ'(aTa*) equals the difference of the vector functionals of rξ and sη on T, by orthogonality of Jordan supports. Thus aa* is centrally balanced. The two signs average μ'(aa*) to at least μ'(r²u)≥α(r²u)=L(1). Pick the larger sign. Every subeffect of aa* is aTa* for an effect T in uMu by polar decomposition. Hence the subeffect discrepancy divided by μ'(aa*) can be made arbitrarily small. Scale aa* to an effect and push through √R. This preserves balance and the discrepancy estimate by the same order-interval factorization. Greedy removal exactly as in 1943 B now gives the balanced finite partition: at fixed relative tolerance remove at least half the supremal candidate mass, stop with arbitrarily little remaining μ mass, and include the balanced remainder. A nonzero limiting remainder would be balanced by normality and supply a fixed positive candidate, contradicting summability.

For general R replace φ,ψ by central contractions times those functionals, matching their R distributions to the common lower density. The sum of discarded masses on R equals the displayed norm and bounds the extra cost on every decomposition. This proves the lemma.

## CE1944C · PROVED · One tree against all central budgets
Set φ(T)=ρ(√X T √X)/p and ν=φ restricted to Z. Work on the central support of ν (its support projection in Z), where ν is faithful. On the omitted central summand use a trivial refinement, since its X mass is zero. We seek a POVM of total P such that for any total T of a dominated submeasure,

    √Y T √Y ≤ hP   implies   φ(T)≤ν(h)

for every central effect h. Here and below spectral tails are in P. We may work separately on the central support of the eigenprojection at one and its complement, joining the two trees by direct sum with a sector label. Renormalize φ and ν on each nonzero part.

A projection q of full central support carries a normal state ψ supported on q with central distribution ν. To see this, choose a maximal disjoint family of central supports of normal states supported on subprojections of q. Any uncovered central projection would meet q and yield another such state. The family is countable by faithfulness of ν. Their positive weighted sum with weights summing to one is centrally faithful. Reweight its central distribution to ν by the ordinary density, truncating the density and taking the increasing normal limit (norm convergence follows from convergence of masses). This also proves support in q.

On the eigenprojection part take such a ψ on the eigenprojection. Start with P, balanced for φ−ψ. Repeatedly use B with balanced children and total discrepancy ≤η_k at level k, η_k↓0. For every decomposition of T below those cells the discrepancy is ≤η_k. Thus φ(T)=ψ(T)=ψ(√Y T √Y)≤ν(h).

On the complement choose q_k spectral tails above 1−δ_k with δ_k↓0. Each has full central support, and q_k decreases to zero. Choose ψ_k on q_k as above. After choosing ψ_k choose δ_{k+1} small enough that ψ_k(q_{k+1})≤η_k, using normality. Maintain level-k cells

    E=R_E+c_E q_k,  R_E supported in P−q_k,  φ(zE)=ν(z c_E) for z in Z,

where the c_E are central effects summing to one. Start with P and coefficient one. Put q=q_{k+1} and H_E=E−c_E q. Since ψ_k(zE)=ν(z c_E), the sum over parents of central discrepancies on H_E is at most φ(q)+ψ_k(q). Apply B separately to split H_E into pieces R_j with total b_{φ−ψ_k} cost at most φ(q)+ψ_k(q)+η_k.

Let t be the density of z↦φ(zq) relative to ν. The densities r_j of z↦φ(zR_j) sum within each parent to c_E(1−t). Set c_j=r_j/(1−t) where t<1. On t=1 give c_E to the first child and zero to others. Each coefficient is bounded by c_E. Children E_j=R_j+c_j q now sum to E and satisfy the invariant, without requiring uniform smallness of t.

For a decomposition of T below these children the outside compression by P−q decomposes below R_j. Removing the q block from T changes either state's expectation by at most its q mass plus twice the square root of that mass by Schwarz. Consequently

    |φ(T)−ψ_k(T)| ≤ 2[φ(q)+ψ_k(q)] + 2√φ(q)+2√ψ_k(q)+η_k → 0.

On q_k bounded inversion of √Y and centrality of h give ψ_k(T)≤ν(h)/(1−δ_k). This proves the claimed bound. The consistent finite levels define one countably additive record by the cylinder extension and predual construction in 1943 C.

## CE1944D · PROVED · Transfer, exact protection and observability
Push the tree through √X to obtain F. Pull D back by the support order isomorphism of 1943 C, writing D(Ω)=√X T √X. Then g√Y T √Y≤bP and √Y T √Y≤P. Restrict first to central cuts g≥1/n, divide there and take increasing limits to obtain √Y T √Y≤hP. Part C gives ρ(D(Ω))≤pν(h)=ρ(hX), proving A.

For scalar budget 0<e<1, equality with ep holds iff g=1 on the support of ν. Indeed h≥e there with strict inequality wherever g<1. This characterizes protection at one or all interior budgets. For an abelian algebra g=X and the envelope is ρ(min(X,e)). For factors g=‖X‖I. For X(t)=t under uniform probability on [0,1] the loss is e−e²/2, exceeding ep=e/2.

In the finite tight-frame game of 1941 with an arbitrary ancillary von Neumann algebra and the same small positive budget, exact local-optimum attainment under total deletion is equivalent to existence of n effects X_i summing to I with correct probability p each and g_i=1 on the central support of the corresponding click law. Sufficiency follows by refining separately and using uniform fallback. For necessity the equality argument of 1941 A forces uniform fallback, zero impurity and correct probabilities p. For any i let h_i=min(1,e/g_i) as in A. Thin its physical record by the central multiplier h_i x_i(y), where x_i is the private guess probability. The total is h_i X_i≤eI. The impurity term vanishes since 0≤h_i≤1 and J_i=0. Its loss in success on i is therefore (1−1/n)ρ_i(h_i X_i), forcing equality with the scalar protection bound. This is a statement about attainment, not mere equality of suprema.

## CE1944E · NUMERICAL · Scope
[Checks](checks/control.py), [output](experiments/control.txt). Finite controls test the central scaling law, tail allocation and diffuse formula. They do not certify the limiting proof. The refinement depends on the normal input and may require a continuous record. Simultaneous protection of several inputs by one refinement of the same effect remains open.
