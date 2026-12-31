# How much energy-basis mixing is necessary to beat the cutoff power?
## Record check
[Design](DESIGN.md), [1965 C](../phase-1965-modular-inversion/LAW.md), [1968 A](../phase-1968-cutoff-converse/LAW.md), [1970](../phase-1970-suffix-tilt/LAW.md), [screen](bibliography/). We use operator blocks before the thermal slice. The stronger flip estimate below requires a separate counting argument.

## CB1971A · PROVED · Statement
Keep the fixed p,λ and inversion interval of 1970. Put q=q₀ and h=h₂(q) from 1970A, so K(q)≤2. For a sequence of encoders with d coherent levels, assume the following property on the first N sites. A retained classical label, possibly refined without changing the actual readouts, specifies a measurable mask A of at most k sites there. Within the group of labels with mask A, every label event has an input effect block diagonal in the energy words on J={1,…,N} minus A. Blocks act on the mask and the whole tail with no diagonality requirement there. Almost every such label is possible on at most d distinct J words, using the faithful conditional baseline on all other sites. This support condition follows for finite-input refinements with label effect densities of rank ≤d, since each nonzero diagonal block costs at least one rank. If the input prefix is shorter than N, read the unused energy bits into a refinement. The property concerns effects of the label, not the final decoded POVMs.

For every δ>0 and fixed 0<ε<δ/2, suppose k=o(N). No sequence with

    log₂ d ≤ (1−ε)Nh,     g ≤ 2^{−(2+δ)N}

is possible as N→∞, where g is mean Shannon regret. In fact, for any fixed ε in (0,1) the proof works by choosing the buffer below independently of δ. Consequently encoders satisfying the property for all N proportional to log d have optimal loss exponent 2/h, since 1970 already gives achievability with empty mask. A sequence strictly beating that exponent must, for a suitable prefix proportional to log d, violate the support condition or require masks of size Ω(log d) in every such refinement. This is a worst-label statement, not a bound on the average number of mixed sites.

## CB1971B · PROVED · Unsliced invertibility
For question X let T be its optimal posterior, U=λΣ 2^(−j)e_{01,j}, and use the paired nonlinear series G of 1965C. Write T=U+U*+G+G*. For any j let w=2^(−j). The operator block from bit 1 to bit 0 of G+G* has norm ≤γλw with γ=419/517.

Indeed in each ordinary monomial in U,U* expand by site. A nonzero 01 entry requires at least one upper matrix unit on site j. For a length n word with a upper letters the sum of norms contributing is bounded by a w λ^n by the union bound on its dyadic site weights. The adjoint word has n−a upper letters. Pair the two with their equal absolute coefficients. The derivative sum of 1965C bounds Σ n |coefficient| λ^(n−1) for G by γ. Thus no tail averaging is needed. This is not a grade selection on a single unsliced entry.

Replace U by the prefix U_N to form T_N. All preceding bounds hold for j≤N. For z∈[32,33] and either sign put R_N=(zI±T_N)⁻¹, R_T=(zI±T)⁻¹. For any pair of J words x,y differing at j, the corresponding block K=(R_N)_{yx} on the mask is invertible with

    ||K⁻¹|| ≤ 10·33²/(λw),     ||R_N−R_T|| ≤ 4λ 2^(−N).

Indeed the linear resolvent term has block within γλw/z² of a scalar ±λw/z² times identity. Compressing to fixed values of other J bits preserves this estimate. For higher powers delete site j as in 1968A. The change of T_N is bounded by 4λw by 1965C, and both norms are ≤1/5. Telescoping gives error ≤4λw/z² times Σ_{l≥2} l/(5z)^(l−1), below (1−γ−1/10)λw/z². The inverse bound follows by a Neumann series. The second estimate uses 1966B and the inverse identity.

## CB1971C · PROVED · Trace comparison on each mask
Fix A and average its label subprobabilities at word x of J using normalized trace on A and thermal state beyond N. Call the resulting measure μ_x. Let a_j be the supremum of absolute differences on events between μ_x and μ_y for a j-flip. With constants independent of A,N,d,

    E_p a_j² ≤ C_p,λ 4^j [ (2p)^(−k) g + 4^(−N) ].

