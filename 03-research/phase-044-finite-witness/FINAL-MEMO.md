# CLOSED · A finite supporting-line violation

## Record check

The [design](DESIGN.md) fixes the comparator before tuning. The [literature](bibliography/) and [DT5](../phase-024-delayed-axis/TEMPORAL.md) preclude treating general three-decision optimization as original. The test concerns a particular tilted capture and calibration box. The trial budget below is a post-calculation choice.

## FW1 — PROVED

Use the [CS1 conventions](../phase-043-counter-slope/FINAL-MEMO.md). Assume the one-particle differences have axes Z and X with positive biases. The parameter vector $(L,b,H,m,c_1,c_2)$ is within 0.00001 componentwise of
$(0.291280,0.013956,0.291068,0.011985,0.013956,0.011985)$.
Only physical states in the box are intended. In particular the coordinates need not be independently realizable. Use the same two capture modes before any readout. For successes $P_1,P_2$ define $P=(8P_1+P_2)/9$.

The best recorded mixture of orthogonal two-mode bases has
$$
18P=9+8c_1+c_2+\max\{8L+m,8b+H,\sqrt{64L^2+H^2}\}.
$$
Indeed maximize $8\max(b,L|z|)+\max(m,H|x|)$ over the unit disk by distributing the maxima. The constant branch is dominated, each single-axis term attains its own maximum at a pole, and Cauchy–Schwarz gives the joint branch with equality along $(x,z)\propto(H,8L)$. Randomization cannot increase a linear objective. The formula allows independent decoders and separate use of empty and double counts.

For a concrete alternative put $(h,z)=v(0.086)$ and $(x,y)=v(0.042)$ where $v(t)=(2t,1-t^2)/(1+t^2)$. Choose the three Bloch directions $(-h,z),(x,y),(x,-y)$ in X,Z order with masses
$$
p=x/(h+x),\quad q=(1-p-pz/y)/2,\quad s=1-p-q.
$$
The [rational check](checks/) verifies positive masses, zero vector mean and the strict bounds below. Each effect is its mass times identity plus the same mass times its Pauli direction. These sum to identity and have rank one. Decode the respective sign pairs as $(+,-),(+,+),(-,+)$. Decode the empty and double sectors separately by their calibrated likelihood signs. The positive-bias convention and the fixed electron model determine those signs from D and E in CS3. The one-particle decoders are fixed throughout the box since $Ly>b$ and $Hh>m$. Direct evaluation gives
$$
2P_1-1=c_1+p(b+Lz)+q(b+Ly)+s(Ly-b),
\qquad 2P_2-1=c_2+p(Hh-m)+(1-p)(m+Hx).
$$
These are affine in the parameters. Check all 64 vertices for the lower bound and use 2.34843 as a strict upper bound for all three comparator branches by squaring the positive joint bound. Thus
$$
P_{\rm three}>0.6374535,\qquad P_{\rm basis}<0.6373419,
\qquad P_{\rm three}-P_{\rm basis}>0.0001117 .
$$
The last inequality uses unrounded bounds. The [grid](experiments/) chose the receiver, not the parameters. No tangent extrapolation enters.

## FW2 — CONDITIONAL · Prospective falsifier

Assume the CS3 electron preparation and ideal ancillary dilation, fixed axes, charge resolution, correct scalar decisions, common loss and independent validation of the box. Grant both strategies the same three output rails and passive unitary capability. The basis comparator uses an idle ancillary rail. Read all counts, without postselection. The theorem distinguishes readout classes at fixed capture, not separately optimized capture planes. Calibration of the full conditional states is needed. The earlier binary64 computation is not a certificate of that calibration.

For a concrete test choose independent trials with hidden task probabilities 8/9 and 1/9, uniform signs and task revealed only after measurement. Grant at most 0.000010 absolute systematic deviation in weighted success to either class beyond the box, including axis errors. These are hypotheses, not demonstrated laboratory tolerances. With 800 million trials, compare the observed success fraction to 0.6373977. Under any basis model the upward deviation needed to exceed the threshold is greater than 0.000045. Under the specified alternative the downward deviation to fall below it is also greater than 0.000045. Each one-sided error probability is bounded by $\exp(-2\cdot800000000\cdot0.000045^2)=\exp(-3.24)<0.04$ using the Bernoulli argument in [Paper 01 section 7](../../04-papers/01-two-mode-discrimination/main.tex). These are separate simple decision errors conditional on the calibration guarantees. The design neither optimizes trial count nor includes the cost of validating the box. Leakage of the task or correlated drift invalidates it.

## Decision

Positive on the declared box. Route 044-1 is the only attempt. Independent review, equivalence to the existing qubit formulas, and a stronger bridge to the general access principle remain open.
