# Two freely chosen flags and one conditional count

> **2026-12-30 correction** [ED–EG](DISK-RISK.md). Multiply scaled traces by 2/3 to obtain Fisher information. DT reports scaled trace. DU uses physical trace for asymptotic risk. Its finite arithmetic is superseded by EE. Historical replay outputs retain their original units.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DO–DR](FLAG-COUNTER.md). The floating exploratory search identified a spread Fourier set. The [integer interval replay](checks/free_flags.py) covers the full parity-balanced family. [Output](experiments/free_flags.txt). Priority OPEN.

## AP1827DS · PROVED · Coherent flag mixing can be simulated
Keep DO's model. Allow any first normalized superposition of the retained h flags and any orthogonal second flag mode depending on the first bit. Choose one passive normalized partner mode using both bits. The flag sector and partner sector stay separate. Only these three counts are recorded besides settings. This entire experiment on the disk is simulated by randomly choosing a tree of distinct site counts, then using the original conditional partner rule and ignoring the random choice.

Indeed after tracing u the one-site state is diagonal in h occupation as a block matrix on the partner space. The intact branch superpositions have either one u and no h or one h and no u, and the single sector is scalar. Thus one can first draw independent Bernoulli p site flags. Given those flags the conditional last-count probability is affine in the individual centered flags by DO, including after the passive partner projection. On a specified path of the adaptive flag tree the two tested orbitals f,g are fixed. Their commuting outcome effect equals the one for this fixed pair. The unconditional flag state is proportional to a scalar on each number sector, hence the path bits are independent Bernoulli p. Given bits F,G the posterior mean site occupation at j is

    p + (F−p)|f_j|² + (G−p)|g_j|².

To see this, the prior commutes with the outcome projection. In the completed f,g basis the conditional one-body matrix has diagonal F,G,p,…,p with zero off-diagonals. Its site diagonal gives the same mean as the classical posterior because the prior is diagonal in the site basis.

For a fixed first bit the two rows of squared moduli have unit sums and column sums at most one. They are the marginals of an ordered pair of distinct sites. For example complete by equal rows of the remaining column deficits divided by n−2 and decompose the doubly stochastic matrix into permutations. Such a decomposition follows by successively removing the smallest weight along a positive perfect matching and renormalizing. A matching exists because any k rows have at least k neighbors by column capacity. For n=2 no completion is needed. The first marginal is independent of the first bit. Sample the first site and pre-sample a second site for each first-bit possibility via these conditional distributions. Both bits have the same probabilities for every such selection. The posterior formula and affinity now give the same conditional last-count law. Equivalently this is a randomized site **tree**, with the second site selected on the observed branch. The two possible second sites need not coincide. Retaining the seed can only improve inference.

## AP1827DT · PROVED · Optimization over sites and trees
Set n=16, δ=1/8 and p=2/5. Optimize center Fisher trace per block. For a pair let m be the squared optimal singular value with both weights one in DP and h₀ the squared value for weights q,−p. In all pair types below the mixed value is invariant under swapping weights. Given first bit zero the expected trace is (q p² m+p h₀)/q², and given one it is (p q² m+q h₀)/q². The latter is q/p times the former. Thus both branches prefer the same second site. The best tree is attained by a fixed pair with score

    (8/25)m + (4/3)h₀.

For Fourier A put v,g equal to the off-diagonal entries of the two retained pair Grams. They are minus the respective omitted Fourier sums divided by 16. For weights x,y the squared singular values have sum and product

    (35/64)(x²+y²)+2xy Re(v conjugate(g)),
    x²y²(25/64−|v|²)(49/64−|g|²).

These follow by trace and determinant. For B, within-pair positions give DP. Nonadjacent distinct pairs give orthogonal columns and trace 7/16. For neighboring pairs the only cross overlap is between one projected v and the other projected g, of squared modulus 3/64. Group these two vectors on one side and the two mutually orthogonal remaining vectors on the other. The weighted coherence plus its adjoint is off-diagonal between those sides. Its maximal absolute expectation is the largest singular value of the off-diagonal block. This remains true after any common phase rotation of the coherence since each private vector can be rephased independently. The squared values have sum (35/64)(x²+y²) and product x²y²(35/64)(32/64), by the Gram determinant. Thus arbitrary complex modes are covered, and slope direction is free.

For A allow any six v frequencies with three of each parity and any two g frequencies of opposite parity. Common translation and multiplication by an odd unit modulo 16 take the g set to {0,1}, preserving the v condition and permuting site differences up to common phases. The replay checks all 3136 remaining v sets at eight separations, using integer bounds for the cosines by nested square roots. The Gram discriminants are nonnegative by construction. No independence of the rounding errors is assumed.

| Optimized trace | Certified interval |
|---|---|
| Original A, best separation 1 | (.563959,.563960) |
| Maximum over allowed A | (.563959,.563960) |
| Spread A, v frequencies 0,4,5,11,13,14 | (.492833,.492834) |
| Minimum over allowed A | (.492833,.492834) |
| B, adjacent pairs | (.504935,.504936) |
| B, best within pair | (.600787,.600788) |

Thus B beats even the best allowed A by over 6.5 percent. The earlier 37.3 percent comparison was for designated sites. These results concern a restricted decoder and a parity-balanced Fourier family. They do not bound general collective J.

## AP1827DU · PROVED · Disk risk with free flags
The DQ asymptotic minimax constant 4/I holds with the optimized traces above. DS bounds all adaptive flag choices, every conditional binary law remains affine and the optimal fixed pairs realize arbitrary slope phases, so both sides of DQ apply. The DR center nuisance calculation also persists with nominal settings.

> **RETRACTED numerical risk calculation, retained for audit only.** For the **spread** A and B at known transmission use DQ with m=5000 blocks and prior width w=.3. For r=||θ||≤R=3/7, the pointwise inflation obeys

    f(r) = 1+r/3 + r²(7/9+2r/9)/(1−r/3−2r²/3).

Bound the last coefficient at R. The cosine prior gives E r² < .024 and E r < .155. Thus the mean inflation is bounded by the rational value in the replay, uniformly even with history-dependent controls. The ratio of B's attainable worst risk to the lower bound on spread A's minimax risk is below .97 by substituting the trace enclosures and π²<10 in DQ. This uses 100000 input copies including padding. It is a comparison with a specified alternative design, not a finite-budget separation from the best Fourier design. No claim about hardware feasibility follows.
