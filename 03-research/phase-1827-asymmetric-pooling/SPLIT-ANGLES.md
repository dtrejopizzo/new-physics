# Unequal principal weights and an orientation-independent ceiling

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BG–BH](ANGLES.md) by keeping both leading weights without assuming their eigenbasis is a principal frame. The coefficient cap and affine comparison were chosen after exploration. [Rational proof](checks/split_angles.py), [output](experiments/split_angles.txt). Priority OPEN.

## AP1827BI · PROVED · Inverse penalty averaging
Use the local [BM1826A](../phase-1826-balanced-compressions/BALANCED-BOUND.md) objective at the disk center and η=4/5, with decreasing missed eigenvalues x≥y≥z≥w. For y>0 define

    a = ((1−x)/x + (1−y)/y)/2,
    γ = min(2/3, 1/(1+2βa)),
    Z = αa + (5/2)(1−γ)² + 5βaγ²,

where α=43/25 and β=71/25. One local diameter has normalized optimum at most O=Z/(1+Z). Use O=1 for y=0. This estimate allows arbitrary complex rotations inside the leading plane.

### A fixed linear test
Retain only the derivative penalties on the top plane. In the real principal coordinates u_i=p_i e_i+s_i f_i of BG the penalty matrix has eigenvalues x/(1−x), y/(1−y), and need not be real or diagonal. Denote its inverse by L, with zero inverse weight for an exact constraint. Its trace is 2a. Conjugating the coefficient convention if necessary does not change this trace.

Take the imaginary source of BG. Do **not** average the estimator by conjugation or index flips. For a general Hermitian estimator denote just the imaginary parts of the BG entries by b,c_j,d_j,y_j with the signs of BG. Its squared base cost in units h includes

    2b² + Σ_j(c_j²+d_j²+y_j²/2).

For i=1,2 and j=3−i take the following signed imaginary derivative components (ordinary V amplitudes are divided by two):

    C_i = (s_i b+p_i(c_j−y_j), p_i b+s_i(d_j−y_j)),
    D_j = (s_j c_j, p_j d_j),     V_j = (s_j y_j/2, p_j y_j/2).

Here the C entries contract along u_i on the two intact inputs, outputting the complementary single in the opposite branch. The D entries contract along u_j with complementary output in the same branch. V uses the two index-j singles along u_j. Signs are chosen separately on each row. The expressions hold before any symmetry averaging: flipping both orbitals at a fixed index preserves each selected derivative entry including its direction sign, since input and output differ in precisely the derivative index parity. Thus these entries depend only on the sign-invariant part. The principal vectors are real, so imaginary extraction then gives exactly the BG calculation. No claim of penalty invariance is needed.

Write m_i=p_i s_i. Sum over i the tests

    (s_i,p_i)·C_i − 2γ m_i (s_j,p_j)·D_j + 4γ m_i (s_j,p_j)·V_j.

The result is 2b plus a nuisance functional with coefficients

    m_i (1−2γs_j², 1−2γp_j², −2(1−γ))

on (c_j,d_j,y_j). Subtract that functional using base coordinates. Cauchy in the direct sum of the derivative and nuisance costs therefore controls 2b. We compute its squared dual price below.

### Why the orientation cancels
In each row family, the lists tested on the two principal vectors are supported on disjoint input-output entries because the complementary index changes, or the input index changes for V. Thus the off-diagonal entries of L do not contribute to the dual price, even for complex coefficients. This is ordinary weighted Cauchy on full complex derivative arrays followed by taking the imaginary part. With unit eigenvalues the constrained derivative components vanish and only the finite penalty subspace enters.

The C lists each have squared length one, contributing 2αa. For direction j the D,V lists together have squared length 20γ²m_i²≤5γ². They contribute at most 10βaγ² in total. Put X_i=4m_i². The squared nuisance price for each i is

    X_i [ (5/2)(1−γ)² + (γ²/2)(1−X_j) ].

Since γ²≤5(1−γ)² and Σ X_i(1−X_j)≤Σ(1−X_i), the sum is at most 5(1−γ)². The full price is at most 2Z. Thus in units h the cost beyond 2b² is at least (2b)²/(2Z). Maximizing 2b−b²−b²/Z proves the bound. The chosen γ minimizes the displayed price on [0,2/3]. Consequently O is nonincreasing in both leading weights, as every fixed trial price increases with a.

## AP1827BJ · PROVED · Uniform bound for arbitrary passive pooling
In the [BH experiment](ANGLES.md), any N independent copies, passive mixing with empty extensions, 2N retained modes and arbitrary collective decoding satisfy

    J ≤ 61/100.

J is the two-axis quantum Fisher trace normalized by 2Nη². A shared classical record obeys the same trace ceiling by directional comparison. This holds at the disk center, without a global estimation claim.

For each site let t=x+y+z+w. Put W(u)=u/[α+(5−α)u] and P(i,j)=(W(i)+W(j))/(1−(5/2)(W(i)+W(j))). By [AX–AY](SPECTRAL-DONORS.md), either axis has bound E=2/(2+P(x,w)+P(y,z)), with zero at a pole. By local trace invariance as in BD the mean is at most

    (E+min(E,O))/2 ≤ 61/100 − (3/10)(t−2).

The second inequality is proved by the exact replay. Both E and O decrease weakly coordinatewise. Start with the unit four-cube restricted to ordered coordinates. Compare the left side at the lower corner to the right side at the upper corner. When the middle two lower coordinates equal one, E vanishes and the line is at least 1/100. Otherwise failed comparisons split a longest interval at its midpoint. In the lower child cap all subsequent upper coordinates by the midpoint, and in the upper child raise all preceding lower coordinates to the midpoint if necessary. Order guarantees coverage, including ties. The replay uses integer endpoints in units 1/32768 and exact fractions, aborting on any unresolved minimum-width cell. All 111086 terminal boxes pass. Mean trace two gives the assertion. State-independent recorded mixtures follow by averaging.

## AP1827BK · NO-GO · This comparison cannot close the gap
For (x,y,z,w)=(9/10,9/10,1/10,1/10), substitution gives E=29627/47677 and O=95656/178231. Their mean exceeds 5/9. This spectrum occurs on both sites in the endpoint dilation of AZ, with cross-site block 3I/10. The balanced theorem BM1826L already excludes that physical example. This failure isolates a loss in separating the two axes and discarding the smaller derivative weights. Next use the complementary plane in the same score comparison.
