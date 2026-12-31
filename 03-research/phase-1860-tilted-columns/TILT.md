# A two-column violation at fixed budgets
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1859](../phase-1859-binary-fidelity/FIDELITY.md) and [1858](../phase-1858-quantum-gap/GAP.md). Reopen 1859-3 with dual matrices having equal left covariance but different right orientations. We test the proposed extension of BF1859B, preserving its proved restricted version.

## TC1860A · PROVED · Dual certificate
Use the matrix star coordinates of BF1859A. For clarity select unnormalized common density P and bottom densities diag(q_{ji}) all strictly positive. Normalize by total trace Z. For column i on edge j prescribe score column √(Z/q_{ji}) a_{ji} and its adjoint, with velocity the symmetrized product with the reference. Thus the local affine family exists by faithfulness. Put R_{ji}=P/q_{ji}, v_{ji}=(I+R_{ji})a_{ji}. Then M is the sum of squared column norms and U=T−M is the sum of a*Ra. Classifier inputs are the two sums of column outer products.

Choose dual columns z_{ji} such that Σ_i z_{ji}z_{ji}*=D is the same on both edges. Then

    F ≤ Tr D + Σ_{ji} (v_{ji}−z_{ji})* R_{ji}⁻¹ (v_{ji}−z_{ji}).

Indeed for invertible allocations the quadratic gain in SA1856B separates by columns because bottom densities are diagonal. Completing the two squares as in QG1858A costs the displayed residual and z*E_j z per column. Their allocation charges sum to Tr D. This bounds every receiver by the exact allocation reduction, even when the measurement mixes columns.

## TC1860B · PROVED · Reflected block
Set N=10000, P=diag(1,N), h=(1+N)/(2N²), q=(49/100)/(49/100−h). Both edges use bottom diagonal (N²,q). The first edge uses

    a₁=z₁=(1,1)/√2,   a₂=(7/10,0),   z₂=(1,−1/2).

Reflect every vector by diag(1,−1) on the second edge. The off-diagonal dual terms cancel so D=diag(3/2,3/4) on both. The classifier densities instead have diagonals 99/100,1/2 and off-diagonals ±1/2. Their difference has trace norm 2. Thus M=2.98, L=0.49 and U=2(h+0.49/q)=0.98. All decimals here are exact. The certificate gives

    F₁ ≤ 9/4 + 2[h+q((0.7(1+1/q)−1)²+1/(4N))].

The two bottom density matrices are identical. The obstruction concerns their orientation relative to the dual alignment, not mutual noncommutation of the physical bottom densities. Indeed the dual column matrices are invertible and related by a right orthogonal transformation which mixes the two unequal weights (a diagonal sign change cannot reflect the first column).

## TC1860C · PROVED · Exact compensation
Give the first block half weight in all quadratic quantities. The missing budgets are m=3.51, l=0.755, u=0.51 for M,L,U respectively. Write b=1.19, s=(m−l)l, y=m−b−s/b, g=(s/b+Ny)/N², w=u−g. All y,g,w are positive. Use P as before and one occupied column per edge with bottom masses N² and b/w respectively, adding a second idle column of positive mass one to each. Choose

    a=(√(s/b),√y),   a'=(√b,0),   z=z'=a.

The two squared norms sum to m and the inner product is √s, giving L=l by BF1859B. The top costs are g and w. The residual bound is

    F₂ ≤ m−b+g+(b+w−√s)²/w+by/(wN).

Use a visible fair classical flag with the first conditional model unchanged and the second velocities multiplied by √2. This implements coefficients 1/2 and 1. The classifier and separate and shared gains add with these coefficients since the flag can be read first and revealing it improves any pooled measurement by Schwarz. The same construction works on full matrices with block diagonal data by pinching effects onto the flags. Hence M=5, L=1, U=1 and T=6 exactly.

## TC1860D · PROVED · Strict separation
Squaring gives 1.442<√s<1.443<b+w. Substitution of the lower endpoint into the upper bound for F₂ and rational simplification give

    C ≥ 6−(25184099761/9798999900)/2−2974283551157237/1213663803399500
      = 538572591158933224885279/237853829762906403201000 > 283/125 > 9/4.

This is a lower certificate on the optimal loss, not an evaluation of the exact optimum. It refutes the unrestricted extension of the single-column inequality. Together with FB1857A the unrestricted supremum is strictly above 2.264 and at most 2.4. Spectator tensor extensions preserve the result by QG1858C. No entropy embedding, experimental realization or general classical impossibility is inferred.

[Arithmetic check](checks/certificate.py) and [stdout](experiments/certificate.txt) verify all rational comparisons without optimization.
