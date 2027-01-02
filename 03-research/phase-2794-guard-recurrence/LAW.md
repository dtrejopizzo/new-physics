# Robust cost of a nearly silent guard
## Record check
[Screen](bibliography/), [static obstruction](../phase-2793-static-port/LAW.md), [clamped design](../phase-2792-clamped-plane/LAW.md). Reopen 2793-7. Guard, terminal interval and numerical witnesses chosen during analysis. The first recurrence uses dimension, the second uses generator width. Neither infers stability from exact analytic continuation.

## GR2794A · CONDITIONAL · Access
Take SP2793A allowing arbitrary static mixing. Keep b=3.5, B=b e constant through the window and post-guard of length G=32 in T units. During the guard only H₀ acts, with no intermediate readout. Let V(s) propagate bank slots to the two retained outputs, allowing passive processing afterwards. Charge the WT2787 combined exterior Hilbert–Schmidt allowance l=.0000065, hence also this guard. Require the actual interior kernel to differ from CL2792's z in L² norm by at most ε=.0007, in a common output basis. The output basis can be optimized once. This is a response tolerance, not a new error guarantee for the estimator. G corresponds to 64 ps at T=2 ps. Charge h=sup ||L|| on the window. No limit on static drift unless indicated.

## GR2794B · PROVED · Continuation target
Write M=BB*/2+iH₀ and f(s)=V(1)exp(sM)B. On [0,G] this is the observed exterior kernel, so its squared norm integrates to at most l². For 0≤r≤R≤1 the actual response at 1−r differs from f(−r) by at most bhr, by Duhamel with the true contractive row and the contractive exp(−tM) for t≥0. Thus if ||f(−r)||≤E throughout, and Z is the L² norm of the desired rows on the last R,

    Z ≤ ε + √R E + b h √(R³/3).

This step uses a norm on an interval. A narrow spike at an individual witness point cannot invalidate it.

## GR2794C · PROVED · Unknown spectrum
Suppose the bank has at most n slots. For any step t in [R,R+a] with n(R+a)≤G, apply Cayley–Hamilton to exp(−tM), padding with zeros to dimension n if necessary. This contraction has all eigenvalues in the unit disk, so the coefficient at degree n−k is bounded by binomial(n,k) by elementary symmetric expansion, even for Jordan blocks. Multiplying the matrix identity by the exterior row and the vector exp((nt−r)M)B (with zero padding) expresses f(−r) as a combination of f(kt−r) for k=1,...,n. No inversion of a small eigenvalue is needed.

Average the norm inequality in t. Each shifted sample averages to at most l/√(ka) by change of variables and Cauchy–Schwarz. Therefore E=(2ⁿ−1)l/√a suffices. This is independent of every detuning and degeneracy. A known smaller degree annihilator with roots in the unit disk gives the corresponding improvement.

## GR2794D · PROVED · Unknown dimension
Instead assume ||M−iωI||≤Ω for some real carrier ω. For instance static spectral half-width W suffices with Ω=W+b²/2 by centering the spectrum. Demodulate f(s) by exp(−iωs), preserving norms. On [−R,G] its derivative of order n has norm ≤bΩⁿ: the left factor V(1)exp(sM) contracts by passivity on the positive side and by the static semigroup on the negative side. The nth forward difference from −r with step t is the integral of that derivative on the n-fold cube of side t evaluated at −r plus the sum of coordinates (iterate the fundamental theorem of calculus). Consequently the same binomial combination now has residual at most b((R+a)Ω)ⁿ. Adding it to C's E works for any positive integer n regardless of bank size. No scalar carrier is counted as spectral spread.

## GR2794E · NUMERICAL · Integrated witness
The [replay](checks/control.py) takes R=1/64 and splits the last interval into sixteen cells of length 1/1024. For degree m=33, Bernstein products at indices i,j integrate on the unit cell to binomial(m,i)binomial(m,j)/[(2m+1)binomial(2m,i+j)] by the beta integral. Integrate all four real coordinates and multiply by cell length and .8/1.001 using SP2793C's upper raw Gram eigenvalue. This yields Z>.065778. Integer square roots round lower witnesses down, denominator and error factors up. The stability estimate uses B–D independently of exact silence.

## GR2794F · NO-GO · Exclusions
[Exact output](experiments/control.txt) gives h>16.48 for three slots, >16.46 for eight and >6.91 even for sixteen at unrestricted static energy. Independently h>10.85 for Ω≤40 for every finite bank. For C use a=G/n−R. For D maximize certified lower bounds over orders 2 through 11 and a from .0001 to .0149 in .0001 increments; at 40 the witness is order 8, a=.0006. The grid is used only to select valid inequalities. In particular a static-only bypass under both errors would need at least seventeen slots and centered generator norm above 40. These conditions are not sufficient. No such conclusion is claimed for a short guard or if the detector is detached before its end.

## GR2794G · OPEN · Missing uniformity
The dimension bound deteriorates exponentially, and the frequency estimate loses force for large spread. Test whether a passive delay line with many resolved frequencies can approximate the clamped response at zero dynamic cost under the same total exterior allowance, including prehistory. A finite bank construction must charge all storage and drift resources. The broader statistical problem remains open.
