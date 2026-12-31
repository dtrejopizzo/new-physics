# CLOSED · A two-mode causal buffer exceeds the instantaneous ceiling

## Record check

[743-1](../phase-743-temporal-routing/FINAL-MEMO.md) permits arbitrary time-local routing before two counters. [127](../phase-127-causal-loading/FINAL-MEMO.md) motivates the scalar port dynamics. Here one incoming field writes two overlapping temporal modes together, then emits to empty rails. [Search limitations](bibliography/README.md), [certificate](checks/buffer.py), [receipt](experiments/buffer.txt). Loss budgets, taper, pilots and thresholds were chosen during analysis. No priority or laboratory claim.

## CMB1 · PROVED · Causal synthesis with finite rate

Use [LCD1](../phase-720-low-carrier-disk/FINAL-MEMO.md) on one aperture of duration T, in dimensionless units T=1. Use the [MPR2](../phase-738-matched-plane-risk/FINAL-MEMO.md) orthonormal columns e₁,e₂ on the aperture. Write h for the unit plateau with linear rise and fall of length δ=1/4000 at either end. Define W(t) as a two-entry column with entries √κ h(t) conjugate(e_j(t)), κ=.94. Two initially empty memory modes have one-particle amplitudes z. The passive write law with scalar incoming amplitude u is

    z' = −KK†z/2 + K u,      u_out = u−K†z.
    F' = WW† F^{−†}/2,       F(1)=I,      K=F^{-1}W.

The terminal-value equation is an offline control definition using known templates. Differentiation gives FF†=I−∫_t^1 WW†≥(1−κ)I by orthonormality and h≤1. This bound keeps the local solution invertible and bounded throughout, giving global existence by ordinary continuation. As F'=FKK†/2, (Fz)'=Wu. Thus the terminal rows on the incoming continuum are exactly W. Norm conservation follows from (||z||²)'=|u|²−|u_out|². Solving backward given terminal state and outgoing field proves unitarity, so the transformation preserves CAR including the empty ports. The discarded output never returns. No cloning or second electronic excitation is used.

Each memory suffers a common known pure loss with power transmission ℓ in [.98,1] to vacuum. Then over a second aperture each emits into its own empty lead. Let w be the saturated terminal envelope of [739](../phase-739-trine-synthesis/FINAL-MEMO.md), q=∫w² in [.10497155,.10497161]. Set j=√κ h w/√q and use the scalar version of the port with coupling j(t)/√(1−∫₀ᵗ j²). The emitted column is −j by solving for the homogeneous amplitude. A fixed two-port unitary chooses either basis below, followed by two independent rested pulse-2 filters with real row w. Since all remaining inputs are vacuum, the measured one-body covariance equals the compression to h e₁,h e₂ multiplied by

    Q = κ² ℓ (∫h w²)²/q > .09.

Indeed ∫h w²≥q−2δ, and (q−2δ)²/q increases in this range. The counters see the original filled sea through the same map. No assumption of independent output occupations is required.

### Control and time price

The real carrier-stripped e_j envelopes are bounded by 1.6 and their derivatives by 6 from the [721](../phase-721-local-signal-comparison/FINAL-MEMO.md) Gram bounds and 739 spectral integrals (6,4 for values and 9,16 for derivatives). Thus ||W'||<9125 including carrier 5. The write coupling has norm below 10 and derivative norm below 38000 by ||F^{-1}||<4.1 and K'=F^{-1}W'−KK†K/2. The release coupling has magnitude below 13 and slew below 53000 by √(q(1−κ))>.079, |w'|≤1.5 and the cubic derivative term. These are almost-everywhere bounds, both couplings continuous and zero at boundaries. In physical units multiply coupling by T^{-1/2} and slew by T^{-3/2}. These are additional actuators, far beyond the terminal command cap. Piecewise Lipschitz control is assumed, without a hard Fourier cutoff.

Charge 92000 paired signal shots, 1500 real pilot shots and 1500 disabled-input shots. Price each at two apertures plus 20 reset units, and two changes at 60 reference slots of 21 units each. Total 2092520 units within 2100000, and 95000 preparations at most. The reference slot convention is one aperture plus 20 units, explicitly assumed here. TVR3 receives all 100000 trials without switching losses. Exact empty initialization and rested filters are model assumptions as in 743, not deductions from 20 units of decay. Fresh ports or active resets must deliver those conditions. The intervening loss is an effective channel, not a derivation from a material coherence time. The hardware must maintain the given transfer during writing and emission.

