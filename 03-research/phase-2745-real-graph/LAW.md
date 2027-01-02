# A transverse obstruction to paired improvement
## Record check
[Screen](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [QC2653](../phase-2653-quadratic-conversion/LAW.md). Reopen 2653-5 by allowing an arbitrary fourth orbital and in fact arbitrary aperture directions. The certificate concerns a neighborhood only.

## RG2745A · CONDITIONAL · Units
Use Paper 02 at η=0.8. Write ω_H for the real skew form of a Hermitian H normalized by ω_H(x,ix)=〈x,Hx〉. Put D=P_e−P_v and M=2ηC−I. Majorana symbols have midpoint ω_M and difference 2ηd ω_D. Optimize total variation divided by ηd on a real four-plane, over orthonormal frames and all binary events. Any finite frame extends to a quadratic rotation with spare unmeasured Majoranas. The passive maximum in these units is f=1.1159803384326351418… .

## RG2745B · PROVED · Exact frame elimination
Let t,u be the nonnegative skew singular values (one per block) of the compressed ω_D. Write p for the absolute coefficient of ω_D∧ω_M on an orthonormal volume element. The optimum is

    max{t,u,p,(t+u+p)/2}.

Indeed [PO2631B](../phase-2631-paired-optimum/LAW.md) gives singleton differences equal in normalized units to half the sum of two signed diagonal skew entries and the oriented mixed Pfaffian with the product sign. Align the two skew blocks and choose both signs together to make the linear and quadratic terms reinforce in absolute value. The linear sum cannot exceed t+u by the trace norm bound. Two-word events select either one bit or the parity. Complements cover the rest. In particular the parity branch must not be dropped globally.

## RG2745C · PROVED · Real graph
For full rank projection onto S=span_C(e,v), write Y=I+X on S with X real linear into its complex orthogonal complement. Denote the real Gram YᵀY by G in pairs (e,ie),(v,iv), V=√det G, and J the difference of the two diagonal skew entries of Y*ω_M (first minus second). Then p=|J|/V since the raw D form has blocks +1,−1. Also

    (t+u)V = √(det G₁₁+det G₂₂−2det G₁₂+2V).

Indeed tu=1/V by Pfaffians. The metric dual volume identity for two-forms gives (t²+u²)V² as the squared norm of the Euclidean Hodge dual of the raw D form under the second exterior power of G: expanding the complementary two-by-two minors gives the displayed first three terms. At the passive graph L=[h,k] maximizing Paper 02's t−j, J>0 because 2f>2≥t+u. The [interval check](checks/) gives t+u>1.7, hence p=2f−t−u<1 and the singleton strictly dominates locally.

## RG2745D · PROVED · Transverse coefficient
Rephase columns so L*L has real off-diagonal w≥0. Set a=1+||h||², b=1+||k||², v₀=ab−w², s=√((a+b)²−4w²), g=[[a,w],[w,b]]. Perturb Xz=Lz+εA conjugate(z). Put C₁=A*A with diagonal c,d and real off-diagonal part h₀, and B=L*A+(L*A)ᵀ. The ε² coefficient of V is

    V₂=v₀[tr(g⁻¹ C₁)−tr(g⁻¹ B g⁻¹ B*)/2].

Indeed the real Gram acts by g plus ε times the antilinear B and ε² times conjugate(C₁). Expand half log determinant, using zero real trace for antilinear maps and twice the real complex trace for linear maps. Each two-dimensional block z↦αz+β conjugate(z) has determinant |α|²−|β|². Thus the coefficient of the first three determinants in C is

    Q=2ac+2bd−4wh₀−|B₁₁|²−|B₂₂|²+2|B₁₂|².

For the singleton threshold V(F−f), its negative second-order coefficient is

    (f−1/(2s))V₂ − Q/(4s) − J₂/2.

The area on each column changes by minus its antilinear area, with no linear term. Hence J₂/2=c/2−d/2+η(〈A₂,C A₂〉−〈A₁,C A₁〉). It is at most 0.513c+0.313d−0.2h₀: at spectral endpoints C=0,1 the two slack matrices have diagonals 0.013,0.813 in either order and off-diagonal −0.1. Both determinants are positive. Integrate by the spectral theorem.

## RG2745E · NUMERICAL · Uniform matrix certificate
Use the [QC2653 output](../phase-2653-quadratic-conversion/experiments/control.txt), free H,K,w and graph Hilbert–Schmidt radius below 2·10⁻¹². Changing each Gram entry costs less than 5·10⁻¹² by Cauchy–Schwarz. The [rational interval control](checks/) pads rounded entries by 10⁻⁹ and uses the recorded enclosure of f. Choose an output orthonormal basis making L real triangular with rows (√H,w/√H),(0,√(K−w²/H)). Real and imaginary parts of A contribute identical independent quadratics by D. The first two rows give one four-variable block and each remaining row gives the same two-variable block. After subtracting 0.04(c+d) all leading principal minors have positive lower bounds [in units of 10⁻⁹](experiments/control.txt). The script uses exact fractions with outward integer square roots. The earlier independent-column bound did not certify positivity.

## RG2745F · PROVED · Local no-go
At L the coefficient of V(F−f) is therefore at most −0.04||A||²_HS. The same objective is smooth in the real Hilbert space of graph columns near L because all displayed Gram operations have strictly positive radicands. At every neighboring complex-linear graph the function is even in the antilinear part: conjugation by global phase i flips that part and preserves both forms. By continuity of the Hessian in operator norm and integration along the transverse segment, in some neighborhood of L one has

    V(X)(F(X)−f) ≤ V(L′)(F(L′)−f) − 0.02||A||²_HS

for X=L′+A conjugation. Paper 02 bounds the first term by zero. Thus arbitrarily small paired changes, even outside the captured triple, cannot improve the optimum. This is not a global upper bound. Planes far from the graph, including possible parity competitors, still need comparison.

## RG2745G · OPEN · Global decision
Use B to test the parity branch and exclude disconnected improving graphs or exhibit one. No radius was extracted from Hessian continuity. B–F DERIVED, priority open.
