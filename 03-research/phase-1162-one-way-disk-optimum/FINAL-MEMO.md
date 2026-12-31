# CLOSED · One forward message saturates the disk bound

## Record check

Reopen [1161-2](../phase-1161-crossed-passive-disk/FINAL-MEMO.md) with conditional passive settings. Unlike [1087](../phase-1087-classical-feedback-cost/FINAL-MEMO.md) Alice retains no coherent subsystem after counting. Use the unsigned [1160A](../phase-1160-traceless-disk-source/FINAL-MEMO.md) source with any D≥2. [Checks](checks/) and [screen](bibliography/).

## ODO1162A · PROVED · Unrestricted per-copy bound

First use equal independent vacuum transmission p per bank. Only two arrivals depend on x, since each marginal is constant. Conditional on both, identifying H,V with two logical levels gives the qubit with diagonal a,b and lower entry tx tensored with I_D/D. Every joint effect therefore induces a qubit effect by normalized partial trace on the code. For effect diagonal d,e and off-diagonal f the Fisher trace contribution at zero is

    4t²|f|²/(ad+be) ≤ 4t²(bd+ae).

The gap numerator after removing 4t² is ab(d−e)²+de−|f|². Hence equality in the summed bound requires and suffices that almost every nonzero induced effect be rank one with equal diagonals. For merged loss flags, first refine them. Equality additionally requires unchanged score on merging, by conditional variance. Effect densities relative to trace handle continuous outcomes. The total per-shot trace is at most 4p²t². Both eigenvalues reach the best possible common floor 2p²t² precisely at trace equality and isotropy.

## ODO1162B · PROVED · Passive saturation

For M=D²−1, Alice uses rows indexed by j and fourth roots τ with amplitudes

    h₀/(2√M) + τ z_j/2

on head h₀ and tail vector z. They resolve identity by phase cancellation and extend to a passive unitary with vacuum ports. Send only j. Bob measures the eigenbasis of U_j and records eigenvalue λ. The joint row on H,V is proportional to (1,τλ) times the same register bra. Conditional on both particles, each resolved probability is

    [1+2t Re(τλ x)]/(4MD).

Thus both equality criteria hold. Report Z=conj(τλ) on coincidences and zero otherwise. Then E Z=p²t x and E|Z|²=p². No return bit or occupied auxiliary is used. This uses Bob storage and a shared phase convention. It does not settle the optimum over nonadaptive fixed networks.

For D=2 rephase the three Weyl tail coordinates to use Hermitian Pauli X,Y,Z. Alice instead uses the four orthogonal rows (1,ξ s₁,ξ s₂,ξ s₃)/2 with s₁s₂s₃=1 and a fair recorded choice ξ=1 or i. Bob measures (s₁X+s₂Y+s₃Z)/√3, a Hermitian involution by anticommutation. The logical row ratio is ξλ for eigenvalue λ=±1. The same moments and equality follow by averaging the two axes. Only four Alice and two Bob modes and a two-bit forward message are required. This describes the readout, not preparation of the two-electron input.

## ODO1162C · PROVED · Continuous minimax constant

For N independent shots divide the sample average by p²t and project onto the disk. Worst squared error is ≤1/(Np²t²). Conversely on the square of half-width h<1/√2 the qubit state dominates (1−√2 h) times its central value by convexity along each radius. Derivatives are constant, so the conditional Fisher trace is at most 4p²t²/(1−√2 h) for each shot even given earlier classical records. Scores add in second moment by conditional centering. Use the product prior with coordinate density cos²(πu/(2h))/h on [−h,h]. Integrating its squared log derivative gives π²/h² per coordinate. Integration by parts against the joint data and prior density gives expected dot product of estimation error (estimate minus parameter) with joint score equal to two, since boundary density vanishes. Cauchy–Schwarz and zero conditional mean of the data score give worst risk at least

    4 / [4Np²t²/(1−√2 h) + 2π²/h²].

Taking h=N^(−1/4) for sufficiently large N proves lim N R_N=1/(p²t²) for arbitrary per-copy measurements with classical adaptation. No inter-copy quantum memory is allowed. This asymptotic statement is for the vacuum attenuation experiment only.

## ODO1162D · PROVED · Six-mode error budget

At p=1/2 and N=100000 the ideal upper is 16/75000. The [1161B](../phase-1161-crossed-passive-disk/FINAL-MEMO.md) aperture at K=6 has TW/(2πℏ)=384. Its residual mixture adds at most 4·10⁻⁷ to projected risk. For the finite lower bound the same coupling subtracts at most this amount from the vacuum lower bound for measurements of these outputs. With h=1/10, √2<1.415 and π²<10 this leaves risk above 0.000167.

Allow systematic errors in the coincidence readout only, with trusted flags. Suppose Alice's actual isometry and each conditional Bob isometry differ in operator norm from their target by at most ε_A and ε_B after irrelevant phase conventions. Coherently retain Alice's outcome to represent feedback as a controlled isometry. Telescoping bounds joint norm error by ε_A+ε_B. The complex score is a diagonal contraction, hence expanding the two expectation differences bounds conditional bias by 2(ε_A+ε_B). For independent stationary trials the second moment remains p². Thus projected risk is at most

    1/(Np²t²) + 4(ε_A+ε_B)²/t² + 4·10⁻⁷.

For a combined norm error ≤0.005 this is below 0.00075. This is a tolerance specification, not measured performance or a budget for learning the isometries. Unverified input phase, loss and delay can invalidate it.

## Next decision · OPEN

Can fixed simultaneous passive outputs attain the same equality conditions without Bob storage? Alternatively price the two-bit latency and validate the required phase control with counted pilots. Priority and hardware remain open.
