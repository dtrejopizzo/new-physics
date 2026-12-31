# CLOSED · Self-calibration from the live record

## Record check

[663-1](../phase-663-leakage-radius/FINAL-MEMO.md) reopens because its sign compression discards physical click data. [Search limits](bibliography/README.md). The blanking fraction and projected update were selected during analysis. [Exact enumeration](checks/raw.py), [receipt](experiments/raw.txt). An attempted second-moment cap 1.4 failed enumeration (even an ideal fair click with p=1 has second moment 2). The corrected proof uses 2.4.

## RPC1 · PROVED · The electronic counterexample is distinguishable

Use [RCL1–3](../phase-661-reversal-clock/FINAL-MEMO.md) with known exchange angle π/4 and both pointer angles .769. Write k=sin²(1.538)/4. Conditional on past history, frame and any cue fixing electronics, the true logical pointer signs J₁,J₂ and fair exchange reversal b obey E[bJ₁J₂]=k x_i for the current Pauli coordinate. This uses the private B and spectator averaging for arbitrary conditional memory and a fresh independent input. Gains can depend on source identity and history, but must be committed before current private controls, independent of their realizations. No feedback from the current first click to the second device is allowed.

Let R_j be independent private fair pointer polarities and Y_j the physical binary clicks. The joint classical model conditional on ideal signs has independent ports with

    Pr(Y=1 | J,R)= f + l(1+RJ)/2,    l=.96(e−f),

where e≥.95 and 0≤f≤.005. Indeed polarity swaps the two Lüders labels, and tracing orthogonal residual pointer states gives classical noise on each ideal branch. The second interaction acts on memory and never recombines those branches, so conditioning on both ideal signs is valid even for sequential measurements. Subsequent memory may depend on the entire transcript.

For f=0, E[4Y₁Y₂ | J₁,J₂,b]=l₁l₂ after polarity averaging. Thus the two live worlds of LRD3 have different double-click probabilities whenever their mean gains differ. The raw statistic measures the same gain product that scales the reversed sign, even for correlated port drifts. No standards or additional detector action are required in this case.

## RPC2 · PROVED · Unknown false reports with private blanking

For f potentially positive use independent active flags with probability p=.95 at each port. On a blank, set the release coupling to zero after the usual pointer interaction and discard the pointer, reading the same empty detection rail for the full slot. This assumes identical electronics on empty and missed events and no sensitivity to the blanking command. Conditional on the ideal signs a blank clicks with probability f. Define

    U=R(2Y−1),
    W=1+(2Y−1)/p on active,    W=1−2Y/(1−p) on blank.

For known zero false rate take p=1 with only the active branch. Averaging at fixed J gives

    E U=p l J,    E W=l,    E UW=p l J,
    E W²=2l−1+1/p+4f/(1−p) ≤ 2.4,

omitting the final term when p=1. For UW the extra active term averages to zero because it is proportional to R. The second moment follows by squaring, using l≤.96. Put S=bU₁U₂, V=W₁W₂ and c=k p². Conditional on past and cue, with G=c l₁l₂,

    E S=E SV=G x_i,    E V=l₁l₂,    E V²≤2.4².

In particular G≥g=.20 p² by RCL3. These are conditional moment identities, without division by a random estimate.

## RPC3 · PROVED · Full-state finite risk

Start at z=0 and hold z fixed over each block of fifteen live settings. Use H_i=S−c z_i V at setting i. Project z+H/(gt) onto the physical Pauli body after block t. The conditional mean is G(x_i−z_i). Since both vectors have squared norm ≤3 and c,G≤1/4, the summed expected second moments are bounded by

    B=15+3·2.4²/16+6/16.

Indeed the cross terms are −2c z_i G x_i, bounded in absolute sum by Cauchy–Schwarz even under within-block drift. Projection contracts distance to x. Expanding the squared step and conditioning at each visit gives expected coordinate loss L_t≤(1−2/t)L_{t−1}+B/(g²t²). Dropping the negative term at t=1 and inducting gives L_t≤B/(g²t). Divide by four for squared Hilbert–Schmidt loss.

With 833 blocks (12495 live trials, 24990 read slots), risk is below .152 including false reports and below .124 with f=0 and no blanking. The RCL3 duration remains under 100000 normalized units if private gating and classical processing fit existing handling time. These are upper bounds, without experimental validation or a comparison of optimal constants. This proves consistency even for total source disclosure within the electronic nuisance model. It does not refute LRD1 for compressed signs.

## OPEN

Can unknown coherent pulse areas be identified from the same transcript? The raw statistic calibrates electronics only. Controller access to current flags, non-Markov output rails and disturbance of the stored memory by the release switch require separate tests. Independent priority remains open.
