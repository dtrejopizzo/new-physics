# Concentration of a held shutter
## Record check
[Screen](bibliography/), [offsets](../phase-2826-clock-offsets/LAW.md), [action](../phase-2788-capture-action/LAW.md), [source](../phase-2824-ray-counts/LAW.md). Reopen 2826-7 by clocking the shutter itself. The previous phase granted an independent soft waveform. The present exterior resource is raw coupling action, distinct from leakage at selected outputs. The quantitative tolerance and ratio were selected after inspection. Exploratory ratios 20 and 30 failed the sufficient matrix tests, with 30 failing a diagonal check. No optimality claim.

## HS2827A · CONDITIONAL · Model
On the same 65-unit clock, a single incident line couples to a blank finite passive bank by a column C satisfying C'+4C=4u. The command is held with changes at least 1.04 apart, covering the 20 GS/s common clock at 10 mK with θ≤.01 by CK2823E. Permit arbitrary offsets, initial value, signed or complex levels and unlimited internal Hermitian routing. Include the scalar fixed port as a special case. No access to scattered fields. Apply transmission .8 before arbitrary joint readout of the retained bank. Keep the 2824 affine source, unknown bias and visibility. Define A=∫inside ||C||² on [0,1] and G the corresponding integral over both guards. Test G=0 and the relaxation G≤.0015. This latter allowance is an explicit additional assumption.

## HS2827B · PROVED · Strict support
For any positive single-pole time constant, zero exterior action forces both exterior command and trajectory to vanish by continuity and the equation. A nonzero held pulse needs at least three changes in [0,1], counting endpoint changes. With just two, one constant nonzero level between them produces a nonzero final value by exponential relaxation. Conversely, at spacing Δ≤1/2, command levels 1 and −exp(−Δ/τ) each for Δ then zero return the port exactly to zero with nonnegative trajectory, starting from rest. Thus the sharp minimum common rate for existence with freely chosen offset is 2/T, over 41.66 GS/s at T<48 ps. This does not guarantee useful contrast.

## HS2827C · NUMERICAL · One change inside
The [certificate](checks/control.py) proves A≤50G. If there is a change at s∈[0,1], each side is uninterrupted for L=1.04. At outward distance t the column is y exp(±4t)+u(1−exp(±4t)), y=C(s), plus on the left, minus on the right, with independent levels. Write H±(x) for its integrated two-coefficient Gram matrix from zero to x. Entries are w,v−w,x−2v+w where v integrates exp(±4t) and w integrates exp(±8t).

Enlarge the interior distances to s+.01 and 1−s+.01. For i=floor(1000(s+.01)) round them further up to (i+1)/1000 and (1020−i)/1000. The test covers all i from 0 through 1019. On each side form 50H±(L)−51H±(rounded distance). Both level diagonals are positive and the two Schur complements in the common y sum to a positive number. Completing squares componentwise therefore bounds even this enlarged action by 50 times the remaining action within the two segments. Those remainders lie in the guards.

The degree-64 positive exponential sum has tail at most twice the next term since the argument never exceeds 8.32. Reciprocal and truncation give errors below 2·10⁻²² also for negative arguments. Gram entry errors are below 10⁻²¹, so subtracting 51·10⁻¹⁸ on both diagonals dominates the matrix error by the row sum bound. The check uses rational arithmetic, including strict positivity tests.

## HS2827D · NUMERICAL · No change inside
At each endpoint, if its adjacent guard is uninterrupted for .1, integrate outward there. The same Gram test at .1 has Schur complement above 1/50, so squared endpoint norm is at most 50G. Otherwise extend the interior hold to the nearby guard tick. The next .5 outward beyond that tick is uninterrupted. Testing there at .5 gives the same bound on the tick value. Between the two selected points the trajectory interpolates the endpoint vectors with convex coefficients by monotonicity of the exponential. Thus A≤50G in this case too.

A check against excessive strengthening uses unit command on [−.10,.94] from rest and zero elsewhere. Full-line action equals 1.04−(1−exp(−4.16))/4>.79 by integration. Exterior action on the full line is below .1·.33²+.62/8 using the opening amplitude and exponential closing tail. Eight times this is below .79. Therefore A>7G even on the finite clock. Homogeneous scaling preserves this ratio.

## HS2827E · PROVED · State transfer including exterior signal
Let K_i,K_g be the field-to-retained contractions restricted to aperture and guards before attenuation. Their squared Hilbert–Schmidt norms are at most A,G because every impulse propagates by a contraction. For the difference Δ between successful endpoint covariances, the interior block has norm below .113 by RC2824C (twice the slope). The guard block has norm at most one. The cross block has norm below .501: at zero temperature write Δ=VYV* for the full pair of columns. Their interior restriction has squared Hilbert–Schmidt norm below .2491 by the [Gram replay](../phase-2824-ray-counts/checks/control.py), and the full synthesis is contractive. At positive temperature equivalently use the two endpoint columns with signs + and −. Their central restrictions each change by at most s_T of RC2824C. The two thermal columns need not be orthogonal. Explicitly the synthesis is vacancy multiplication of orthonormal orbitals divided by √d, so the immediate bound is 1/√d. Use this latter bound, d≥1−288θ³/100, to obtain (.5+2s_T)/√d<.501.

Schwarz for the trace norm on each block gives endpoint covariance trace norm after transmission at most

    D=.8(.113 A+2·.501√(AG)+G).

By CA2788C the same bounds the endpoint state trace distance in every finite bank dimension. The argument retains cross-window coherence.

## HS2827F · NO-GO · Paid risk
Use the CA2788D–E mixture information bound and nuisance path z=−.32x, v=.8. Every informative shot contributes at most .238D even allowing adaptive selection and collective readout. With G≤.0015, A≤50G, [output](experiments/control.txt) gives worst squared risk ≥1/[(π/.35)²+100000·.238D]>.0021134. This excludes .002028031. At G=0 the output is independent of x and minimax risk is exactly .35² by the two endpoints and the zero estimate.

## HS2827G · CONDITIONAL · Boundary
An independently synthesized analog shutter is outside this exclusion. A retained guard norm of 6.5 ppm alone does not imply G≤.0015, since a discarded slot can absorb the guard. The high-action soft gate and the low-action held shutter therefore leave a gap. OPEN — with the shutter and internal commands on the same held clock, can large exterior action be hidden from both retained modes while preserving interior contrast?
