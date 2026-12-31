# Protecting clicks versus learning two incompatible expectations
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1946 A–B](../phase-1946-alphabet-cost/LAW.md), [069](../phase-069-normal-envelope/FINAL-MEMO.md). Reopen 1946-4. The robust operating points, electron encoding and nuisance radius were added after fixing the nominal optimization question.

## PO1947A · PROVED · Exact observable compression
Let P be a two-dimensional signal sector of a separable infinite-dimensional space. Fix capture X=λP+(I−P), 0<λ<1, Δ=1−λ. A normalized m-label POVM E_j has physical effects √X E_j √X and one physical miss I−X. A deletion removes subeffects with total ≤eI, 0<e≤1/3, and returns a miss. Require the deleted fraction on **every** input to be at most R, e≤R≤1−e. As in 1946 this means ‖ΣB_j‖≤R whenever 0≤B_j≤E_j and √X(ΣB_j)√X≤eI. Define

    a=(1−e/R)/Δ.

The possible compressed POVMs A_j=P E_j P on P are exactly those with A_j≤aI₂.

Necessity. For any unit v in P and nonzero u=⟨v,E_j v⟩, the rank-one subeffect of 1946 A has norm c and conjugated norm b with c−b=Δu. When b≥e its scaled attack yields R−e≥eΔu/b≥eΔu/(1−Δu). When b<e the mixture attack yields R−e≥(1−e)Δu≥RΔu. Either gives u≤a.

Sufficiency. Use the isometry v↦(√A_j v)_j into the direct sum of the ranges of A_j. Realize the isometry by identifying the signal sector with its image and using the required finite number of additional dimensions from the complement. Pull back the orthogonal label projections and allocate the unused complement to one label. For these E_j, ‖E_j P E_j‖=‖A_j‖≤a by the product norm identity. Thus E_j X E_j≥(1−Δa)E_j. Apply 1946 B's compression to block diagonal ΣB_j to obtain the required guarantee. This construction assumes access to coherent mixing with the complement and operator calibration there.

Consequently a≥1/m is necessary and sufficient for feasibility. At the smallest R=e/(1−Δ/m) every A_j=I₂/m by summation. **Every protection-optimal record is blind on the signal sector before deletion**, including the miss. Uniform deletion preserves that blindness. This is a fixed m≥2 assertion for this capture spectrum.

## PO1947B · PROVED · Nominal shared decision frontier
Use Pauli X₁ and Z on the doublet. A fair question selects one axis and a fair sign selects its eigenstate. The axis is disclosed after recording. Equivalently ask for equal visibility in both binary marginals of one parent, counting misses as fair guesses. For feasible R and m divisible by four the optimal clean mean success is

    S₀=1/2+λ v/(2√2),   v=min(1,ma−1).

Write A_j=w_j I+b_j·σ with Σw_j=1, Σb_j=0. Then |b_j|≤min(w_j,a−w_j), hence Σ|b_j|≤v. The clean miss has no sign bias. Optimizing each retained answer gives advantage λΣ(|b_jx|+|b_jz|)/4≤λv/(2√2). Equality uses four equally repeated directions (±1,0,±1)/√2 with weights 1/m and Bloch lengths v/m. Report the two signs. The effective marginal contrasts on all inputs in P are λv/√2 each. The upper bound holds for any m. Equality of score need not imply tomographic completeness for every optimizer.

## PO1947C · PROVED · Exact common-attack optima at a family of budgets
Choose k divisible by four, 4≤k≤m, and a=1/(m−k/2), R=e/(1−Δa). This is inside the assumed range since a≤1/2. Put k active effects of weight w=a/2 and length w along equally repeated diagonal directions from B, and m−k inactive effects aI. Then v=ka/2=ma−1. The same B upper bound is attained even if m is not divisible by four. Use the projective construction of A with all spare dimensions assigned to one **inactive** label when possible. If all labels are active, extend one arbitrarily and compress back to the finite dilation for the following argument.

For one unknown attack held common across both signs and axes, the optimal guaranteed mean success, optimizing over all admissible receivers and decoders, is exactly

    S*=1/2+(1−e)λ v/(2√2).