## CMB2 · PROVED · Calibration and taper errors

Use the point x=0,y=−t of [AIF2](../phase-741-adaptive-information/FINAL-MEMO.md), t=im/slope from the unmodified basis. In the tapered compression write P for half the trace, R for real off-diagonal, D for imaginary off-diagonal. The means before readout of the appropriate oriented occupation pairs are Q(P±D) or Q(P±R). Swap labels if necessary. P and R depend only on x, D only on y, since both columns carry the same carrier and the orbital overlap matrix is real.

Here are explicit bounds prior to multiplication by Q. Each orbital overlap changes by ≤1.6δ since ∫(1−h)=δ and orbital envelopes are bounded by one. Each original overlap is at most one. Therefore each product changes by at most ε=2(1.6δ)+(1.6δ)². The constant excess block, x derivative and y derivative each have entry errors ≤ε by the two half-weight products.

For the sea, use the [721 kernel](../phase-721-local-signal-comparison/FINAL-MEMO.md) I/2−i PV(1/(u−v))/(2π). The real entry error is at most 1.6²δ(1+10/6): the identity term uses 1−h²≤2(1−h), and the sine after carrier removal is bounded by 5|u−v|. For the imaginary entry antisymmetrize the real envelope product, dividing the difference by two. The difference is bounded by 2·1.6·6|u−v|. In both integrals use ∫∫(1−h(u)h(v))≤2δ. The imaginary error is thus at most 2δ·1.6·6/6. This treats the singular kernel before taking absolute values.

The check inherits the MPR2 intervals. At the chosen point,

    .403<P<.414,   |R|<.006,   |D|<.001,
    |P_x|<.046,    R_x>.247,   D_y>.247.

Indeed the untapered imaginary part vanishes at −t and t<.096. Put β=P_x/R_x and γ=D/(P−βR). Then |β|<.20 and |γ|<.0025. All constants depend only on the known transfer at the design point.

## CMB3 · PROVED · Efficient information in the full paired record

Assume common stationary affine readout d+ηp as in 741. In the main block let H and S be empirical half-difference and half-sum of paired bits, in the pilot let A be the empirical half-difference, and in the disabled block let Z be one detector's mean with capture disabled (mean d). Use independent preparations. For the local score bound freeze

    L = H−γ(S−βA−Z).

Its expectation is ηQ[D−γ(P−βR)], zero at the design point. Derivatives in d,η,x vanish there, and the y derivative is ηQ D_y. The rows also identify nuisances locally since Z supplies the intercept and P R_x−R P_x is positive. No external occupied reference is used. For any unit-y tangent, differentiating the finite record expectation gives its score covariance with L. Cauchy–Schwarz and minimization over nuisance directions lower-bound efficient Fisher information by (ηQ D_y)²/Var L.

For one paired read, the half-difference second moment is at most (d+ηQP)/2 and the half-sum second moment at most d+ηQP by binary arithmetic. Set m=(1/900+.414Q)/2. By the triangle inequality in centered L² for the main block, and independence between blocks,

    Var L / η ≤ m(1+.0025√2)²/92000
                  + .0025²(.20² m + 1/900)/1500.

This allows arbitrary correlations within the pair. The resulting ratio divided by η increases with Q since its numerator is quadratic and its denominator positive affine. At .09 the rational check gives a floor above 2350. Thus the buffer achieves more than 1.48 times the [TVR3](../phase-743-temporal-routing/FINAL-MEMO.md) upper bound of 1579η at the same operating point and calibration convention. The only decimal part imports 738 interval inputs with its outward padding. All subsequent budget comparisons use fractions.

## Scope and next dependency

This is a positive separation under a passive Markov port model, with two extra memory modes, vacuum leads, known complex controls, shared readout calibration and a changed latency. It is not an equal-actuator comparison, a global reconstruction guarantee, a finite-sample efficient estimator, a robustness statement for thermal or interacting leads, or an experimental demonstration. It does not beat all ideal signal-plane benchmarks: the buffer deliberately approximates signal-plane access. Next price loss of the advantage under uncertain memory transfer and finite actuator response, including the distinction between nominal and independently calibrated phase. All four gates remain open.
