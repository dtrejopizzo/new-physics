# CLOSED · Static information loss and modular time

## Record check

[915](../phase-915-bayes-gram-restriction/FINAL-MEMO.md) supplies the exact criterion and density of Bayesian probes. Here the issue is uniform continuity at zero across faithful means. [Search](bibliography/) remains incomplete. [Check](checks/stability.py) verifies rational examples only.

## MST1 · PROVED · Frequency dependent stability

Use the real GNS spaces K,L and real projection P of 915, with inner product linear in the second entry. Set

    δ = sup |Im ⟨x,y⟩|,  x ∈ L, y ∈ K perpendicular to L in the real metric, both unit.

Empty suprema mean zero. This is a mixed preparation covariance normalized by retained score norm and square root of separate excess risk. Indeed for ambient scores X,Y take x=P XΩ and y=(1−P)YΩ before normalization. The density proof of 915 realizes the supremum in the limit using simultaneous label pairs, with independent rescaling. It gives no uniform sample cost. For arbitrary scores the absolute imaginary Gram change is bounded by

    sqrt(det D) + δ (||P XΩ|| sqrt(D22) + ||P YΩ|| sqrt(D11)),

by expansion and complex Cauchy–Schwarz on the residuals. Here D is the separate excess risk matrix of 915. δ is the least constant by approaching a purely retained and a purely lost pair.

Let Δ,J be the ambient modular operator and conjugation. In real GNS norm the leakage satisfies

    ||(1−P) Δ^(it) P|| ≤ min(1, 2 |t| δ / (1−b²))

whenever B=(1−Δ)/(1+Δ) has norm b<1. The following regularized version needs no spectral gap, including type III. Replace the evolution by exp(−2it atanh(aB)) for 0<a<1 and replace δ,b on the right by aδ,ab. For an individual unit x in L add to this regularized bound

    2 |t| (atanh(c)−atanh(ac)) + 2 ||1_{|B|>c} W x||

to bound true leakage at x, for any 0<c<1, where W is defined below. Thus uniform spectral tail control suffices on a probe family.

Proof. W=(1+Δ)^(1/2)/√2 maps K real isometrically onto Fix J. Indeed JΔ^(1/2)x=x on K gives norm preservation and JW x=W x by JΔJ=Δ inverse. Conversely √2(1+Δ)^(-1/2) maps Fix J into the Tomita fixed space K by the same identity. W intertwines modular time. For u=W x,v=W y the original inner product is ⟨u,(1+B)v⟩. The B term is purely imaginary since JBJ=−B. Complexify the projection onto WL to E on H=Fix J+i Fix J. Then ||[E,B]||=δ by the off-diagonal blocks of self-adjoint B and because iB preserves Fix J (complexification preserves real operator norm). The odd power series and telescoping give ||[E,atanh(aB)]|| ≤ aδ Σ (ab)^(2j) over j≥0. Integrate the commutator of the exponential along time using unitarity. Take a=1 when b<1. For the tail assertion split the spectral integral at c and use the scalar phase difference bound on the inner interval and distance two elsewhere. No assertion identifies modular time with laboratory time.

## MST2 · NO-GO · Uniform stability without tail control

Fix any nonzero t. Take two equally weighted matrix blocks M₂ ⊕ M₂ with N the common diagonal embedding of the full M₂. In each block use density diag(1,q_j)/(1+q_j) with q_1=q>0 and q_2=q exp(−π/|t|). All means are faithful. Diagonal directions contribute zero imaginary form and are orthogonal to off-diagonals. On Hermitian off-diagonals with upper entries z_j the squared norm is the average of |z_j|². P averages the two entries. The imaginary forms on these planes have oriented coefficients (1−q_j)/(1+q_j) up to common sign, by multiplying matrices. Thus

    δ = |q_1−q_2| / ((1+q_1)(1+q_2)) → 0.

Yet the common Pauli X has unit norm and evolves to upper entries q_j^(−it) of opposite sign. Its projection vanishes. Leakage is exactly one. The probe example persists on tensoring both algebras with the same type III factor in a faithful normal product state. Indeed the diagonal sectors now admit weighted averaging over the blocks separately at each matrix index, with zero mixed imaginary form there. On off-diagonals the upper entry is an arbitrary factor operator Z with norm squared (φ(ZZ*)+q_j φ(Z*Z))/(1+q_j). **Caution:** these norms need not coincide. Consequently the scalar δ estimate does not automatically extend to all factor probes. The unit leakage persists on the original probe and the small defect statement here is restricted to the embedded matrix probes after tensoring. The finite faithful example already refutes a uniform theorem over all inclusions.

Next determine whether small defect survives arbitrary ancillary probes or whether they detect the hidden frequency separation. General charge reuse from phase 1072 remains independent and open.

## MST3 · PROVED · A matched ancillary probe

For the same family set h=q_2/q_1 and append an accessible qubit with density diag(1,q)/(1+q). Use the transition between system-ground with ancilla-excited and system-excited with ancilla-ground. The real off-diagonal planes now have weights w_j=(q+q_j)/(2(1+q)(1+q_j)) and oriented imaginary coefficients 0 and (1−h)/(1+h). Other matrix entries are orthogonal. In weighted Euclidean coordinates the retained unit direction is proportional to (√w_1,√w_2), the residual to (√w_2,−√w_1). Rotate the latter by i. The absolute cross covariance is

    (1−h)/(1+h) · √(w_1 w_2)/(w_1+w_2)
      → (1−h)/(1+h) · √(2(1+h))/(3+h) > 0.

Thus allowing a reference tuned to q removes this particular obstruction to detection. Normalized scores cost growing operator norm on these rare transitions. The general converse with unrestricted references remains OPEN.