Uniform deletion at rate e gives the converse from B because its miss is uninformative. For achievability answer fairly on inactive outcomes and misses. Each active effect in the finite dilation has rank one. The attack compressed there deletes scalar fractions z_j on these k coordinates. Let W be the image of the signal in the dilation and L the subspace of active coordinates orthogonal to W. It has dimension k−2. The projected signal map into active coordinates has Gram matrix vI₂. Its range projection therefore has constant diagonal a/v=2/k. The projection onto L has diagonal 1−2/k on the active block. Since X acts identically on L, the total operator budget implies

    (1−2/k)Σ_active z_j ≤ e(k−2)

by taking the trace there. Inactive effects have no support on L. Each active label contributes equally to clean advantage, so the surviving advantage is at least (1−e) times nominal. This proves the formula even with arbitrary subeffect attacks. A different attack for each signal is outside this Bayes game.

## PO1947D · PROVED · Continuous reconstruction and irreducible calibration error
Restrict now to ρ=(I+uU+v₂V)/2 on the disk u²+v₂²≤1, with U=(X₁+Z)/√2 and V=(X₁−Z)/√2. For C's receiver the two signed groups on each axis have clean probabilities λv(1±u)/4 and λv(1±v₂)/4. Their differences recover both expectations from repeated copies. No claim of sharp joint values or recovery of the third Bloch coordinate follows.

At exact outcome frequencies with unknown stationary deletion define f(t)=t/[√2(2−t)]. The minimax trace-distance radius for this receiver lies between f(e) and f(R), and **equals f(e) for k≥8**.

For an upper bound each active deletion fraction is ≤R by A. One cannot infer a per-group cap of e just from the overall mean in C. With at least two copies per direction, however, average the budget over the subspace of that group orthogonal to its one-dimensional signal image. Its projection has constant diagonal 1−4/k there and lies in L. The trace test gives mean deletion ≤e in that group. Thus use t=e for k≥8, otherwise t=R.

With probabilities rescaled by λv/4, each coordinate x has two observed numbers in [(1−t)(1±x),1±x]. If x≤y are both feasible then (1−t)(1+y)≤1+x and (1−t)(1−x)≤1−y. Adding gives y−x≤2t/(2−t). Take midpoints of the two coordinate intervals and project to the unit disk. Euclidean projection cannot increase distance to the true point and trace distance is half Euclidean distance, giving f(t).

For the lower bound put δ=e/(2−e). All four inputs (±δ,±δ) are physical. For each, delete at rate e on the larger side of each pair and zero on the smaller, with no deletion on inactive labels. These fixed input-attack pairs are allowed in minimax estimation without calibration data. Every active label now has the same probability across all four pairs because (1−e)(1+δ)=1−δ. Inactive labels and the miss also agree. Opposite corners give radius at least f(e) by the triangle inequality, even for arbitrarily many trials with that same unknown response. This nuisance ambiguity does not contradict C, which evaluates one common response averaged over a known ensemble.

### Numerical example by substitution
For m=6, k=4, e=1/5, λ=1/2, the smallest protection budget is 12/55, giving no clean information. At R=8/35 the shared guaranteed success is 1/2+1/(10√2). At m=10, k=8 and the same e,λ one has R=12/55 and success 1/2+2/(15√2). The latter receiver's uncalibrated radius is exactly 1/(9√2).

## PO1947E · CONDITIONAL · Continuum electron encoding
Assume a single positive-energy particle in L²(ℝ₊,dE), ideal mode control, and canonical Fourier time readout defined by zero extension to the line followed by the unitary Fourier transform with kernel exp(−iEt/ℏ)/√(2πℏ). Its time probabilities define a normalized POVM by compression. Choose a normalized packet f₀ supported in a positive finite band of width less than Ω (here Ω is an energy separation), and f₁(E)=f₀(E−Ω). Set P to their span. The difference of the two band probabilities gives Z. Twice the cosine moment at angular frequency Ω/ℏ gives X₁: Fourier multiplication by either exponential translates energy by ±Ω, whose two compressions sum to the two off-diagonal matrix units by disjoint support. On the doublet the bounded readouts therefore encode two noncommuting operators. The C record recovers both moments on the real disk when calibrated.

This is an exact embedding conditional on the ideal capture filter X and arbitrary coherent mode mixing. It is not a derivation of that filter from a finite-time gate, a many-body channel or a real detector. It does not assert an advantage over all marginal strategies.

## PO1947F · NUMERICAL · Controls
[Code](checks/control.py), [output](experiments/control.txt). Rational checks of operating points, group trace identities and ambiguity corners. No simulation of hardware or priority claim.
