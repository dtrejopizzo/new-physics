# How much memory survives a hidden swap?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fresh swap obstruction](../phase-2936-online-routing/LAW.md), [physical comparison](../phase-2927-charge-loader/LAW.md), [partition contrasts](../phase-2935-visible-response/LAW.md). Reopen 2936-7 with an interpolating transition kernel. Numerical checkpoints chosen after analysis.

## MR2937A · CONDITIONAL · Experiment
Use the two-arm disk and randomized common sign of VR2935A. Assume fixed nuisance parameters. Retain the partition key, discard the local common sign coin, and use only enabled-source references or targets (with the same independent random loading and physical loss as before). The detector perfectly reports the four occupations after one of three hidden wire transpositions inducing distinct reflections of the three complementary pair partitions. No other detector error or side information. Label partitions modulo three. Each reflection acts as i ↦ g−i. Start g uniformly, independently of source and keys. Add fresh independent increments e with law

    Pr(e=j)=(1−r)/3+r·1{j=0},     −1/2 ≤ r ≤ 1.

The probability of repeating is (1+2r)/3. The real nonconstant eigenvalue of this transition matrix is r. This model includes anticorrelation. All exact rate statements concern the ideal inventory and vacuum comparison. The finite transfer below charges the actual supply and thermal field.

## MR2937B · PROVED · Removing the hidden state
Group successive attempts into disjoint reference-target pairs. Accept if both have two reported particles. The accepted count K is binomial with m pairs and success s², s=pη²≥.225. Given a two-particle shot its true product sign S=±1 has mean the chosen projection of u or uz, u=M exp(iφ), by CL2927C and VR2935B after conditioning on transmission. The randomized key assigns the sign to a physical partition a+bS modulo three with b an independent fair sign and a uniform. These are the six possible bijections. From the reported partition Y form J=Y+a=g−bS.

Let D be the representative in {−1,0,1} of J₂−J₁. Conditional on the signs, average over b and the within-pair increment. Then

    E[−2 b₁ D]=r S₁,    E[2 b₂ D]=r S₂,    E[D²]=2/3−r/6.

For uniform increment D is uniform. For zero increment the two masked signs agree half the time, giving zero, otherwise D=−b₁S₁=b₂S₂. Affinity extends the calculation to negative r. Disjoint differences use independent increments even though the absolute faults are correlated. No path estimate is required.

## MR2937C · PROVED · Calibrated upper bound
Choose each axis independently X or Y equiprobably. Multiply each signed mark in B by 2 on X or 2i on Y. Conditional on K>0 their sample means U,B have means ru, ruz and each centered second moment at most 16(2/3−r/6)/K. The two estimates need not be independent. Project B/U to the disk of radius R=.12, returning zero at zero denominator or no acceptances. The ratio inequality of JW2926C follows directly from |U| times estimation error ≤ |B−Uz| and disk diameter 2R. Thus conditional root risk is bounded by (1+3R) times the common root variance bound divided by |ru|. Neither phase, r, sign of r, efficiency nor loading probability is supplied to the estimator.

For x=(m+1)s², E[1/K on K>0]≤1/x+3/x². Indeed 1/k≤1/(k+1)+3/[(k+1)(k+2)] for k≥1. Integrate the binomial generating polynomial over [0,1] with weights 1 and 1−t respectively, bounding the second integral by 1/[(m+1)(m+2)s⁴] by substitution. Add R² exp(−ms²) for K=0. Together with the diameter bound this is O(min(R²,1/(m r²))) uniformly for nonzero r with the stated fixed floors.

## MR2937D · PROVED · Full transcript obstruction
For the lower bound take the perfect angle submodel M=1. Give the estimator the nuisances. Permit any adaptive allocation of the same references and targets and local equatorial axes, based on the full retained past. At a common history and key the conditional likelihood of a middle-layer partition given g is one of 0,(1+w)/2,(1−w)/2, where w is the current projection. As g runs through the three values these numbers occur once each. Within a partition the two words are equiprobable. Smaller charge records carry no information on g or z by uniform independent surviving signs in this submodel. Thus conditioning on charge and discarding the within-partition bit costs nothing here.

Compare two disk points at distance Δ. For |r|≤1/32 the predictive state π is uniform plus r times the previous posterior deviation from uniform. Each coordinate is at least (1−2|r|)/3, including the negative case. If the previous posterior L¹ discrepancy is ≤8Δ then the next prior discrepancy is ≤8|r|Δ. For a common output the likelihood vectors differ by at most Δ in L¹ and have unit sum. Normalizing their entrywise products with the priors costs at most twice the unnormalized L¹ difference divided by the smaller mass. Using the sharper bound max π_i≤(1+2|r|)/3 gives posterior discrepancy at most

    6[8|r|+(1+2|r|)/3] Δ /(1−2|r|) ≤ 8Δ.

Starting at zero proves the induction, including uninformative steps. For each output probability, cancellation of the sum of likelihood differences against the uniform prior now bounds the change by 9|r|Δ. Each denominator is ≥(1−2|r|)/3. Using log t≤t−1 bounds the one-step relative entropy by 800 r²Δ². For larger |r| reveal the hidden trajectory. Bernoulli target divergence is at most Δ²/(1−R²) by the same inequality, references contribute zero and the trajectory law is common. The chain rule and data processing therefore bound full divergence by 2048 N r²Δ² for N trials in both regimes.

## MR2937E · PROVED · Threshold
Take antipodes of radius d=min(R,1/(128√N |r|)). The divergence is at most 1/2, so TV≤1/2 by Pinsker. Nearest-point testing implies maximum squared risk ≥d²/4. At zero r the exact minimax risk is R² by independence and the zero rule. Hence in the comparison the minimax rate is Θ(min(R²,1/(N r²))) with fixed resource floors. Consistency along varying r requires and suffices that N r² diverge. Sufficiency means the explicit pair estimator succeeds without knowing the sequence. This does not extend fixed thermal error bounds to arbitrarily long runs. If the keys are erased, every fixed reflection kills the signal separately in the hard submodel, so even correlated paths give the same blind transcript.

## MR2937F · NUMERICAL · Finite experiment
[Exact check](checks/control.py) and [output](experiments/control.txt) enumerate the sign identities at three transition parameters, check filter constants and evaluate C with |M|≥1−.15²/8, m=36250 and the CL2927F correction 4R²ε. At r=.8,.85,1 the upper risks are respectively .013605, .011872 and .008191. Thus r≥.8 suffices for separation from the erased lower bound .014331 at 72500 attempts, including equal numbers of references and targets, without an oracle. This is not a sharp finite cutoff. Costs are 290000 physical readings plus three key bits per trial.

## MR2937G · NO-GO · Cancellation boundary
At r=0, perfect single-step visibility of each individual permutation does not yield even one identifiable disk direction after marginalizing the hidden state. Conversely the rate law relies on a specified correlated fault mechanism. A detector returning independent uniform words for every g stays blind at r=1. Next test whether nonsymmetric hidden transitions can be learned with paid references, including transitions with complex eigenvalues and zero scalar persistence.
