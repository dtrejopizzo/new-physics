# CLOSED · Passive transfer and an upstream ambiguity

## Record check

[326-1](../phase-326-shared-phase-cost/FINAL-MEMO.md) reopens by inserting [M13](../phase-003-fermionic-readout/CAPTURE.md) before the switch and again before readout. [Search](bibliography/). Priority OPEN. The grid and nuisance slopes were chosen to exhibit separation, without optimality claims.

## PTA1 · PROVED · Exact compression in the passive channel

Use the continuous source of PCR1 in the dimensionless input aperture. Take a slot Δ with input window W=Δ/3, a second window W for simultaneous emission, pointwise mixing and recapture, and a last W reserved for charge measurement and reset. Rescale input modes by W^(−1/2) and the source frequency units accordingly. Assume M13's Markov model, fresh vacuum ancillary levels and separate vacuum transfer rails, synchronous negligible propagation delay, no storage dephasing and reset within the reserve. The initial source need not be vacuum. All efficiencies below are probabilities.

Capture the two orthogonal bright modes (e±io)/√2 by M13 at common probability p. Emit each stored level into its own rail with the same real unit envelope f, for example rescaled e. On the emission window choose B=−√p f/√(1−p∫start^time f²), H_d=0. The homogeneous amplitude is the denominator, so the output field receives √p f times the initial level by z=y−B†x. Recapture each mixed rail into a fresh level by scalar M13 at p with envelope f. Discard all other ports. With input bright covariance K, output covariance is exactly

    η M K M*,    η=p³,    M=∫ |f(s)|² exp(−iα(s)σ_x) ds.

Indeed the three signal amplitudes multiply, and all remaining annihilators entering the two final levels are vacuum terms by the passive dilations. Gauge-invariant quasifreeness is preserved by linear substitution in Wick determinants. Transfer channels other than the two final levels are inaccessible.

For target α₀ factor out the target and put z=∫ |f|² exp(i(α−α₀)). The remaining matrix is |z| times the rotation by arg z, by the real cosine and sine expansion. If the angular error is bounded by a<π/2, then |arg z|≤a and 1−|z|²≤sin² a≤a². Relative to the target at matched efficiency η, the rotation changes the count law by at most .024a² by SWB2. The extra attenuation independently deletes occupied labels with probability 1−|z|²: this scales the two means by |z|² and the double determinant by |z|⁴, fixing the law. Its total variation cost is at most 1.1ηS a² by expected deleted count. Thus the leakage is quadratic even with a changing angle. Vacuum transfer rails remove the hidden occupied complement in ATM1.

## PTA2 · PROVED · Integrated transfer coupling

In M13, B†B=tr(D⁻¹D′)=(log det D)′ almost everywhere. Hence the integrated squared tunnel norm for two-mode capture is −2 log(1−p). Scalar emission and recapture each cost −log(1−p) per rail by the same integral or direct substitution. Total per signal is −6 log(1−p). This is dimensionless, excludes internal Hamiltonian control and does not specify electrical dissipation. The profiles vanish at endpoints with bounded first weak derivatives by DMO1. D≥(1−p)I and the Sylvester inverse in M13 bound V′, so B has bounded slew for each p<1. The controls are finite but are not shown to meet a particular device cap.

## PTA3 · CONDITIONAL · Matched finite loss comparison

Assume the common p is known and stable, independent of assignment. Use SPC4's random blocks with mixer constant at most tΔ in time units (t denotes the response ratio here), m=2000 bypass readout controls and one terminal bit. Divide the slope estimator by η before final clipping. The nominal signal law is PCR1 with (a,b,c) replaced by η(a,b,c). Thus use SPC3 with zero odd term, rescaled D,R,c and E=(.024+1.1ηS)A(2,t). The guard ensures angular error below π/2. The comparator has identical transfer, fixed unswitched rails, both raw bits and adaptive signal versus known-label readout calibration as in PRS2. The same nuisance path proof applies with those rescaled constants. It gives a lower bound even when the comparator knows p.

The [check](checks/transfer.py) uses rational enclosures and retains unscaled ab upper bounds where conservative. The [receipt](experiments/transfer.txt) lists p,η,10000 times the selected nuisance slope, and fixed risk floor in millionths, then response ratio, guard, active block length, blocks and randomized risk ceiling in millionths. For p=.97 and t≤5, 641 blocks of 16 guard and 140 active slots consume 99996 slots. There are 87740 signals, 2000 controls, one flush and three idle slots in the full budget. Worst slope MSE is below .002402 against a fixed floor above .003068, a reduction exceeding 21 percent. This does not establish absolute improvement over a lossless apparatus. Neither the transfer calibration nor independent physical feasibility is certified by these bypass controls.

## PTA4 · NO-GO · Equal delivered states at opposite slopes

Set intercept 1/2, P=S/2, and slope ±h with h=.055. Let the initial capture efficiencies in the two bright coordinates be p(1∓q), p(1±q) respectively, where q=ch/P. The check gives q<.021140. At p=.97 both efficiencies lie strictly between zero and one. M13 realizes the diagonal attenuation by scaling the two rows separately, since the integrated row Gram matrix is diagonal. Each hypothesis has the same average capture efficiency.

Before loss the diagonal entries are P±ch and P∓ch, and the real off-diagonal (a−b)/2 is unchanged. After loss both diagonal entries equal pP(1−q²), while the off-diagonal is multiplied by p√(1−q²) under either hypothesis. The entire delivered two-mode states coincide by quasifreeness. Tensoring fresh vacuum rails, arbitrary downstream processing, repeated copies and bypass readout controls cannot distinguish them. The average squared error at the two slopes is at least h²=.003025 by expanding the two squares. This obstruction survives perfect downstream switches. It allows unknown static arm imbalance and does not apply to calibrated differential capture or probes injected upstream.

## OPEN

Can randomizing the capture profiles before unequal gains or paying for upstream standards restore a separation without assuming the relative efficiencies known? Check the hardware ordering carefully: permuting stored labels after attenuation cannot remove PTA4.