To prove it use the common z and sign from 1970B, the stored label projection F of any event in the group, L=W*FW and the error D there with s(D*D)≤5g/2. Let e_x² denote the expectation of D*D in the same conditional state used for μ_x. Its p-mean is ≤(2p)^(−k)5g/2 by density comparison on A only. After thermal slicing beyond N, the y,x block of [L,R_N] is L_y K−K L_x with L_x,L_y now the sliced diagonal blocks. Multiply on the right by K⁻¹ and take normalized mask trace. The result is μ_y(event)−μ_x(event) by cyclicity, without assuming K unitary.

For [L,R_T]=D*FW−W*FD the resulting trace pairing has modulus at most ||K⁻¹||(e_y+e_x): represent the tail by a common state vector and use normalized Hilbert–Schmidt Cauchy–Schwarz on the two columns indexed by mask basis vectors, moving K⁻¹ to the W column using cyclicity when needed. The replacement commutator costs at most 8λ2^(−N)||K⁻¹||. Taking the supremum and averaging the squared estimate over the other bits proves the bound, since p is the smaller single-bit probability. The truncation error is deterministic. We will use the separated form

    a_j ≤ C_p,λ 2^j(e_x+e_y) + C 2^(j−N).

## CB1971D · PROVED · Changing measure only on the unreplaced bits
Take M=floor((1−ε/2)N). Draw independent words U,V on the first M bits with biases q,p and a common suffix of bias p through N, ignoring mask coordinates. For each A replace U by V in increasing order on J through M. Uniformly over masks the expected endpoint event distance tends to zero exponentially in N.

Here are details needed because the number of masks may grow. On the unreplaced bits after j the log likelihood to base two has mean at most (M−j)K(q). With probability at least 1−N exp(−cN) all steps have log likelihood at most this bound plus δN/2. Indeed centered one-bit increments are bounded, and for sufficiently small fixed t>0 their natural exponential moment is ≤exp(tδ/4) by differentiability at zero. Markov's inequality and a union bound suffice. For each step enlarge the good event to just its suffix constraint. The first term of C then contributes at most

    C_p,λ 2^j [(2p)^(−k) g 2^((M−j)K(q)+δN/2)]^(1/2)

by Cauchy–Schwarz and change of measure. This is exponentially small by k=o(N), K(q)≤2 and A. The second term sums to O(2^(M−N)) without tilting. Charge the bad event once using subprobability masses at most one. There are at most Σ_{l≤k} binom(N,l)=2^o(N) masks by the binary entropy bound. Hence the total expected endpoint distance over masks is exponentially small.

## CB1971E · PROVED · Support contradiction
At the U endpoint sum the expected total masses over masks. The sum is ≥2^(−k): replacing the normalized trace on each mask by the actual product law (q before M including M, p later) increases any positive expectation by at most 2^k, and the actual label masses sum to one. For each mask test the event that the label support includes the current U word on J with its suffix. This event has full μ_U mass, using simultaneous densities for the finitely many words. Faithfulness on the mask and tail preserves the null events.

At the V endpoint, conditional on V and the common suffix, each possible label covers at most d words on the unmasked leading bits. Their q-product mass is exponentially small uniformly: their length m≥M−k satisfies mh−log₂ d≥εNh/3 eventually. The probability of information content below mh−εNh/6 decays exponentially by the same bounded increment argument, and all other covered words have combined mass at most 2^(−εNh/6). Sum over masks and use D to transfer this estimate back to U, contradicting the subexponential lower bound. This proves A. For the exponent consequence choose N just above log₂ d/h by a sufficiently small fixed factor if the claimed exponent is strictly larger than 2/h. A subsequence with k/N→0 would contradict A.

The rank-one product X measurement of 1970E has nonzero entries between every pair of energy strings, requiring the full mask at every prefix. This verifies a genuine limitation. The proof neither establishes that such delocalization helps nor excludes it.

## CB1971F · NUMERICAL · Controls
[Checks](checks/control.py) test the inverse margin, nonunitary trace cancellation, mask enumeration and upper-letter counting. No numerical optimizer is used.
