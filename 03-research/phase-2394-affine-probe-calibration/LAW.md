# Paid calibration of a drifting two-coordinate response
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PP](../phase-2393-protected-probes/LAW.md), [earlier pilots](../phase-2089-local-phase-pilots/README.md). The response here is a real matrix rather than a common phase. Numerical thresholds, disk extension and mismatch radius are post-design.

## AP2394A · CONDITIONAL · What remains trusted
Retain PP's six-electron continuum trial and binary reports. Independently draw nominal analyzer row j=1,2 (angles 0,π/2) and input column l=1,2,3 uniformly each trial. Columns supply known phase vectors e₁,e₂ and unknown x=(cos φ,sin φ). A fresh fair sign r adds zero or π to the selected phase; it is a physical input change, not relabelling the result. Draw PP's independent local settings and coins as before. Let H=4 times the signed product of binary reports as in PP2393C, with no discarded events.

For estimation assume independent fresh trials with arbitrary preassigned time-dependent states and instruments. Given j, the only dependence on l,r is through one application of a phase gate P₀+exp(iψ)P₁ for complementary projections, possibly with reversed angle under a private routing coin. Indeed expanding the gate on a density operator gives two constant diagonal blocks and two off-diagonal blocks with opposite first harmonics. Any subsequent phase-independent channel and bounded score preserve this affine dependence by linearity, as does averaging routing and settings. Hence E[H|j,l,r]=b_tj+r (M_t x_l)_j, x_l=e₁,e₂,x respectively. Unknown axes, losses assigned binary reports and offsets are allowed. Random mixtures of phases give the same formula for any mean vector in the unit disk. This estimates the first circular moment only. Trusted pilot preparation, phase reversal, random sampling and absence of label leakage remain assumptions.

## AP2394B · PROVED · Identification
Let Y be the 2 by 3 mean of the matrices 6rH e_j e_l^T over n trials (column basis here has dimension three). Then E Y=[M,Mx] with M the time average of M_t. Write Y=[A,y]. Full column rank identifies x. Rank one gives the intersection of the input domain with a translate of the kernel; rank zero retains the whole domain. This describes the pooled moments. For constant rank-deficient transfer even the full record can fail: implement a local binary report with mean cos ψ and a constant remote report, independent of settings. Opposite imaginary inputs then have identical full laws in the latter experiment. A rank failure of the pooled score alone does not imply failure of every raw analysis.

## AP2394C · PROVED · Observable confidence region
Each entry summand has absolute value ≤24, second moment 96, centered magnitude ≤28 because the corresponding mean is at most four in modulus. Scalar Bernstein and a union bound give simultaneous entry error ≤u except with probability
    12 exp(−n u²/(192+56u/3)).
Thus σ_min(M)≥σ_min(A)−2u and the disk region
    {w: ||w||≤1, ||Aw−y||≤(2+√2)u+ρ}
covers x even if the averaged signal column has an additional vector error of norm ≤ρ. This allowance requires the pilot columns to remain unchanged. If A is invertible the projected estimate Π_disk(A⁻¹y) lies within ((2+√2)u+ρ)/σ_min(A) of x on the event, by nonexpansiveness. This is joint coverage before any selection by observed rank. At n=16000,u=.31 the exception is below .006. No observed singular value is asserted.

## AP2394D · PROVED · Finite risk
Output the projected estimate when σ_min(A)≥1.5 and zero otherwise. Suppose σ_min(M)≥2.5. With u=.5 the four pilot entries suffice to guarantee the threshold, with failure probability ≤8 exp(−n u²/(192+56u/3)). The residual y−Ax has mean norm ≤ρ and total centered second moment ≤384/n: one trial contributes a single vector of squared norm 576 times the selected squared coefficient from (−x₁,−x₂,1), averaging at most 384. Independence removes cross terms after centering. On inversion use squared loss ≤||y−Ax||²/1.5², and on rejection loss ≤1. Therefore
    risk ≤ (384/n+ρ²)/2.25 + 8 exp(−n/4/(192+28/3)).
At 16000 trials this is below .0107 for exact transfer and .0152 at ρ=.1. The risk hypothesis concerns the true average matrix, separate from C's observable certificate. PP's aligned Φ source realizes diagonal M with both entries above 2.8. Perturbations of operator norm ≤.2 per trial still give σ_min(M)>2.6 by the triangle inequality and diagonal entries above 2.6.

## AP2394E · PROVED · Raw local test
On the same record designate j=l as the matched pilots (probability 1/3). If at least 4500 such trials occur and their average rH exceeds 2.30, reject locality. Under PP's local null with fresh private setting bits, conditional on the independent pilot, sign and row schedule the selected trials still have conditional mean ≤2: the known sign is absorbed into a local output. Width eight and conditional Hoeffding give false alarm ≤exp(−4500·.30²/32)<.000004 even with past memory. This test never inverts A.

For power assume each matched diagonal entry of M_t is at least 2.6. Condition only on the row and column schedule, averaging independent signs to remove b_tj. The matched count has mean 16000/3. Chernoff lower tail at 4500 is at most exp(−(16000/3)(1−13500/16000)²/2). Adding the same Hoeffding tail gives miss below .000004. The local conclusion needs no calibrated axis, but source attribution still requires PP isolation. This tests pilot trials, not Bell violation on the unknown input. All 16000 trials, including on average 32000/3 pilots, cost 96000 electrons. Every pilot contributes to the matrix estimate. No hardware guarantee follows.

## AP2394F · NO-GO · Transfer cannot be certified from pilots alone
Allow a signal-only rotation by ±a before the common instrument, 0≤a≤π/2. Targets at opposite angles ±a with compensating rotations give identical signal inputs and pilots including random flips. Thus all transcripts agree even with a perfect matched Bell violation. The two-point disk risk is at least sin²a by averaging losses around the chord midpoint. In the PP diagonal example M=hI the signal-column discrepancy has norm 2h sin(a/2); the floor is therefore quadratic in small discrepancy (ratio cos²(a/2)/h²), matching D in order. An unrestricted signal offset permits minimax risk one. Such offsets are external to the trusted gate contract.

## AP2394G · NUMERICAL · Scope
[Fractions](checks/control.py) verify design moments, tails and budget. No experimental data or priority certification.
