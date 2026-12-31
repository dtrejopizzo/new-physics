# CLOSED · Sharp cost in the coherent obstruction

## Record check

[1075](../phase-1075-coherent-scale-obstruction/FINAL-MEMO.md) gives the pair Λ,B, the common matrix inclusion, and the real projection distance. Keep its normalized state and t=π/log 4. [Search](bibliography/) incomplete. [Checks](checks/) concern constants. No priority claim.

## BMA1 · PROVED · Upper bound

For even n≥4 let L_n(K) be the supremum of absolute real GNS leakage over common Hermitian matrices X of operator norm ≤K and normalized GNS norm ≤1, K≥1. Then with absolute constants

    L_n(K) ≍ min(1,(1+log K)/n).

We prove the upper bound first. Write S=Tr(Λ+B), so 1/2≤S≤1 by geometric summation, and ||X Λ^(1/2)||_HS≤1. Put U=B^(it), D=Λ^(it). We need

    |(U−D)_ij| ≤ C 2^(−|i−j|)/n.

The last coordinate is unchanged. On the first n the secular equation for eigenvalue μ is Σ λ_i/(μ−λ_i)=n by the rank-one determinant identity. Between successive poles it decreases from positive infinity to negative infinity and above the top pole to zero. The root μ_k immediately above λ_k satisfies μ_k−λ_k≤2λ_k/n. Indeed terms i>k sum to at most (4/3)Σ_{l≥1}4^(-l)=4/9 and terms i<k are negative. Thus μ_k≤1.5 λ_k. Its normalized eigenvector has entries proportional to √λ_i/(μ_k−λ_i), by the rank-one equation. Comparing with entry k bounds each other entry by 4·2^(−|i−k|)/n using denominator at least half the larger of λ_i,λ_k. For i≠j the two endpoint eigenvectors in the spectral sum cost at most 8·2^(−|i−j|)/n together and each remaining term at most 16·2^(−|i−j|)/n². On the diagonal the phase change is at most 2|t|/n and the remaining squared weights contribute at most 2·16·(2/3)/n² to the difference. This proves the estimate and by row and column sums ||U−D||≤3C/n.

Use DXD* as common approximation. The second block error splits as (U−D)XU* + DX(U*−D*). For the first term use commutation of U with B in the weighted Hilbert–Schmidt norm. For the second use B≤2Λ and bound

    ||X Λ^(1/2) H||_HS,   H=Λ^(−1/2)(U*−D*)Λ^(1/2).

Entries of H are at most C/n for j≤i and C·4^(i−j)/n otherwise. The first m rows have operator norm ≤C(m+1)/n by row and column sums. Each later row contributes at most K 2^(-i) C√(i+1)/n by the rank-one triangle inequality. Choose m=min(n,1+ceil(log₂ K)). If m<n the tail sum is O(√(m+1)/n) since K≤2^m and Σ_{l≥1}2^(-l)(1+l)=3. Otherwise the last row vanishes. Divide by √S and also use the trivial bound one. This controls every common matrix under both caps, without restricting its support.

## BMA2 · PROVED · Matching lower bound

Take the largest even m≤n with 2^m≤K, using m=2 if K<4. Repeat CSA2 on the first m columns with the same final anchor, using entries 1/√(m λ_i). Its operator norm is at most 2^m by the row Euclidean norm. The two initial squared norms before normalization are 1+a and 1+a+m/n, where a<1/(3m). After diagonal evolution the alternating sum vanishes and the second squared norm becomes 1+a. The difference of square roots is at least m/(3n) since √(13/6)+√(7/6)<3. Thus the unnormalized distance is at least m/(3√3 n) by CSA2. Divide X by four. This meets the operator cap even for K<4 and the normalized GNS cap since (2+2a+m/n)/(16 S)<1. As S≤1 we retain at least m/(12√3 n). This proves the claimed order, including K=1.

## Consequences and limits

For fixed positive leakage along this family the required operator norm grows at least exponentially in n, and exponential growth suffices for a fixed positive level. At K=1 leakage is of order 1/n, hence of order the squared supremal reference defect by CSA1 and the matching lower bound from CSA2 and QMR2. This does not establish a universal bounded-probe theorem. A norm cap alone is not a bandwidth or energy model. Next test whether an arbitrary inclusion permits constant absolute leakage of contractions at vanishing reference defect, including high multiplicities.
