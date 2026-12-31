# CLOSED · Fixed integration windows with digital acceptance

## Record check

[1006](../phase-1006-operational-monitor/FINAL-MEMO.md) route 1006-1 reopens for implementation. Retain the repeatability, common monitor frame, noise and third derivative hypotheses of [1005](../phase-1005-time-monitor-budget/FINAL-MEMO.md) TMB1 and the timing, matched blanks and thermal model of [1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md). [Design](DESIGN.md), [search](bibliography/), [code](checks/bins.py), [nominal tables](experiments/bins.txt). Bounds and thresholds were selected during analysis. No experimental data.

## FBM1 · PROVED · Fixed monitor

For each of four couplings record 256 independent repeats. One repeat integrates each real component over 72 consecutive equal bins of length 1/6, multiplying each integral by √6. This is an orthonormal projection P with 144 coordinates. Add independent Gaussian noise of standard deviation 0.0005 per coordinate and round to the nearest signed 24-bit code of step u=2^(−22). Reject any overflow. For each command subtract a nominal table accurate to u per coordinate from the recorded mean and require the Euclidean norm at most L=0.00051. Implement by squaring integer differences between summed codes and 256 times nominal codes, then comparing their sum times u² with 256² L². No square root or packet-specific analogue weight is needed.

The linked program constructs the tables from PTE2. For a=(1−y²)³ and b=B y^j a, let S be the integral of a²+b² and h=1/4+3∫_{−1}^y(a²+b²)/(4S). With D₀ the common denominator of the antiderivative, H=4D₀ S h is a polynomial with integer coefficients. Each normalized bin integral equals the bin average of c/√6. Its component squares at each point are D₀ times a² or b² divided by 12H. Use 1024 midpoints per bin, integer square roots with absolute truncation error ≤2^(−40), restore the component signs and round the average to step u. PTE2 bounds the second time derivative of c by 112.6, so the midpoint error is ≤113/(48·36·1024²) using 1/√6<1/2. With truncation this is below u/2. The tables list the positive label for each family. Negate the second component for the other label.

An initial symmetry check failed because the inverse capture factor h is increasing. The target envelope has parity but the coupling does not. The corrected tests check the earlier versus later amplitudes and component signs. The decision code tests nominal, overflow and both sides of the one-coordinate threshold. An initial tail allowance of 0.000094 also failed exact arithmetic and is replaced below.

## FBM2 · PROVED · Hidden energy from three means

Write f for actual minus nominal coupling in the monitor frame. On each group of three adjacent bins let Q project onto quadratics. By OPM2 and the group length 1/2,

    ‖(I−Q)f‖² ≤ (1/5)²/(2⁶·64·720) < 0.000117².

On a group rescaled to [−1,1], the first three Legendre polynomials have mutually orthogonal projected means by parity and zero integral. Their squared norm retention factors are 1, 8/9 and 40/81 respectively. Indeed the linear means are −2/3,0,2/3 and the quadratic means are 2/9,−4/9,2/9. For any g in ker P, the projection onto Q thus has norm at most √(1−40/81)‖g‖ by duality against unit quadratics. Hence ‖g‖≤√(81/40)‖(I−Q)g‖. More directly, the oblique reconstruction R=(P restricted to ran Q)⁻¹ P has norm ≤√(81/40) and f−Rf lies in ker P with (I−Q)(f−Rf)=(I−Q)f. Therefore

    ‖f‖ ≤ √(81/40) (‖Pf‖ + 0.000117).

In particular ‖Pf‖≤0.000594 implies ‖f‖<0.00102. This prices the full row rather than requiring the gradient measurements of OPM1.

## FBM3 · PROVED · Statistical test

Before rounding the averaged noise has coordinate variance v=0.0005²/256. With no overflow the observed norm differs from the unrounded residual mean norm by at most 18u including table error. Use TMB1's noncentral squared Gaussian bounds at x=12. If ‖Pf‖>0.000594 the noncentrality exceeds 360. The lower deviation threshold 144+360−2√((144+720)12) exceeds 272 and increases with noncentrality, while (L+18u)²/v<272. Thus any command violating the projected bound makes overall acceptance probability below exp(−12)<1/160000. Overflow can only reject.

When every ‖f‖≤0.00001, noncentrality is ≤0.00001²/v. The upper deviation threshold is below 258 and (L−18u)²/v>258. Each true coordinate has magnitude below 1.184+0.00001 by PTE2. Noise within 0.01 cannot overload the converter. A Gaussian tail union bound over all readings is at most 2·147456 exp(−200)<1/160000. Total near-nominal rejection probability is below 5/160000.

## FBM4 · PROVED · Risk and resource accounting

There are 147456 monitor codes (442368 bytes packed, excluding flags and metadata), 1024 monitor trials, 800 orientation trials and 98176 science and matched blank trials. On the certified projected region the PTE1 contraction applied to the independent injected packet projector bounds each sign excess error by e=0.00102+0.75·0.012²=0.001128 including timing. This step needs identical coupling and common background for the matched blank. The orientation contrast after thermal loss exceeds 311649/819200−0.03−4·0.00102>0.34. Retain the [1002](../phase-1002-stationary-orientation/FINAL-MEMO.md) sign test and [1001](../phase-1001-blank-calibrated-coherence/FINAL-MEMO.md) ratio rule with denominator cutoff τ=0.058. As in OPM4 the denominator rejection exponent N(0.064−τ−0.36e)²/(2·0.36²) exceeds 11 and centered numerator standard deviation is below 0.0034. Conditional on monitor acceptance for a fixed certified response, fresh data yield worst absolute mean error at most

    (0.0034+e)/τ + 2^(−11) + 2·2^(−11).

Even adding 5/160000 for a zero fallback near nominal gives less than 0.080. Outside the projected region only the false acceptance probability is bounded. The tests use fewer than one percent of TMB2 readings with a looser risk bound than OPM4.

## OPEN · Interpretation

The 24-bit figure describes digitization of noisy values, not effective precision. The model assumes unbiased rectangular integration, independent noise, common frame, no loading change, smooth repeatable responses and reset. No hardware or priority clearance follows. Next compare with matched signal-plane receivers under identical aperture, nuisance and monitoring costs before interpreting this as a many-body advantage.
