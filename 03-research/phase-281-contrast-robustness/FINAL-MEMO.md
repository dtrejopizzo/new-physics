# CLOSED · Contrast paths without pilot estimates

## Record check

[280-1](../phase-280-exchange-risk/FINAL-MEMO.md) reopens by removing its narrow contrast prior. Use [UEX1–2](../phase-279-exchange-metric/FINAL-MEMO.md), [CTL2](../phase-273-control-envelope/FINAL-MEMO.md) and [PIF3](../phase-274-packet-interface/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## Experiment

Keep the EBR1 prior, risk, independence, 100000 attempts, unknown stationary herald rate and common drift. Keep exactly the EBR2 estimator. Allow any predetermined sequence of physical symmetric contrast triples in

    [.793,1] × [.727,1] × [.935,1]

in UEX2 order. These are assumed lower guarantees. No contrast pilots or estimates enter the estimator. The class includes the UPR2 box. A second version allows common post-plate errors: at each launch and fixed probe setting (including conjugation) the actual and nominal label measurements differ in total variation by at most τ=.00033 on every input state including the retained reference. These are linear measurement maps independent of the switch and unknown phase, after conditioning on an independent herald. The sequence is fixed before the experiment. A promise only on the two realized states does not suffice.

## CRP1 · PROVED · Uniform integrated upper bound

Work before prior truncation as in EBR2. At each attempt freeze its contrasts. In that proof the matrix multiplying the arm difference, after linearizing in the two nominal phase vectors at the common offset o, is

    M = Σ U_i d_iᵀ cos(d_i·o).

The coefficient vectors U_i are linear in the corresponding contrasts. Hence the squared Frobenius distance of M to identity is convex in the triple. The second moment at zero is affine. For upper bounds it suffices to evaluate the eight vertices of the rectangular relaxation, even where the receiver at a vertex is unphysical. Only the algebraic formulas are evaluated there.

The [check](checks/robust.py) uses the EBR2 root brackets. Each U coordinate has rounding error below .000002 from its defining expression and each direction coordinate below .000001. Their nominal vector norms sum to less than 1.48 at every vertex. With |1−cos|≤.000025, each matrix entry error is below .00005. For the nominal absolute product sums for column one use (.49+.43)·.708+.56·1.415 and for column two (.49+.43)·1.225. The larger is below 1.45. The remaining product error is below .000011. Thus the linear RMS error is at most .005795 including drift. The EBR2 odd and even remainder adds at most 1.6·.000015. These RMS bounds average by the triangle inequality over any accepted indices. For the second moment EBR2's nominal expression is below 2.053 with rounded roots. Replacing coefficients by their Gaussian cosine averages changes each contrast by at most .000325. As in EBR2 the rounding and cosine correction together cost less than .002. Hence use 2.055.

**Common error cancellation.** At fixed probe and sign the score vector has diameter at most 3.2. On each density the error in its expectation has norm at most 3.2τ. By positive and negative decomposition, the linear error map on any Hermitian difference Δ has norm at most 3.2τ ||Δ||₁. Fair switching subtracts the two expectation errors. The input states differ in trace norm by at most √2 ||θ||: subtract the midrange from the diagonal phase difference generator and integrate the commutator, whose trace norm is bounded by its spectral range. This also holds with an arbitrary inert reference. Thus the additional RMS term is at most 3.2τ√(8v), while the second moment increases by at most 5.2τ by the score norm bound.

For pass count K≥49000 use 1/K≤(49001/49000)/(K+1). Integrating the binomial generating function on [0,1] gives E[1/(K+1)]≤1/51000. Applying EBR2's shortage and truncation bounds yields the [receipt](experiments/robust.txt): at zero extra variation risk ≤.000195041 rad², even below the original CAT2 separable floor. With common error it is ≤.000195781 rad².

## CRP2 · PROVED · Matching nuisance class

The lower corner is a physical channel since the three by three correlation matrix has positive leading minors and the controlled Pauli Choi reduction of ERP1 applies. Take this constant corner with zero drift, ideal measurements and m=.51 as a submodel. The fixed UEX2 CAT2 metric multiplied by 1.005 still satisfies UEX1: each scaled contrast lies below its original certified upper endpoint, so sorted projected squares only decrease. In EBR1's original metric the Fisher contribution is therefore at most 12750/1.005². The same prior calculation gives risk above .000196801 rad² for every separable strategy in the worst nuisance case. This separates the two integrated risks even with the extra error allowance. It does not compare pointwise risks at each contrast.

## Scope and next test

PIF3's .000091 packet variation holds uniformly on the code with reference, and CTL2's .00018 mixture variation holds for every signal input to the subsequent operation when the link is prepared independently. This leaves .000059 for further common measurement errors if combined relative to the ideal CAT2 point. The lower corner need not be available on a more restrictive hardware subclass. The result does not establish the lower guarantees from actual device data. Next price the entangled input preparation, including errors before the phase plate where the post-plate cancellation lemma needs modification.
