# CLOSED · Pooling mode capacity using existing flags
## Record check
[Coverage](bibliography/). DERIVED. Reopen [ED1415](../phase-1415-extensive-deficit/FINAL-MEMO.md) with unchanged [source](../phase-1401-retained-spectator/FINAL-MEMO.md) and [channel](../phase-1413-common-attenuation/FINAL-MEMO.md). The budget is now at most 2n output modes for n attempted slots plus the original classical success word. Each successful triple is available transiently. The encoder learns that slot's flag before routing, and may spend three modes on one success and none on a failure. No measurement of an orbital or access to hidden occupations is allowed. This is a flag-controlled choice of passive permutations, not one fixed one-body unitary.

## FR1416A · PROVED · Count bound on the interacting train
Use spins +1 for empty. Given three successive spins u,v,w, the success probability is

    p=1/2+(4u+3v+w)/16.

Indeed the two injection rails have equal input populations and no mutual background coherence conditional on the string. The b vacancy after the rotation averages the original b,c vacancies with weights 3/4,1/4. Pauli blocking therefore averages the a and rotated b vacancies. Conditional successes factor, and the entire word is independent of the signal parameters, not necessarily of r. Attenuation occurs after the flag.

Let S count successes in m consecutive trials, t=−r in [0.89,0.91]. Start the stationary spin chain one site before the block. In the constant and spin basis the kernel from this previous spin to the last spin of a triple, weighted by 1+(z−1)p, is

    [ a       (z−1)b ]
    [ (z−1)c  −a t³  ],
    a=(1+z)/2, b=(t²−3t/4+1/4)/4, c=−t(1−3t/4+t²/4)/4.

This follows by taking the four endpoint moments, using spin inversion and the two-point powers. The upper left entry of its m-th power is E z^S. For z>0 this is at most a^m. To see it, normalize by a, conjugate by a sign to make the top right B=|z−1|b/a nonnegative, and write the lower left as −C. Here b>0, c<0 and BC≤4b|c|<t³(1−t³) by the [interval check](checks/local.py). Starting at row (1,0), the updates are x'=x−Cy, y'=Bx−t³y. If 0≤y/x≤B/t³ then x'≥t³x>0, x'≤x and 0≤y'≤Bx≤Bx'/t³. This proves the bound including negative tilts z<1. The count is not binomial: the two-slot generating function has correction (z−1)²bc<0 for z≠1.

## FR1416B · PROVED · Passive routing and recovery
Reserve 2m modes per block initially empty. At each success route the entire ordered triple into the next unused triple of bins by mode swaps while space remains. Otherwise mark overflow (computable from the word). Failure already supplies only a classical symbol. Memory addressing uses a saturated count up to floor(2m/3) plus overflow. On successful packing the decoder can undo the permutation using the word, with vacuum padding and failure symbols. Fermionic swaps are the exterior lifts of one-body permutations, and their inverses cancel all ordering signs. No independent-state assumption is needed for preservation of the stored conditional state.

The probability of any overflow for n divisible by m is bounded by

    ε=(n/m)(3/2)^m 2^(−floor(2m/3)−1)

by z=2 and a union bound, without independence across blocks. For a short remainder one may pool it with the final full block, using its actual length in the count bound. The exponential base (3/2)2^(−2/3)<1 since 27/8<4. A single block gives exponential accuracy. A maximum block length O(log n) suffices for vanishing total error by taking m≥3 log n / log(2^(2/3)/(3/2)). This bounds time to release each packed block, not memory needed for a later collective decoder. The encoder needs a transient three-mode input, addressed writes and storage through release. No physical switching speed, fanout, temperature or storage noise certificate follows.

More generally the threshold for this intact-triple packing rule is 3/2 modes per attempted slot. For rate R>3/2 the generating bound gives exponential decay by choosing z>1 close to one since the log bound per slot has derivative 1/2−R/3 at one. For R<3/2 take z<1 to bound the probability of fitting all triples exponentially, with rounding changing only a constant factor. This converse is only for literal packing. The equality case and general quantum compression threshold are open.

## FR1416C · PROVED · No universal extensive loss for flag-dependent pooling
On overflow replace the whole record by a fixed state with its original flags. The recovered experiment has trace distance at most ε from the full experiment uniformly over the signal disk and the correlation interval by conditioning on the common word. Thus any single joint POVM is simulated within ε in total variation and any loss in [0,L] costs at most Lε. For squared vector error on radius 0.10 one can project estimates onto the disk, giving L=0.04.

Trace distance alone would not control Fisher information. Instead keep the word as an orthogonal label. Its probabilities have zero signal derivative. For either coordinate at the null each word's subnormalized derivative lies between ±n times its own state: expand the derivative of the input product, bound each differentiated factor by its null state and apply the same positive instrument branch. Hence the conditional symmetric score norm is ≤n by the integral argument in ED1415B. This gives trace loss at most 2n²ε. In fact in this model the sharper 2nε holds. Given a hidden string and word, each normalized success factor has a parameter-independent denominator and derivative dominated by its own state, so each directional information is ≤1. Conditional products add, and mixing over strings with signal-independent posterior cannot increase this oracle bound. Thus every word has full trace ≤2n. Good words retain it exactly. Data processing bounds the loss before recovery by the same amount.

For n=100000 and m=1000 the [exact output](experiments/local.txt) gives ε≤2.02·10^(-23) and trace loss ≤4.0297857·10^(-18), versus the predetermined local lower bound 0.2747 at the same n. These are ideal model bounds. In particular the loss per slot can vanish, falsifying an extension of ED1415 to this resource class. A pooled output count and a per-arrival rank constraint are operationally distinct. Next isolate a fixed nonlocal passive subspace independent of the success word, embedding failures as vacuum with their classical labels. All gates OPEN.
