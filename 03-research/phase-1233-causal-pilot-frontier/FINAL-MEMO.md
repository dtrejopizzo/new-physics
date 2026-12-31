# CLOSED · Exact cones versus short time

## Record check

[Design](DESIGN.md), [screen](bibliography/), [nonlinear obstruction](../phase-1232-majorana-pilot-bound/FINAL-MEMO.md), [interleaved validation](../phase-1230-coherent-router-drift/FINAL-MEMO.md). Work after ideal endpoint dephasing in coordinates undoing the intended permutation. For occupation input x on d rails write P_x for the joint output count law, F(x)=P_x(Y≠x), and f=E_X F(X) for independent fair pilot bits. Require the same conditional channel for test strings and pilots. A closed register or fixed independent environment suffices. This assumption is stronger than the linear bath comparison of 1232. Arbitrary input-dependent hidden baths are excluded. For a closed register the memory comparison in OC1231B applies after initial dephasing.

## CF1233A · PROVED · Sharp cone law

For each output i choose a set C_i of input bits including i. Assume for every subset A of outputs the joint marginal on A depends only on the input on the union of C_i over i in A. This holds for a layered local quantum circuit with backward cones: pull a product of occupation projectors through the circuit. At each layer disjoint gates cancel outside the current support, and a fixed environment is traced in the same state. Even fermionic gates commute with disjoint observables. Include the intended input label separately when needed.

For any pilot distribution π with positive coverage define

    p(x)=min_i π{X agrees with x on C_i}.

Then p(x) F(x) ≤ E_π F(X). Indeed, for each independent pilot X form A(X) of all outputs whose entire cones agree. On this subset the pilot and x have the same target bits and joint output law. Hence the pilot failure probability dominates the probability under P_x of a failure in A(X). Average over X independently of a draw Y under P_x. On Y≠x select its first failing label. Its probability of inclusion is at least p(x). This proves the inequality without independence of output failures or a factor counting the number of rails.

For fair bits and |C_i|≤b this gives max F≤2^b f. Equality is possible in the class allowing a local vacuum sink: conditionally exchange a target with that sink when b−1 neighboring controls are full. Only the all-full pattern on these b inputs fails. The controlled exchange can be built as in MP1232D with the sink as the second target. Its local depth may grow with b. For a closed b-site register exchanging two targets instead gives ratio 2^(b−1). A nearest-neighbor circuit of depth L on a line with identity target has b≤2L+1. These are support bounds, not claims about the smallest possible circuit depth.

## CF1233B · PROVED · Continuous-time bound with an additive allowance

Consider a finite open chain with one fermionic mode per site, identity target, bounded piecewise continuous even nearest-neighbor Hamiltonians, and ℏ=1 in this section. Each bond term has norm at most J in angular frequency units. On-site terms may be removed by an even local interaction picture which preserves occupations. Let T be the duration. For integer R≥0 put

    B_R = (8/3) Σ_{n≥R+1} (6JT)^n/n!.

Then

    max F ≤ 2^(2R+1) f + d B_R.

Here is a direct proof of the propagation estimate. Let τ_t be Heisenberg evolution. For a unitary Majorana flip B_j=a_j+a_j* define C_j(S,t) as the supremum of ||[τ_t(O),B_j]|| over even norm-at-most-one operators supported on S. Initially this is bounded by 2 times the indicator of j in S. Differentiate the commutator. Only bonds e meeting S contribute to [H(t),O]. By Jacobi the term commuting the evolving commutator with the sum of these evolved bond terms generates norm-preserving unitary conjugation. The remaining terms have norm at most 2J Σ_{e meeting S} C_j(e,t). Integration gives the recursion with this integrand added to the initial bound. Iteration yields paths of n bonds starting at S, each meeting its predecessor and ending at j, weighted by 2(2JT)^n/n!. The remainder vanishes by factorial decay since after the first bond at most three next bonds are possible.

For a single site i, at most 2·3^(n−1) paths occur for n≥1, each ending at a bond containing at most two sites j. Reaching |i−j|>R needs n≥R+1. Hence Σ_{|i−j|>R} C_j({i},T)≤B_R. A Majorana flips an occupation string up to phase. Changing input j therefore changes the expectation of a product of evolved single-site success projectors by at most the sum of their commutator bounds, by telescoping the product. This includes products whose size grows with d.

