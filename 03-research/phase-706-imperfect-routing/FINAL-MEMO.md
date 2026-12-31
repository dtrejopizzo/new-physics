# CLOSED · Phase-cycled unbalanced mixing with imperfect scrambling

## Record check

[705-1](../phase-705-blind-port-lock/FINAL-MEMO.md) permits imperfect routing. [Search limits](bibliography/README.md). The revised bin weight, margins and tolerances were selected after exploratory curvature comparisons. [Rational checker](checks/route.py) adapts 705 with [receipt](experiments/route.txt). No priority or hardware claim.

## IPR1 · CONDITIONAL · Replace the output swap by a phase cycle

Keep the preparation, two streams, thermal reset, loader, independent choice of physical ramps and four physical ports of 705. In each bin mix the two 12-mode rails with the same real rotation on each corresponding mode pair. Use rows (cos θ,sin θ) and (−sin θ,cos θ) with |θ−π/4|≤.10 radians. The nominal quadrature phase is included upstream. Multiply the second input by σ exp(iξ_σ) with a fresh fair sign σ after loading. Multiply the observed port difference by σ in software. The sign can be shared across bins. Require |ξ_σ|≤.0001 radians after absorbing any time-independent common phase shared across bins and streams into the reference intercept. Both effective lock parameters must remain inside the original box. The mixer angle may vary predictably between shots and bins but is fixed before the physical ramp and sign draws.

Let a,b denote the packet vectors in a bin before the mixer. The background has no cross-rail block, so neither physical port's background covariance depends on σ. Its two diagonal blocks need not be equal. The same is true of the two packet self terms. Hold all detector and scrambling parameters fixed across the two potential sign choices, including any dependence on the scramble label. The threshold determinant of BPL1 then cancels these terms when signed and averaged, separately in each physical port. If J₁,J₂ include the respective dark survival factors and are written in input mode coordinates after undoing the scramble, the resulting mean is

    2 sin(2θ) Re [ z a* ((J₁+J₂)/2) b ],    z=(exp(iξ_+)+exp(iξ_−))/2.

This follows by expanding the two packet quadratics. The opposite sign of the second port cross term compensates subtraction. Thus the imbalance changes the gain by sin(2θ)≥1−.2²/2=.98, with no first-order additive background. Also |z|≤1 and |z−1|≤.0001. This requires no claim that a phase cycle exactly swaps noisy ports.

## IPR2 · PROVED · Stability of the randomized readout

In each port allow the actual unitary for label j to be within .01 in operator norm of V U_j W, where U_j is the 705 shift and phase unitary, and V,W are arbitrary unitary offsets fixed over labels. This permits coherent label-dependent errors. The port effect Q and dark rate must remain independent of the scramble draw. Center Q at .99 I. The conjugation difference has norm at most 2×.01×.01=.0002 by expanding the two unitary factors. Ideal averaging including V,W still gives tr(Q) I/12. Only the small nonscalar part of Q enters this cost.

For either port the nominal thermal covariance is C₀ of 705 because both incoming rail blocks are identical at nominal loading. The actual block is a convex combination of the two rail backgrounds with weights cos² θ and sin² θ in either order. Each has trace-norm error at most t+24ef by TMR3's per-rail estimate. Thus BPL2's adjugate perturbation bound still holds. Apply its matrix sandwich to the actual unitaries before averaging. The additional error in the midpoint is at most .0002 since the midpoint coefficient and dark survival are at most one. With the same allowed center variation .0001 across commands, the error in the effective cross operator relative to the predictable scalar sin(2θ)g_s is bounded by

    d = [(1+12f(1−.98))/(1−f)−1]/2 + t+24ef + .0001 + .0002 + .0001.

Here e=.0001, f≤.001 and t=(.00759+7e)². The final term accounts for the phase cycle. The scalar lies in [.947,1] by BPL2. In any bin the cross error is at most d times the sum of squared packet norms since 2||a|| ||b||≤||a||²+||b||². Summing over bins costs at most (.90+2e)d before loading normalization.

