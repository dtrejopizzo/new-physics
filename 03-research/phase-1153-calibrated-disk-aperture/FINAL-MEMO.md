# CLOSED · Calibrated complex amplitude through a finite aperture

## Record check

Use [1152](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md) with signs discarded, [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md) and [1105 AEI2](../phase-1105-adaptive-exchange-instrument/FINAL-MEMO.md). Change the collected tail rail and feedback alphabet. [Checks](checks/) and [screen](bibliography/).

## CDA1153A · NO-GO · Blind collection

The unsigned derivative consists only of head 3 to tail 2 and head 2 to tail 3, each with lower block tV/(3D), plus adjoints for the real direction and opposite imaginary phases for the imaginary direction. Collecting only tail 1 as in 1108 traces out an orthogonal occupied mode on one side and vacuum there on the other. Neither the sea nor a later instrument can restore that derivative. All disk points coincide there. This does not apply to sign-labelled decisions.

## CDA1153B · PROVED · Uniform two-axis response

Instead collect tail 2, all heads and the register. Use K=M+3+D, p=1/4. In 1108B use k=8K and C=32K+8k=96K. The same support, central norm and Fourier integrals give band [64K,128K] in ET/(2πℏ) units and residual nonvacuum probability ε≤4K 4^(−8K)/3 <1/256 (decreasing from K=1). Thus the aperture product TW/(2πℏ)=64K suffices for this band of width W even as t decreases at fixed K. This changes the task of 1109, which required payoff contrast.

With vacuum residuals use one filled auxiliary and the paired ports at q=1/2. Require exactly one monitored click, one retained Alice particle and one Bob particle, checking totals at the end. Score zero on failure. For branch j Bob measures the spectral basis of U_j and sends the eigenvalue λ (at most D choices given j). After sign correction the head 3 amplitude multiplier is 1/(2√M), the matching tail multiplier 1/2 per monitored sign. Hence per sign the w to head 3 lower matrix entry conditional on Bob's rank-one outcome, **without normalization**, is

    p² t z λ/(12DM).

Indeed the input entry has U_j/√M, the register projection contributes λ, and both particles must arrive. Alice measures the off-diagonal Hermitian matrix with lower entry λ or iλ on this pair, zero elsewhere, using a passive basis rotation and occupation counts. Summing over both signs, M branches and D outcomes gives expectations g t (Re z, Im z), g=p²/3=1/48. The diagonal blocks give zero since a head and a tail never interfere within either block. Both settings have scores in [−1,1].

With residuals the mean vector remains affine b+tA x for x=(Re z, Im z). In any unit direction the input derivative divided by t has trace norm 4/3 from two isometric blocks and adjoints. Thus the residual branch matrix has operator norm ≤4√2/3 by bounded scores. The branch weights are independent of x by 1108B. Consequently

    σ_min(A) ≥ g−ε(g+4√2/3) ≥ g/2.

No knowledge of the actual residual covariance is used. This also permits additional stationary response perturbations of operator norm ≤g/4 in A with arbitrary admissible offset, giving floor s=g/4. The hardware perturbation bound is an assumption. Ideal storage, feedback, preparation and loss model remain as specified.

## CDA1153C · PROVED · Counted calibration

Assume independent runs with identical affine response for the signal and trusted standards 0,1,i. For N≥16 allocate n=floor(N/8) shots per input per setting including the unknown. Ignore leftovers. Denote two-vector sample means by y with matching subscripts and set H=[y_1−y_0,y_i−y_0]. Minimize ||H v−(y_x−y_0)|| over the closed unit disk, taking the minimum norm minimizer v. Each vector error e has expected squared norm ≤2/n. Write F=H−tA. Then E||F||²≤16/n by summing column errors, and E||e_x−e_0||²≤8/n. By minimality and the triangle inequality,

    ts ||v−x|| ≤ 2(||F||+||e_x−e_0||).

Thus risk ≤192/(nt²s²). Use zero whenever this bound exceeds one or N<16. Together with 1152C this matches min(1,1/(Nt²)) up to constants since the fixed pilots are independent of x and can be appended freely to the lower-bound experiment. Constants are large. The upper certificate is vacuous at 100000 shots for δ≤1. This is not a macroscopic demonstration.

## Next decision · OPEN

Can unknown pilot preparation be removed or bounded via internal reference operations? A common unknown rotation of all standards and signal can be absorbed into A by inverse rotation, so absolute phase needs a reference. Price feedback delay, memory and control slew before claiming device feasibility.