Take C_i the radius-R interval. For the random subset A(X) above, flip every differing input bit in turn. Each is outside every included cone, so the joint all-success probability changes by at most |A(X)| B_R. To avoid boundary inflation independently thin membership of each matched i by probability 2^(|C_i|−(2R+1)). Each retained label now has inclusion probability p=2^−(2R+1). Averaging the first-failure argument costs at most dp B_R, giving the claimed estimate after division by p. One may optimize over R or cap by one. The dimension factor in the additive term is explicit.

## CF1233C · NO-GO · Time, range, amplitude and first derivative alone do not bound the ratio

For any fixed positive duration T, interaction norm cap J and slew cap S, allow independently signed nearest-neighbor hopping, on-site occupations and nearest-neighbor density products on a closed line. They are at most two-body, even and number conserving. There is no finite constant depending only on T,J,S bounding max F/f for all lengths. This concerns exact ratios at arbitrarily small error, not a macroscopic failure in arbitrarily short time.

First, the real Lie algebra of the anti-Hermitian controls contains i n_j n_a for arbitrary distinct sites. Indeed adjacent hopping exponentials of angle π/2 permute occupations up to orbital phases and generate all site permutations. Conjugation by a control exponential preserves the Lie algebra by the convergent adjoint series and finite-dimensional closedness. These finite-angle conjugations establish membership only; they are not charged as short physical pulses. On the last two sites a,b let X=a* b+b* a. Twice commuting a hopping generator with i n_j n_a for a fresh control j multiplies it by −n_j since [n_a,[n_a,X]]=X. Inductively the algebra contains K=−i(Π_{j=1}^m n_j)X on d=m+2 sites.

For clarity, membership implies a short word with leading term K. An elementary exponential has expansion I+tG+O(t²). If words begin with t^r A and t^s B beyond identity, their group commutator begins with t^(r+s)[A,B], with remainder O(t^(r+s+1)) by expanding (UV−VU)U⁻¹V⁻¹. Inverses change sign. Represent K by a finite real linear combination of nested brackets. Equalize their orders to a common multiple N by substituting integer powers of t, absorb absolute coefficients by positive parameter scaling and signs by inversion, and concatenate. For fixed m this gives U(t)=I+t^N K+O(t^(N+1)) in operator norm, by analytic finite products. There is no uniform remainder assertion in m.

Each elementary factor has vanishing signed angle. Implement angle α in a slot of length L by the cosine ramp of PR1229A. Choosing L=max(2|α|/J,√(2π|α|/S)) bounds both amplitude and first derivative, with zero endpoint value and slope. For fixed m the finite word duration tends to zero. Pad with idle time to reach T. This uses no minimum slot width or hard spectral cutoff.

Exactly the two strings with full controls and unequal targets have unit off-diagonal leading amplitude. For them F=t^(2N)(1+O(t)); all others have F=O(t^(2N+2)) by projecting away the input string. Thus max F/f tends to 2^(m+1) for each fixed m. Taking m large first and then t small refutes a uniform multiplicative bound. The construction is consistent with CF1233B because its absolute effect vanishes.

## Scope and next test

The strict cone result prices a failure event for every channel satisfying joint locality. The time result supplies an additive approximation for a specified lattice Hamiltonian. Neither is a hard bandwidth theorem for a continuum chiral edge. Determine whether a finite control alphabet or minimum resolvable failure probability gives a useful experimental bound at the target aperture. Priority and all gates remain OPEN.

## CF1233D · CONDITIONAL · An absolute error budget

Suppose the residual evolution after the commanded permutation satisfies CF1233B on ten sites with JT≤1/1000 (in physical units divide energy by ℏ). This is a condition on the residual in the relabeled frame, not implied by locality of the original command. With R=1 the tail is at most (80/3)(0.006)²/[2(1−0.006/3)]<0.0005 by the successive term ratio. Thus variation is at most 8f+0.0005. Use MP1232C's 100000-launch calibration protocol with its same flag thresholds and assumptions, changing the overall reward threshold to 0.204 and the target survival floor to 0.94. The null drift is at most 0.8(0.2+0.0015+0.001+16·0.0025)=0.194. The target drift is at least 0.8(0.282−0.0015−0.001−16·0.00075)=0.214. Both margins exceed 0.009, so the earlier proof retains error below 1/25 in each direction. See the [rational check](checks/cone.py) and [receipt](experiments/cone.txt). These are model tolerances only.
