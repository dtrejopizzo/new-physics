# CLOSED · Selective loss without uniform survivor sampling
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1493-4 with an instrument on the logical input instead of a common thinning factor. The population identification contrast and integrated-hazard specialization are post-design. Keep [1493](../phase-1493-passive-pilots/FINAL-MEMO.md) notation, input collection, private controls, passive pilot disposal, independence conditional on a fixed exogenous schedule, and N=100000, m=9000, n=N−m. Loss acts after private preparation. It may occur during the interacting pulse. The comparator remains the single-copy adaptive passive class of 1478 B.

## DS1494A · PROVED · The matching coefficient
Restrict each slot's common detector to the one-per-pair subspace. Its accepted effects for signs I,J sum to F_i≤identity. Let O_ik be their signed sums, zero for rejection. Define

    a_i=tr(F_i)/4,   t_i=Σ_{k=1,2} tr(O_ik A_k)/8,
    A₁=XX, A₂=−YY,    a=mean a_i,   t=mean t_i,   r=t/a.

Here |t_i|≤a_i by positivity. Require a≥e=.992 and r≥L=.90. Allow no filling of empty pairs. For signal sectors with a double pair assume the probability of false approval is bounded by f_i with mean ≤.008. A shared instrument acts on all privately rotated inputs, with no access to the key or discarded modes.

On a signal use the masked, polarity-corrected vector of 1492 B, with zeros on rejection. The Pauli character identity applies to O_ik by linearity, giving mean t_i θ. Its second moment is ≤1250 P+625 f_i. Indeed the accepted equal-corrected-sign effect has key-averaged trace tr(F_i)/2≤2 since the sign product is a nontrivial character. Polarity removes coherence in the second moment, leaving logical density bounded by P. All other inputs are polarity independent, so even accepted contamination contributes zero mean.

On a pilot the two retained orbitals are both occupied with probability b from 1493 A. Conditional on this latent event, let D denote acceptance and Y the signed calibration report (zero on rejection). Uniform product eigenwords have density identity/4 and signed density A_k/4. Thus

    E D=a_i,   E Y=t_i,   Y²=D.

Without a latent pair both are zero. No calibration transfer between different conditional ensembles was assumed. The ratio of population means is r, generally different from the uniform average of t_i/a_i. For example equal groups with (a_i,t_i)=(1,1),(.984,0) give r=1/1.984 rather than .5. This example illustrates selection outside the high-response gate.

## DS1494B · PROVED · A random denominator under correlated drift
Let K be the unobserved number of loaded pilots. It is binomial(m,b), b≥.04. Given K=k>0 their indices are uniform without replacement, even though accepted indices need not be. Set Z=Y−rD. Population mean is zero and population second moment a(1−r²)≤.19. Conditional noise adds independently, while the finite population contribution from slot means is no larger than with replacement (factor (N−k)/(N−1)). Thus E[(Σ Z/k)² | k]≤.19/k.

Let B be the bad event K=0 or Σ D<.95 K. Conditional on k, the moment of 5 raised to the number of rejected loaded pilots is at most (1+4(1−a))^k by averaging the products of k distinct factors 1+4(1−a_i). Pairwise averaging increases the elementary symmetric sum at fixed sum, as in 1491 D. Since 1.08^20<5, Markov and binomial averaging give

    Pr(B) ≤ [1−.04(1−1.032/1.08)]^9000 < 10^−6.

Use g=clip(Σ Y/Σ D,L,1), with g=L at zero denominator. No observation of K is required. On the good event the RMS error of g about r, using unnormalized restricted expectation, is at most

    (20/19) √V,   V=.19(1/u+3/u²),   u=mb,

by the Z bound and the binomial inverse-moment argument of 1493 C. In particular this is not a variance calculation conditional on a representative survivor sample.

## DS1494C · PROVED · Worst disk risk
Let h=(1+e)/2 and d be the mean of t_i over signal slots. Divide their vector average by hg and project to the disk. The uniform signal subset has RMS deviation of d from t at most

    √[(1−(eL)²)m/(n(N−1))] < .00046

by the inclusion probabilities and |t_i|≤1. The good-event RMS of d−hg is at most .00046+1−h+(20/19)√V by t=ar. On B use |d−hg|≤2 instead. Conditional signal noise is centered given the allocation and all pilot variables. Average its variance over the allocation before applying the constant denominator floor hL. Consequently the unconditional squared risk is bounded by

    [(1250 P+625·.008)/n + (.00046+1−h+(20/19)√V)² + 4·10^−6]/(hL)².

The [rational check](checks/) uses the same five bath vertices as 1493 C, valid because the norm of (u^(−1/2),√3/u) is convex and P,b depend affinely on the same bath. The upper bound is below .00194. This remains a comparison under sufficient premises, not a determination of the optimal loss tolerance.

## DS1494D · CONDITIONAL · Unequal rates without commuting controls
For each slot assume integrable vacuum loss rates γ_j(s) on the four rails with jumps √γ_j c_j, coherent Hamiltonian preserving both pair totals and no injection. Include independent terminal miss probabilities by adding a final no-control interval with integrated rates minus log efficiencies. Let B_i be the larger of the two pair sums of integrated rates. Require mean B_i≤.008, with no pointwise slot bound. A double pair remains full until its first loss with hazard the sum of its two rates. False approval thus has probability ≤1−exp(−B_i)≤B_i.

On the logical sector only no-jump histories survive. The propagator K starts at identity and solves K'=(-iH−D/2)K in angular units with D=Σ γ_j n_j. It is contractive by differentiating K* K. The accepted effect is K* K. The trace of D is twice the sum of rates. Thus

    1−a_i=∫tr(D K K*)/4 ≤ ∫tr(D)/4 ≤ B_i.

For the lossless propagator U, variation of constants gives ||K−U||≤∫||D||/2≤B_i. Every terminal signed observable of norm ≤1 therefore changes on pullback by at most 2B_i. Trace pairing gives the same change bound on t_i. A lossless mean response ≥.916 suffices for t≥.90 and hence r≥.90. These arguments also average over independent exogenous random Hamiltonians. Neither proportional attenuation nor commutation with the gate is needed. One rail alone can bear the whole pair budget. This sufficient budget concerns post-preparation loss, not the earlier .8 collection factor.

## DS1494E · PROVED · Which part is unidentifiable and how to recover it
A single pilot type yields mean acceptance ba and signed mean bt. These two moments alone cannot separate b and response scale. For instance take b=.08 or .0804 (both available by bath mixtures) and ideal signs with independent logical rejection chosen so ba=bt=.08. Both respect a≥.992. This is not a collision of all signal records. A second disposal pattern retaining a cross word has latent probability b' exactly b−.02: in 1493 A the source joint occupation changes from 1/4 to 1/8 while all one-body terms stay fixed. Rotate the retained pair into the same uniform eigenword ensemble. Under private random assignment the difference of signed population means is .02t, and the acceptance difference is .02a. Thus both are identifiable without a survival floor at population level. The division by .02 can be statistically expensive. This alternative was not used in the finite certificate. Next seek a stable scale estimate from the full charge record without that small subtraction. Hardware validation and all global gates remain open.
