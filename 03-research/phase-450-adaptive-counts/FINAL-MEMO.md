# CLOSED · A posterior-uniform information price

## Record check

[449-1](../phase-449-schedule-information/FINAL-MEMO.md) reopens for feedback. [Search](bibliography/). Priority OPEN. The two-coordinate contraction and tilt constants were added after the likelihood expansion.

## AFC1 · PROVED · All Fourier orders contract

Use the independent whole-line continuum blocks of [SCI1](../phase-449-schedule-information/FINAL-MEMO.md). Each block is a fresh train of at least 555 pairs with stationary integer delays through 6d. Before each block allow arbitrary pure probe choices for each slot, block size and router based on all past counts and independent randomness. No feedback within a block. Record total counts only. Condition on the complete past and design. Write f for the mean of the slot overlaps f_j with the unknown pure signal. The conditional prior on the signal may be arbitrary.

For a fixed active set of size 2l, the SCI1 phase component is a multiple of the sum of the characters with exactly l positive and l negative frequencies. Pass only two active coordinates through the port kernel. The other coordinates keep their orthonormal Fourier characters. On one transformed coordinate the conditional characters become z and its conjugate, where z is the complex first harmonic conditional on the port. Put d₀=E|z|² and h=E z² under the null. Each original character contributes d₀² to the squared norm. A cross term is possible only for a swap of unlike signs on the two transformed coordinates, contributing |h|². There is at most one such partner per character. Thus the squared norm ratio is at most

    d₀²+|h|² = 2 tr(C²) ≤ c = g²+(1−g)²,     g=.854,

using SCI2. Passing all remaining coordinates through their channels contracts further. Distinct active sets stay orthogonal.

Since 0≤f_j≤1, the normalized elementary symmetric polynomial of any positive order is ≤f by bounding each product by its subset mean. Consequently the block chi-square divergence against the iid port null Q is at most f²(W+H), with

    W=E_Q R² ≤ a c,   a=.251,    H=c[a²/(1−a)+2^(−20)].

Here R is the first component at unit overlap and H sums the SCI2 combinatorial tail without assuming Haar moments. Blank vacuum ports of zero null mass can be removed.

## AFC2 · PROVED · Arbitrary posterior

By Jensen under the signal law the divergence to Q is at most log(1+f²(W+H)). Since W+H<1 this is convex in f on [0,1] by two derivatives, hence bounded by f log(1+W+H). Write m for posterior mean f. For the mixture, E R=mW. Completing the vector square as in SCI2 gives R≤2ag. Put t=.85. Then tmR≤3/8 and exp(x)≤1+x+kx² for x≤3/8 with k=1/[2(1−(3/8)/3)] by summing the positive Taylor tail, using the quadratic upper bound on the negative half-line. The normalized exponential tilt of Q by tmR therefore gives mixture divergence at least b m² W with b=t−kt².

Subtracting yields conditional information at most

    m log(1+W+H) − b m² W.

This increases in W because 1/(1+ac+H)>b. Substitute ac for W, then upper-bound the logarithm by D=u−u²/2+u³/3, u=ac+H. Since D≥2bac the resulting quadratic is increasing through m=1. Thus J=D−bac ≤.142854 nats, independently of history. The [check](checks/) certifies the inequalities and repeats the prior Laplace bound.

## AFC3 · PROVED · Adaptive minimax bound

Start with the SCI2 Haar prior. The first block has the smaller SCI2 bound J₀ since its design is independent of the signal. Conditional information adds by expanding the log likelihood ratio into predictive increments. Independent policy randomness may be revealed in advance. Padding a stopped protocol with null messages gives I≤J₀+(B−1)J for at most B blocks. SCI3 gives squared Hilbert–Schmidt minimax risk at least (5.4−J₀−(B−1)J)/14. The [receipt](experiments/feedback.txt) prints millionth bounds. At 26 adaptive blocks this is at least .128572, above the HFO3 fine-timing certificate .124766 with 49995 pairs. At 27 the bound is inconclusive, and at 90 vacuous. This is not a critical block count.

## OPEN · Physical scope

These are fresh continuum experiments, with exact independence across blocks. The full-line band-limited packets have temporal tails extending into earlier blocks. Choosing a later column based on an earlier measurement in the original single wedge is not justified by conditioning on the final schedule. TBC1 for fixed schedules does not by itself authorize that step. Construct a causal finite-window implementation or give a uniform sequential transfer. Stronger posterior bounds are also needed at 90 blocks.
