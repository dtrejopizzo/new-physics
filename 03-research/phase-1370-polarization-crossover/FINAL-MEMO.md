# CLOSED · Uniform crossover for a polarized spin

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep the [CD1368D](../phase-1368-centralizer-depth/FINAL-MEMO.md) known local experiment and [OM1369D](../phase-1369-orbit-meter/FINAL-MEMO.md) coherent batch cap L, with arbitrary classical adaptation between batches. Write X,Y,Z for Pauli matrices, ρ=(I+rZ)/2, 0≤r≤1/2, g=√(1−r²). The two unit scores are X and D=(Z−rI)/g. Subscript b means the sum on b fresh sites. Let δ be the optimal larger fractional Fisher loss. Define

m(L,r)=min(L^(−1/2),1/(Lr²)),

omitting the second term at zero. We prove m/64 ≤ δ ≤ (2/√3)m. Constants are uniform in r. No claim of an exact switching coefficient.

## PC1370A · PROVED · A weighted commutator converse

In a batch let σ=ρ^⊗b and write l for the sum of absolute information losses. Put tan θ=1/√b, c=cos θ, s=sin θ, U=cI+isY, w=√ρ U √ρ=cρ+isgY/2 and W=w^⊗b. The contraction between the two square roots need not be self-adjoint. Since i[X,D]=2Y/g,

|tr W i[X_b,D_b]|=2bs c^(b−1)=2√b (1+1/b)^(−b/2)≥√b.

For a finite POVM with effects E_j subtract the two classical scores from the respective sums to obtain A_j,B_j. The CD1368A residual identity gives l=Σ tr E_j(A_j σ A_j+B_j σ B_j). Inserting the resolution of identity on the left and expanding each W[A_j,B_j] gives

A_j W B_j − B_j W A_j + [W,X_b] B_j − [W,D_b] A_j.

After tracing against E_j, the first two summed terms cost at most l by Hilbert–Schmidt Cauchy–Schwarz and the unitary between square roots. For example split the third product as √E_j [W,X_b] σ^(−1/2) times √σ B_j √E_j. Summing and using completeness yields

√b ≤ l + B√l,   B²=Σ_{T=X,D} ‖[W,T_b]σ^(−1/2)‖²_HS.

Pass to general outcomes by common finite score partitions as in CD1368A. The inverse here is finite at each b. The tensor estimate below avoids paying its exponential operator norm.

Write u=wρ^(−1/2) and a_T=[w,T]ρ^(−1/2). The tensor derivative places a_T once among b−1 copies of u of unit Hilbert–Schmidt norm. Thus B² is the sum of b‖a_T‖²+b(b−1)|tr u* a_T|². Direct multiplication gives

[w,X]=icrY+sgZ,    [w,D]=−sX,

Σ ‖a_T‖²=4(c²r²+s²g²+s²)/g²,    Σ |tr u* a_T|²=4r²s²/g².

For the second identity cycle the trace to pair T with ρ^(−1/2)(U*ρU−ρ)√ρ. The X and D components have magnitudes 2rsc/g and 2rs²/g. Hence B²≤12(1+br²) using bs²≤1 and g²≥3/4. If l<b m(b,r)/32 then l/√b≤1/32 and B²l/b≤24/32 since (1+br²)m(b,r)≤2. This contradicts the display. Conditional scores add in information, so summing over adaptive batches of sizes b≤L at fixed total budget gives maximum fractional loss at least m(L,r)/64.

## PC1370B · PROVED · Two compatible readout strategies

First read D_b with a Gaussian pointer of variance √b/g and then X_b sharply. The first absolute loss is at most the pointer variance. The ignored pointer rotates around D and leaves ρ invariant. Thus the X residual costs at most b‖[D,X]‖² divided by four times that variance, also √b/g, by CD1368B.

Alternatively measure total spin j and X_b jointly. To see the decomposition, set J_a equal to the corresponding Pauli sum divided by two. The commutation relations give [J_z,J_±]=±J_± and [J_+,J_-]=2J_z with J_±=J_x±iJ_y. Start at a highest weight j and lower. The squared lowering coefficient at weight m is (j+m)(j−m+1) by induction from the commutator, so the chain ends at −j. Its orthogonal complement is invariant by adjointness. Iteration decomposes the space, and the projections grouping chains of equal j commute with X_b. Subtraction of successive weight dimensions yields multiplicity binom(b,l)−binom(b,l−1) at j=b/2−l.

The X score is captured exactly. To bound D loss ignore the X label. In a spin sector put K=j−J_z. Since the null weights at J_z=m are proportional to ((1+r)/(1−r))^m, K has a geometric law with ratio q=(1−r)/(1+r) truncated at 2j. The D report given j is the conditional mean. Its absolute loss is 4 E Var(K|j)/g². For r>0 applying (q d/dq)² to log[(1−q^(2j+1))/(1−q)] gives

Var(K|j)=q/(1−q)²−(2j+1)² q^(2j+1)/(1−q^(2j+1))² ≤ g²/(4r²).

Hence the largest fractional loss is at most 1/(br²). At r=0 the j label alone has zero longitudinal information by weight symmetry. Even retaining X_b cannot restore it in that scheme: a π rotation about x fixes the effects and reverses Z_b at the tracial null. The pointer scheme is essential to the stated uniform construction. Choose b=L and the better bound, repeating full batches as needed. The [rational check](checks/local.py) verifies [160 finite distributions](experiments/local.txt) for the j-only longitudinal statistic and the witness constants. The proof covers all b.

## PC1370C · PROVED · Nonuniform limit

The two branches meet at Lr⁴=1. Thus the minimum depth to retain both fractions ≥1−ε has order min(ε^(−2),1/(r²ε)), uniformly as ε decreases. For instance r=L^(−1/3) gives br² diverging at b=L, yet the optimal loss is still of order L^(−1/2). Distinguishability from the tracial state is not the transition criterion: measuring Z on L copies already separates r from zero by thresholding the average at r/2 with each error ≤4/(Lr²) by Chebyshev. This example concerns a known operating point and ideal coherent batches. It does not account for the cost of learning r, implementing spin resolution or controlling an electronic detector.

## OPEN

Determine when the fourth-power transition survives outside a two-level system, particularly with degeneracies and no rotation symmetry. Seek a uniform converse using the departure of the scores from the state centralizer and a matching construction. Priority and all grand gates remain open.
