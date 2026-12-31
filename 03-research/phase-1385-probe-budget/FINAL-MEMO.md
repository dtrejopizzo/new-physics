# CLOSED · Full Fisher frontier under a probe budget
## Record check
[Coverage](bibliography/). DERIVED, priority OPEN. Combine [FW1384](../phase-1384-flip-witness/FINAL-MEMO.md), [PC1382](../phase-1382-prefix-cost/FINAL-MEMO.md) and [UC1381](../phase-1381-unwarned-checkpoints/FINAL-MEMO.md).

## PB1385A · PROVED · Common feature space
Use independent spins (I+xX+zZ)/2 at zero, perfect capture, independent destructive stopping probability 1/n in each gap up to planned end n. Before then use any finite deterministic sequence of independent Gaussian pointers with position variance one, each translated by a real weighted X or Z sum over arrived spins. Charge A=Σ_{j,i} a_ji² for coefficients on the uncut preterminal path. At a cut only pointers survive, with even arbitrary collective pointer POVMs allowed. At n allow arbitrary terminal control. Classical immediate readout is included by deferring measurement since probes are fixed.

Consider the X direction. For each site put q_i(t)=Σ a_ji² over X probes through slot t, h_i(t)=exp(−q_i(t)/2). In the independent pointer momentum representation of FW1384 write B_i(t)=U_i(t)* Z U_i(t) for the rotated Pauli and y_i(t) for its Y coefficient. Before arrival set B_i=Z. Then B_i(t)/h_i(t) is a matrix martingale. Indeed the next local rotation multiplies U_i on the left, and conjugation of Z by that rotation averages to Z for a Z probe and exp(−a_ji²/2)Z for an X probe, by momentum variance 1/4. In particular f_i=y_i(n−1)/h_i(n−1) has conditional expectation y_i(t)/h_i(t) at every prefix. Since the coefficient vector has length one and mean h_i times the Z unit vector,

||f_i||² in real L² ≤ exp(q_i(n−1))−1.

Keep sites i<n with q_i(n−1)≤1. Their count m≥n−1−A and Σ||f_i||²≤(e−1)A. Strong sites are excluded only from the witness, never from the measured record.

For prefix t<n let l_t=t−F_X(t). Apply FW1384A with weights b_i/h_i(t) on arrived kept sites. By FW1384B the denominator is bounded by e||b||²+||Σ b_i E_t f_i||². Future sites have E_t f_i=0. Conditional expectation contracts the norm, so for arbitrary b on all kept sites,

|Σ_{i≤t} b_i|² ≤ l_t (e||b||²+||Σ b_i f_i||²).

Thus one and the same positive matrix G=eI+F*F, F having columns f_i, works for every stop. This step needs no linearity of the reports. The Z direction exchanges the axes.

## PB1385B · PROVED · Converse
Let K be the budget cap A≤K and E the larger of the two expected absolute deficits. For K≤n/4 and n≥8, m≥n/2. Use just the stops at kept sites, in order. Their left rows form the m by m lower triangle L of ones. Choosing b=G⁻¹ times each transposed row yields

4nE ≥ tr(LG⁻¹L*) 

since each early stop has probability at least 1/(4n). For the first k right and left singular vectors v_j,u_j, Cauchy applied to G^(−1/2)L* u_j and G^(1/2)v_j gives

(Σ_{j≤k} s_j)² ≤ 4nE (ek+(e−1)K).

By PC1382B s_j≥m/(πj). Taking k=max(1,ceil K) yields E≥c n log²(2+K)/(1+K), uniformly including zero. Independently, the no-cut event has probability at least 1/4 and its whole record is a POVM on n inputs. [CD1368B](../phase-1368-centralizer-depth/FINAL-MEMO.md) gives summed deficit Ω(√n) there. For K>n/4 this floor already dominates the other order up to constants since log²(2+K)/(1+K)=O(1/√K).

## PB1385C · PROVED · Attainment in order
For 0≤K≤√n log₂(2+n), the infimum of E divided by expected duration is therefore of order

max{1/√n, log²(2+K)/(1+K)}.

To prove the upper side, for K<2 ignore all early records. Otherwise set H=ceil(log₂(2+K))+1 and w=max(1,2nH/K). Use UC1381 with leaf B the next power of two at least w and variance w (equivalently unit noise and weights 1/√w). There are at most H active levels since n/w≤K/(2H). Disjoint support within each level costs at most 2n/w for both axes, hence the cap holds. At any cut at most B sites are omitted and at most H retained intervals each cost w in pointer noise. The total opposite-axis disturbance is at most nH/w by UC1381C. At planned end substitute the weak-then-sharp cost √n for omission and noise. Thus E≤2w+Hw+nH/w+√n. Here nH/w≤K/2=O(nH²/K) because K/H is increasing up to constant factors and K≤√n log₂(2+n) (directly split at √n). Also w=O(nH/K) in this range. Expected duration is between n/4 and n. This proves the claimed order, attained with classical records alone.

## Scope and falsification
For larger K one may stop spending at the crossover, giving O(log n/√n). The converse then leaves a gap down to Ω(1/√n). Extending the decreasing budget term alone indefinitely would contradict the terminal floor. Concentrating arbitrary strength on a few sites cannot evade part B. In particular achieving O(1/√n) would require K=Ω(√n log² n) by part B (first infer K=Ω(√n), then substitute into the logarithm). This necessary cost does not prove sufficiency. Summed squared coefficients are a dimensionless coupling resource, not a bound on bandwidth or energy without a control model. Next test whether strong overlapping readouts can reach the floor without destroying terminal information. Feedback and other coupling families remain open.
