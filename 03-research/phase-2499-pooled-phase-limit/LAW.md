# A full-record testing obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CH2498](../phase-2498-calibrated-histories/LAW.md), [PM2497](../phase-2497-phase-mixtures/LAW.md), [SP2492](../phase-2492-shared-phase/LAW.md). Replace the nominated block by all four rails and use a simultaneous phase law.

## PL2499A · CONDITIONAL · Boundary of the claim
Take four copies of SP2492 at Q=d=2 with the common twirl, independent jitter magnitudes ≤1/4, any fixed continuous phase vector and uniform pre-interaction survival η∈[0,1]. Each string x controls a bath unitary via the pattern of marked C occupations **only**, including any prescription for multiple marks. The bath starts independently and is discarded. Thus damping is a positive Gram matrix G with diagonal one, identical rows for identical patterns. No assumptions on its dimension. Compare PM2497A's arbitrary correlated phases per entire string, one setting-independent law at this fixed source and coupling. This is broader than independent orbital noise. Allow joint quantum access to all output signals and identical independent bypass samples. Exclude interventions, varying the input ensemble or access to the bath.

## PL2499B · PROVED · Sector decomposition and exact matches
Use the rail labels of BG2493B. Full B_i,C_i form a pair, vacuum and A form another, other partial strings are singletons. Fix the rail labels and total number. Write m for B-type slots, n for vacuum/A slots, h for full C count and j for A count. Then h+2j is fixed. On each B-type slot only the C choice triggers a mark. Singleton marks are fixed. Distinct bath histories thus number at most the count of possible subsets of h slots across allowed h.

Any Gram matrix on at most three histories is a phase mixture. In a rank r≥2 Gram representation there is a nonzero Hermitian form H vanishing on all representing vectors by r²>3 real dimensions. It is indefinite since the vectors span. Move Id+tH to both positivity endpoints. The original matrix is a convex combination of two lower-rank correlation matrices. Induction ends at scalar phases. Duplicate histories use identical phases.

For m≤2 at most two subsets occur (fixed parity). For m=3 only n=1 with (h,j)=(0,1),(2,0) or (1,1),(3,0) needs approximation. For m=4 only h=1,2,3 need it. All other sectors match exactly. Draw phases independently across sectors to define one joint law. Cross-sector input entries vanish. No measuring or learning the sector is needed.

## PL2499C · PROVED · Uniform approximation on remaining sectors
Draw circular complex Gaussian coordinates with covariance G by applying a square root to independent standard complex normals. Use their unit phases. Pairwise correlation r of modulus x is mapped to its original direction times
    f(x)=Σ_{n≥0} a_n x^(2n+1),  a_0=π/4, a_{n+1}/a_n=(n+1/2)²/((n+1)(n+2)).
For verification rotate to real x<1. The joint density is exp(−(s²+t²−2xst cos θ)/(1−x²))/(π²(1−x²)) in complex coordinates with radii s,t and angle difference θ. Expand the cross exponential as the product of series in exp(±iθ); absolute integrability follows from the same Gaussian majorant with cos θ replaced by one. The first angular harmonic selects successive powers n,n+1. Integrating each radial power via the substitution s²/(1−x²) and similarly for t gives
    (1−x²) Σ Γ(n+3/2)² x^(2n+1)/(n!(n+1)!).
Subtract consecutive coefficients to get the recurrence. At x=1 the phases agree by coupling the second normal as x times the first plus √(1−x²) times an independent normal. Dominated convergence and positive coefficients give Σa_n=1. Hence f(x)≤x. The [rational control](checks/control.py) bounds x−f(x)<109/1000=:ε on 2000 closed intervals by using the upper endpoint for x and the first ten positive terms at the lower endpoint, with π/4>0.785 (also follows from arctan(1/2)+arctan(1/3) using six alternating terms each). This constructs the null for all histories, including complex phases.

## PL2499D · PROVED · Weighted perturbation
Write D for the common diagonal, Δ for the signal density difference, and z_max=1/16. In approximate sectors both states dominate λD with λ=.74. Indeed after diagonal normalization each exchange of two B-type slots contributes at most z_max, four changed slots at most z_max², and two plus one A change at most z_max/4. The vacuum probability is at least 1/6, so normalization of the vacuum/A coherence does not increase the jitter bound. In four slots the maximum absolute off-diagonal row sum is 4/16+1/256. In three plus A it is at most 2/16+3/64. Apply the quadratic form bound 2|uv|≤|u|²+|v|². Ignore zero-weight strings and exact sectors in the cost.

Set b=η²/3, c=η⁴/3, a=η⁴/6, o=(1+3(1−η)^4+2(1−η)^2)/6, the probabilities of full B, full C (summed over species), A, vacuum. Then
    Σ_xy 2|Δ_xy|²/(D_x+D_y) ≤ ε² z_max² V,
    V=12cb(b+c)² + 6c²b²/256
      +24(cb²a+c²bo) + (12/16)(cb²a+c²bo+b³a+c³o).
Indeed each normalized difference is bounded by ε times the corresponding coherence bound. Use 2D_x D_y/(D_x+D_y)≤(D_x+D_y)/2, counting both directions. Four B slots have h(4−h) single exchanges per row and one double at h=2. Three B slots have four choices of A slot, three middle subsets for each of h=1,2 with two exchanges each. The cross links are three edges per allowed sector from the extreme subset to the middle three, with squared extra factor 1/16. Summing species choices gives the displayed probabilities. The control bounds V<.908 using upper endpoints for a,b,c and lower survival for o. This includes lower sectors and erasures.

## PL2499E · PROVED · Collective readout
Along the linear density path ρ(t) between the two outputs solve (ρL+Lρ)/2=Δ on supported approximate sectors, taking zero on exact sectors. The squared speed tr ρ L² is bounded by ε² z_max² V/λ by D: the symmetrized multiplication map dominates λ times that of D in Hilbert-Schmidt form, so the inverse quadratic form is bounded by the reciprocal comparison (complete the square). Lift to matrices W with W(0)=√ρ(0) and W'=LW/2. The linear equation for WW* gives ρ by uniqueness. Thus unit-vector purifications have squared derivative norm at most ε² z_max² V/(4λ)=u. Their real overlap is at least 1−u/2 by integrating speed and squaring chord length.

For N copies the overlap modulus is at least (1−u/2)^N. Any measurement variation distance is at most √(1−(1−u/2)^(2N)): diagonalize the difference of the two rank-one projectors on their span, whose eigenvalues are opposite with this absolute value or smaller, and allow any effect on the purification. Adding identical calibration systems leaves the bound unchanged.

## PL2499F · NO-GO · All sectors at the shot budget
At N=100000 the control gives Nu<1.424 and (1−u/2)^(2N)>.23. Thus variation is less than .88. For any test the two error probabilities sum to more than .12 for the constructed neighbour. In particular both cannot be ≤.05. The conclusion is uniform in survival, phases and allowed C-controlled bath histories for this source. This does not imply exact classicality, and does not constrain the coherent probe in PM2497. A different source coherence, more rails or controls distinguishing A from vacuum change the argument. No general thermodynamic ceiling follows.

## PL2499G · NUMERICAL · Certificates
[Checks](checks/control.py) use rational interval enclosures including the final overlap bound. No hardware data or independent novelty audit.
