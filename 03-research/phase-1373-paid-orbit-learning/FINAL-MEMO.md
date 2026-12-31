# CLOSED · Learning the receiver and separating drift

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the finite-dimensional uniformly dominated family of [BO1372](../phase-1372-bending-orbits/FINAL-MEMO.md), known bounded generators X,Y and unknown stationary null ω. Each pilot is an independent copy of this null with the target perturbation switched off. A data copy carries the local directions with centered X,Y as symmetric logarithmic derivatives. Each costs one launch. Keep ideal measurements with classical links between batches, depth cap L and budget N≥2L. Normalize by N times the true individual single-copy information. Distinguish the signal Fisher block at fixed nuisance from its efficient version obtained by projecting out nuisance scores as in [AIF1](../phase-741-adaptive-information/FINAL-MEMO.md).

## PO1373A · PROVED · Paid setting selection

There is a single state-independent design using L pilots whose larger relative loss in the signal block is at most

O(F(L,r,a)+L/N).

Here F is BO1372A. The lower bound for this allocation has the same order by BO1372B on data batches and the lost pilots. This does not optimize the pilot count. In particular N≥L² suffices to absorb the pilot cost since bounded r implies F≳1/L. This is a statement about local information in the full record, not a claim about a globally unbiased estimator.

The state family is affine in the commutant coordinate K. Finitely many projections separate its real linear directions: if a coordinate vanishes against all projections it vanishes on the whole algebra by spectral approximation, hence Kξ₀=0 by cyclicity, forcing K=0. Select a full rank list and split pilots evenly up to rounding. Invert the empirical probabilities by a fixed left inverse and project in Euclidean coordinates onto the closed convex domination set. For all sufficiently large L the state error e in functional norm has E e^j=O(L^(−j/2)) for each fixed positive integer j. Indeed in any even moment of a centered sample sum every surviving index appears at least twice, giving at most half as many distinct indices as factors. Use boundedness, finite dimension, contractive projection and interpolation. Small L can use a trivial receiver with enlarged constants. At fixed L the pilot frequencies take finitely many values, so subsequent choices need no measurable selection assumption.

Take full data batches of b=4n the largest multiple of four ≤L, discarding fewer than b remaining launches. Given pilots build the BO1372 receiver at the projected state. Set h=1/√n, u=h+a, U=h+â, R=estimated r. Write Q=1+C e/h with C large enough that |a−â|, |r−R| and e are bounded by (Q−1)h. Q has bounded moments uniformly. Use

G=u²/(u+r²),    Ghat=U²/(U+R²).

Since min(v,v²/r²) is increasing and at most quadruples on doubling, F(b,r,a) is comparable to G, including r=0. Also U≤Qu, u≤QU and u+r²≤3Q²(U+R²) using h≤1. Thus Ghat≤3Q⁴G. No testing of true rank is required.

## PO1373B · PROVED · Robustness of both branches

Condition throughout on pilots. Report offsets for residual bounds may use true means: constant shifts do not change the implemented POVM, and the classical score minimizes residual at the evaluation point. Only the actual settings must be computed from pilots.

If R²≤U use the uncorrected pointer with variance bU. The BO1372C expansion on the true input costs at most a constant times

U + 1/(bU) + a²/U + r²/(bU²) ≤ const·Q² U,

because a≤QU and r²≤2R²+2(Q−1)²h². Here U≤2Ghat.

If R²>U use the projected chart, directions and compact support of BO1372C. Denote the rotated scores again by X,Y. Their transformation is orthogonal, so a is unchanged. Constants in the chart are uniform independent of its smaller orbit response. The corrected meter function has Lipschitz constant O(1) and Hessian O(1/R). True and fitted rotated projection means differ by O(e) uniformly in the hidden angle. Thus the opposite half angle error has conditional moments of orders j=2,4 bounded by O((Qh/R)^j), by the same binomial calculation as OM1369B plus the shifted mean.

For the local meter generator M and half score sum H of Y the grid expansion gives

‖[M,H]Ω‖=O(√n Q/R).

Indeed the old fluctuation and grid terms cost O(√n/R). Replacing the fitted gradient by its value at the true means costs O(ne/R) and replacing fitted one-site commutator means by the true ones costs O(ne), since the probes and scores are bounded. The leading fitted term cancels exactly, including when the fitted transverse response vanishes. The double commutator and mixed operator bounds of BO1372C depend only on the uniform gradient.

Consequently the kick and mixed contributions to the fractional residual are O(Q²h²/R²) by the same half-marginal argument. For the pure rotation they are bounded by a constant times

Q²h²/R² + Q²a²/R² + Q⁴r²h²/R⁴,

using the first-order mean slope a, the second derivative bound O(r), and the conditional second and fourth moments. Since r≤R+Qh≤(1+Q)R and a≤QU, this is O(Q⁶ U²/R²)=O(Q⁶ Ghat). The compact first report costs O(1/n), absorbed here as R is bounded. Averaging over pilots now costs O(G) by the uniform tenth moment of Q. Conditional score additivity allows sharing one pilot record across all batches with no independence assumption on the fitted settings across batches. This proves PO1373A.

## PO1373C · PROVED · Efficient information under a known reversal

Suppose a known unitary symmetry fixes every admissible null and reverses both signal tangents. On each data batch independently use a fair recorded bit to conjugate the whole fitted POVM by that symmetry on all sites or leave it alone. Conditional on pilots the null data law and its nuisance derivatives coincide between branches. Both signal derivatives reverse. Thus every signal score is orthogonal to every nuisance score after averaging the bit, including pilot scores by conditional centering. Signal information is unchanged. The efficient signal block equals the ordinary one, even for singular nuisance Fisher matrices. This pays no extra launches and requires access to the symmetry. It is sufficient, not necessary.

For example take three levels with parity diag(1,−1,1), unknown full-rank parity-preserving densities uniformly bounded below, and real unit links 01 and 12 as scores. Both are odd. The tracial null and diagonal states with one or two independent adjacent gaps realize orbit ranks zero, one and two. An imaginary endpoint entry can also give nonzero mean commutator. The construction covers this entire family without supplying the true gaps to the receiver.

## PO1373D · NO-GO · Co-directed drift

Without restrictions on nuisance directions, even full-rank qubit states can defeat efficient retention. Take unknown null (I+ηX)/2 for Pauli X, with |η|≤1/2, and data scores centered X and Pauli Z. At η=0 the null derivative in η is exactly the data derivative in the first signal, while pilots see only η. The common null is tracial, so the known-point fractional loss can vanish.

Let q be the fraction of pilot launches. Projecting off drift can only reduce information to at most the information of the signal tangent minus (1−q) times the drift tangent. Its score on data is qX and on pilots is −(1−q)X. Even an unrestricted joint POVM has information per launch at most

(1−q)q²+q(1−q)²=q(1−q)≤1/4

by the additive single-direction score bound. Measuring X on all launches attains this efficient value for the first direction alone. The argument holds for fixed allocations and classical adaptive allocations by conditional additivity with q the expected fraction. Thus additional depth cannot generally substitute for distinguishing signal from drift.

The [check](checks/local.py) verifies [finite scalar comparisons](experiments/local.txt), not physical performance. Priority remains open.

## OPEN

Can the sufficient quadratic total budget be reduced by reusing data to update settings? Characterize efficient loss without an exact reversal and with priced hardware. No claim of global risk, experimental gain or grand closure follows.
