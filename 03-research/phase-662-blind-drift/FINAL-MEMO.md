# CLOSED · Randomized standards under predictable drift

## Record check

[661-1](../phase-661-reversal-clock/FINAL-MEMO.md) reopens because its pooled standard cannot track separate time-varying gains. [Search limits](bibliography/README.md). The projected recursion and constants were selected during analysis. [Arithmetic](checks/drift.py), [receipt](experiments/drift.txt).

## BDR1 · PROVED · A uniform tracking-free risk bound

Keep only the RCL1 signed product S in {−1,+1}, setting and sample label. Let x be the fifteen Pauli coordinates of a fixed fresh four-rail density. Each block t visits each coordinate i once. Conditional on the past before each sample assignment, allow any gain G in the interval from g=.20 to .25, including dependence on earlier outcomes in this block. Require the same conditional gain for either assignment. A private coin selects live with probability p or a fresh matched +1 eigenstandard otherwise. The respective sign means are G x_i and G. RCL1 supplies this model for drifting controls within RCL2 bounds with fresh private conjugations and no source leakage. Gain commitment concerns the response law for both pulse signs before assignment. The actual sign is still drawn after the first read.

Hold the current physical estimate z fixed throughout the block, starting at zero. Form

    H_i = S/p on live,   H_i = −z_i S/(1−p) on standard.

Set z next to the Euclidean projection of z+H/(gt) onto the physical Pauli body. This compact convex set is the linear image of density matrices. Projection cannot increase distance to x by the projection variational inequality. Conditional mean of H_i is G(x_i−z_i), and its second moment is 1/p+z_i²/(1−p). By purity the sum of z_i² is at most three. Thus for expected squared coordinate error E_t after t blocks, expanding the square and conditioning coordinate by coordinate yields

    E_t ≤ (1−2/t) E_{t−1} + B/t²,    B=(15/p+3/(1−p))/g².

At t=1 drop the negative term. For t≥2 induction gives E_t≤B/t since (t−2)/(t(t−1))+1/t²≤1/t. Hilbert–Schmidt squared error is E_t/4 by Pauli orthogonality. No common time average or independent memory is needed. The bound is minimized at p=√15/(√15+√3) by differentiation. At p=2/3 and 833 blocks the risk is at most 225/952 with 12495 total trials including random standards. RCL3 time stays below 100000 units if the source switch, standard preparation and computation fit the handling budget. Otherwise only the shot count follows. This bound need not improve on ignoring calibration at small budgets.

## BDR2 · PROVED · Matching order for the compressed experiment

Allow adaptive choice of Pauli coordinate and standards in N trials. Restrict to constant gain g and states (I±δC)/4 for one Pauli C with δ=1/(4g√N)≤1. Only live C observations differ. For u=gδ their one-step relative entropy is u log((1+u)/(1−u))≤4u² by integrating the derivative of the log ratio for u≤1/4. Factoring transcript probabilities and averaging the sum of conditional log ratios gives total divergence ≤1/4. Thus total variation is below 1/2 by Pinsker (coarse grain on the likelihood comparison event by log-sum, then binary divergence has second derivative ≥4 in its first argument and zero minimum at equality). Equal-prior testing error exceeds 1/4. Wrong nearest-state decoding requires squared loss at least δ²/4 by the triangle inequality. Hence worst risk ≥1/(256g²N). This is an order bound for the abstract sign model, without a claim that g is attained by the specific .769 pulse. Any fixed allowed gain can replace g in the lower bound. Full pointer transcripts may contain more information.

## BDR3 · NO-GO · Source-aware gain

Take states (I+xC)/4 with x=.8 and .7 respectively. Allow live gains .21 and .24 respectively and equal standard gains. All conditional record laws coincide since both products are .168 and other live coordinates vanish. Attempting to fit these gains to RCL2 at nominal exchange and .769 pointers would require equal port slopes 2√G divided by sin(1.538), exceeding .96 for .24. 

The example above therefore applies directly only to the abstract interval. For an implementation inside RCL2 instead use .21 and .224 with x=.8 and .75. Products still coincide. Both slopes lie between .912 and .96 since sin(1.538)>.999 by the cosine quadratic bound. Set false reports to zero and click efficiencies to slope divided by .96. Standard efficiencies may coincide across worlds. The parallelogram identity bounds maximal risk below by one quarter of squared state separation, giving 1/1600 for the abstract pair and 1/6400 for the implemented pair at any sample size.

## OPEN

Bound partial label leakage and price a physical blind source selector. This result concerns repeated preparations with active standards. It leaves passive continuum identifiability, full-record optimality and independent novelty review open.