A sufficient implementation condition for the scramble tolerance is an integrated operator norm of Hamiltonian mismatch at most .01 in units of ℏ, by the unitary variation-of-constants formula. For example a shift by j can be generated in the discrete Fourier basis by phases 2πjk/12 with the appropriate sign and a diagonal phase ramp in the original basis by the stated phases of BPL1. Taking principal arguments bounds each generator action by π. With arbitrary dense Hermitian control of norm ≤ℏΩ, two ideal stages suffice in 2π/Ω for Ω>0. This construction takes V=W=I. It excludes leakage, finite switching transients and decoherence unless already covered by the hypotheses.

## IPR3 · PROVED · Revised second moment and convergence

Use y_s=(1,7s/5) for s=±1. With R=7/5 the normalized ideal alignment matrix per bin has entries k, k s(R+u)/2, k R u (upper triangle), where u is absolute normalized time in [.5,1] and k in [.947×5/6,1] includes gain and sine ratio. Separate affinity and the two-bin mass triangle of FRSQ4 reduce the lower bound to 48 vertex matrices. Both principal diagonals and the determinant remain nonnegative after subtracting μI for μ=.330. The step uses this μ. The weight change was selected to improve alignment, not inferred from observed data.

The two score vectors are no longer orthogonal. Bound score norm by sqrt(1+R²) times total clicked cells before interpolation and normalization. In the target reset state the total particle count before detection has the Bernoulli sum law of phase 701. Its largest occupation is ≤η+2e+f by the bound on the signal loading contraction applied to the entire field covariance and the added memory covariance ≤fI. Remaining occupation sum is ≤t+48f by rank-one interlacing, or by testing the leading eigenvalue on the inserted packet. Vacuum attenuation cannot increase total count. Add at most four independent dark indicators with means ≤p=.001. With h=t+48f+4p, the resulting count has second moment at most η+2e+f+3h+h² by separating the leading Bernoulli and bounding the remaining second moment by h+h². The measured click count is capped at four, so reset trace distance r=10⁻⁶ adds at most 16r to this bound. Its effect on the mean is at most 4r times the single-vector norm before normalization: the difference of any two signed scores is a sum of two bin vectors with coefficients of modulus ≤2.

Take η=.90, W_max=40/31, β=.18, C₃=.801×15/(4×.19996)+3×.801²+.801³. Using the unchanged waveform and reference projection errors of BPL3 gives

    ε=.000048+8/(7×4^7)+1.415 C₃/32³+.0001415+[2e+(η+2e)d+4r]/η,
    B²=(1+R²)(3/32768+W_max ε)²,
    V=(1+R²)(W_max/η)²(η+2e+f+3h+h²+16r).

The FSL4 projected recursion thus bounds joint normalized mean square error by 4[V/((1−β)μ²×50001)+B²/(β(2−β)μ²)] below .008969. Hence energy-shift RMS is below .095 ℏ/L under IPR1–2 and the inherited assumptions with 50000 injections per stream. These are sufficient tolerances, without a minimum-control or hardware claim.

## IPR4 · NO-GO · A differential phase is not self-calibrated

In the ideal two-bin rail analyzer a constant relative phase on signal shots alone is exactly equivalent to changing the signal intercept by that phase (up to sign convention). This remains true for the rank-one loaded field because the undriven and driven maps act separately, and a rail-global phase preserves the rail-diagonal background. Opposite offsets ±a paired with opposite compensating intercepts therefore agree at every adaptive history while the reference is unchanged. The larger of their squared intercept risks is at least a² by averaging the two squared distances. This is an intercept obstruction only. A common offset stable across streams cancels by subtraction within the lock box.

## OPEN

Quantify phase drift between interleaved signal and reference shots and sensitivity to sign-dependent routing loss. Dense controls and calibrated thermal and switching envelopes still require physical verification.
