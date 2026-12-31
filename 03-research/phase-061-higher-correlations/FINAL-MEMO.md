# CLOSED · Same modular flow, different binary information

## Record check

[Design](DESIGN.md), [search](bibliography/), [M2](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [MDA2](../phase-052-modular-access/FINAL-MEMO.md), [RPC1](../phase-060-robust-planes/FINAL-MEMO.md). Reopen 060-1 by relaxing Wick factorization. The exact threshold in the three-mode family and converse with a nontracial midpoint were obtained after the design.

## HCR1 — PROVED · What two counters require

Use gauge-invariant states with one-body contrast d times the difference of the e and v projectors as in RPC1, equal priors and common independent vacuum transmission η in (0,1]. On a chosen plane diagonalize the compressed contrast, with eigenvalues dt and −du for nonnegative t,u. Let b be the pre-loss difference of double-occupation probabilities. Double occupation is the projection onto the unique two-particle sector, independent of the orthonormal basis on that plane. After loss its contrast is η²b because both particles must survive. Single means scale by η. Thus the signed word differences in order 11,10,01,00 are
$$
 (j,\eta dt-j,-\eta du-j,j-\eta d(t-u)),\qquad j=\eta^2 b.
$$
Half their absolute sum is the optimal TV on the plane. Indeed gauge invariance separates the number sectors, and the one-particle block difference is the compressed attenuated contrast minus j times identity, hence diagonal. Every binary effect contracts the resulting classical distance. Grouping nonnegative against negative entries attains it. The signs of the middle entries are no longer guaranteed.

The additional datum is b, or equivalently the difference of the two defects obtained by subtracting the determinant of the corresponding one-body compression from double occupation. For a fixed plane the error in the Wick-predicted TV is at most twice η² times the absolute defect difference by the triangle inequality. The same estimate with a supremum controls optimized TV. A common defect cancels exactly. Across planes one needs the function of the plane, not one universal scalar.

## HCR2 — PROVED · Exact matched counterexample

In three modes e,v,w let n denote number projections, Z=I−2n_w and
$$
 \rho_\pm=I/8\ \pm\ (n_e-n_v)(dI+cZ)/4 ,
 \qquad d>0,\quad c\ge0,\quad d+c<1/2 .
$$
The displayed diagonal entries are strictly positive, the perturbation is traceless by exchange of e,v, and the states conserve number. Their common midpoint is tracial with identity modular action. Summing over w cancels c, and summing over e,v kills the spectator contrast. Thus the one-body matrices are I/2 plus or minus d times the e,v projector difference divided by two for every c. The entire signal-plane density pair is independent of c. The midpoint and the one-body data remain identical across c after the same loss.

The input density difference has nonzero entries only for exactly one occupied signal mode. At e occupied and v empty they are (d+c)/2 for w empty and (d−c)/2 for w occupied. The opposite signal has negatives. Loss of the signal cancels these opposing entries. The surviving positive-orientation entries for w empty and occupied respectively are
$$
 a=\eta[d-\eta(d-c)/2],\qquad b'=\eta^2(d-c)/2.
$$
The other orientation has their negatives. The full output is diagonal, so the full TV is a+|b'|. Counting e and w retains it because in the signed difference e empty picks up only the opposite orientation. Counting e and v instead gives |a+b'|. Hence
$$
 V_{\rm full}=V_2=\eta d+\eta^2(c-d)_+,\qquad V_S=\eta d .
$$
Equality with the signal score holds exactly for c≤d. For c>d guess plus when e is occupied and w empty or e empty and w occupied. This is a parity decision. The extra term is directly testable because the e,w double-count contrast is b'. In this family the excess TV equals twice its negative part. For c≤d guessing plus on e occupied suffices. No extra signal copies or active reference are used.

At d=1/10 and η=4/5 the optimal equal-prior successes for c=0 and c=1/5 are 54% and 57.2% respectively. These are predictions for constructed mixed states. A classical draw of occupation words realizes the model, so the contrast cannot by itself diagnose interactions or modified CAR. See [exact arithmetic check](checks/).

## HCR3 — PROVED · Noninvariance need not imply gain

Set c=0 and d=1/10 and replace I/8 in HCR2 by the faithful gauge-invariant quasifree density with covariance I/2 plus 1/10 times the sum of the e,w outer product and its adjoint. Covariance eigenvalues are 0.4,0.5,0.6. In its diagonal occupation basis every probability is at least 0.4 cubed by product factorization. The perturbation norm is 0.025, so both new inputs are positive. Their density difference is unchanged, hence so is its image under any common channel. There is no gain at any allowed η. Yet the midpoint one-body operator couples e and w, and by the spectral and CAR equivalence in MDA2 its modular group does not preserve the signal algebra. This uses only the midpoint flow statement from MDA2. The perturbed hypotheses need not be quasifree. The reverse implication fails too by HCR2 with c>d.

## Decision

061-1 and 061-2 exclude a universal criterion based on the midpoint flow and one-body data alone. This does not exclude relative modular information of the pair. Next determine which pair-dependent invariant characterizes exact binary retention and whether a two-counter test still detects every loss.
