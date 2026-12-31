# CLOSED · Collective field records with one unresolved phase

## Record check

[387-1](../phase-387-streaming-pointer/FINAL-MEMO.md) reopens for common-phase access. [Search](bibliography/). Priority OPEN. Retain the JEV1 common-loss disk comparison. Separate twirls per trial would erase coherences retained under one global phase average. The proof instead gives the competitor a stronger experiment. [Exact check](checks/).

## CMP1 · PROVED · A radial oracle with finite information cost

On each fresh input pair choose one of two branches after classical feedback, subject to the same pathwise independent real-emitter budgets. The signal branch gives the two emitted signal modes after capture at nominal e=.955, with coherent storage. The side branch can retain the **entire field** from every trial assigned to it. Require the final record probabilities to be invariant under one common relative phase rotation of all side inputs, with the signal inputs held fixed. This includes arbitrary joint invariant processing within side groups and classical adaptive mixing. It allows coherent use of invariant side information. It does not allow importing a signal phase standard to detect the absolute side phase.

At any parameter θ of radius t the side states are rotations of the side states at (t,0) by one common angle, since emission does not interfere the two arms. Replacing all side input pairs by the canonical phase family (t,0) gives exactly the same classical law by the stipulated invariance, including in a controlled protocol whose probabilities have that symmetry. We may then grant unrestricted joint processing of both kinds of quantum systems. No radius value is disclosed. We also give side inputs ideal transmission and the VLE1 bath purification. Dropping ancillary modes and applying vacuum loss would reproduce the old side system. The canonical phase map is differentiable except at the origin, a null set for the disk prior.

## CMP2 · PROVED · Exact lossless radial score for unequal emitters

Let l₁,l₂ be the release probabilities on a side trial, k=√(l₁l₂), B=diag(√(1−l₁),√(1−l₂)), S the two-by-two exchange matrix and w=2tk. Order the two signal ports first, then the two purifying partners from VLE1. With C the one-body covariance, put

    Z=2C−I = [[w S, B],[B,0]],    T=∂_t C = [[k S,0],[0,0]].

Phases are absorbed into the modes. For positive releases C and I−C are positive definite: the Schur complements in I±Z are diag(l₁,l₂)±w S with determinant k²(1−4t²)>0. PSC1's one-body symmetric score equation becomes X−ZXZ=4T. The solution is

    X = [[x S,Y],[Y,x B S B]],
    Y_ii = w x B_ii / l_i,   Y off diagonal zero,
    x = 4k / [(l₁+l₂−l₁l₂)(1−4t²)].

Indeed the reference block of ZXZ is x B S B. Its mixed block is wx B+B Y B=Y. Its signal block is x S times

    w²(1+B₁₁²/l₁+B₂₂²/l₂) + B₁₁² B₂₂².

Subtracting gives the stated denominator. Thus the radial quantum information is exactly

    Tr TX = 8 / [(1/l₁+1/l₂−1)(1−4t²)].

If either release vanishes, the only accessible input marginal is fixed and the information is zero. The formula concerns the enlarged experiment. It does not claim attainability by a globally invariant detector. For a radius-only family the trace in Cartesian coordinates equals this radial value away from zero.

## CMP3 · PROVED · Common drive envelope

Writing c_i=−log(1−l_i), convexity as in PIF2 and tanh x≤x bound the radial trace by 4 times the mean arm cost divided by 1−4t². Let z=t²/R², R=.35. Let M(z) denote JEV1's linear interpolation on tenths. The total classical Fisher trace of any final record is bounded by

    max{ M(z), 3940/(1−4R² z) }.

Indeed these two functions divided by 985 bound the respective per-mean-cost traces. For each coordinate apply the flagged quantum score argument of SPF2 at every adaptive step. New copies are products with the retained conditional memory, and intermediate instruments cannot increase the sum. Use the larger price on each branch and the single pathwise budget below 985. The density is differentiated at fixed controller rules. No cost is counted twice.

Both functions are convex on every tenth. The [program](checks/common.py) rounds the pointwise maximum upward at thousandths of the radial variable and integrates its linear chord upper bound exactly against 4(1−z)³. Including the prior score 24/R² gives a lower bound on hybrid minimax risk of

    980000000000000000 / 1491620129521188978079 > .000657.

The prior identity remains valid by removing a small circle around the origin then shrinking it. The omitted inner boundary term vanishes with circumference for bounded projected estimates because the probabilities sum to one. Finite score integrals control the omitted interior by Cauchy.

The STRP4 eight-qubit strategy has risk below .000657 under its specified translation noise. Hence it separates even this stronger comparator under the same calibration and common-loss assumptions. Signal-only copy storage and a common-phase field branch were both priced. Unrestricted measurements of the phase of the full side field would include the assisted strategy itself and are outside the conclusion.

## OPEN

Assess the physical noise and controlled rotation cost of the finite carry. The margin is small and the passive source and detector idealizations remain consequential.
