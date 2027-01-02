# Complement coherence under unequal orbital losses
## Record check
[GS screen](bibliography/), [disk](../phase-2678-complement-disk/LAW.md), [center floors](../phase-2679-rotation-calibration/LAW.md), [imperfect turns](../phase-2680-lossy-disk/LAW.md), [window determinant](../phase-2681-loss-order/LAW.md). Route 293-1 concerns a different direct risk. Reopen LO2681 with input-selective loss. Priority open.

## OA2682A · CONDITIONAL · Interface
Use CD2678, four positive compact bands with WT=2000, independent fixed gauge-invariant spectator and ideal final counting. Insert independent empty loss ports on the four incident orbitals before windowing, after any source phases. Write T=diag(√η_i) with known axes, unknown transmissions in [0,1], D=det T. No lost shot discarded. Passive measurements can choose arbitrary two orthogonal modes even on the full output line with classical adaptation. Source phase cycling is allowed, arbitrary coherent encoding before loss is excluded. We test that distinction below.

## OA2682B · PROVED · Global contraction
For any complementary two-subsets I,J the input operator |I〉〈J| survives only on the no-loss branch. A traced port pattern has to be a subset of both I and J, whose intersection is empty. The surviving multiplier is the product of all four amplitudes D. As every varying element is complementary,

    ρ_out(v) = ρ_out(0) + D(v₁X+v₂Y)/6

with the last term supported on the two-particle sector. This uses a fixed orbital order and the empty environment, so no surviving lost-particle permutation sign is involved. The trace distance between two outputs is D|v−v'|/2 by the anticommuting involutions. Tensoring the common spectator cannot change the distance: restriction recovers the signal, and any joint effect averaged against the spectator is a signal effect. Thus a single zero transmission erases the entire disk even for unrestricted measurement. For D>0 the full-line paired setting along the difference attains the distance by the parity mean difference. Finite-window signed parity along that direction after source phase rotation attains at least κ times that distance, κ=det(F*L)≥(1−1/25000)². Indeed only the four signal factors vary, giving the determinant of the real signal projection as in LO2681B; no zero-intercept assumption is needed.

## OA2682C · PROVED · Passive optimization
Given passive output modes g,h, let ξ be their projected wedge on the original four orbital coordinates before applying T to the rows. Its norm is at most one. Let ζ=(∧²T)ξ and w=||ζ||². Denote the coincidence slope vector by l. The other three slopes are ±l by fixed marginals. The projected two-particle dyad formula gives

    6 l_j = ⟨ζ,X_j ζ⟩ = D ⟨ξ,X_j ξ⟩,   (X₁,X₂)=(X,Y).

The second equality follows entrywise from complementary support. Taking all unit real combinations yields 6||l||≤min(w,D). Hence total variation is at most D|v−v'|/3, attained on the full line by the X plane of RC2679B with a first-orbital phase aligning the direction. This is exactly two thirds of unrestricted distance for every distinct pair with D>0.

At center the four probabilities dominate w(1,2,2,1)/6 by RC2679B applied in the input dilation with the vacuum ports included in the spectator. This is essential since small probabilities can compensate small slopes. At radius r the trace is at most

    (6||l||)² f(r)/w ≤ D f(r),    f(r)=[1/(1−r)+1/(2+r)]/3.

Indeed shift the four lower floors by ±l·v and use the endpoint argument of RC2679F with |6l·v/w|≤r. For w=0 the slope vanishes. Thus even a passive plane chosen to maximize surviving intensity has center trace ≤D/2. This is an upper bound, not a claimed exact Fisher optimum.

## OA2682D · PROVED · Continuous advantage
For a fixed spectator each signed parity mean is affine with slope magnitude Dκ along the chosen axis by B. At center its Bernoulli Fisher trace is at least D²κ² because its variance is ≤1. For D>0 the slope excludes deterministic center outcomes by positivity on the disk. With two orthogonal source phases the response is injective for a fixed background. The paired trace exceeds every passive trace at center whenever D>1/(2κ²). Unknown offset and finite trials are treated separately.

Restore LD2680 relative turn errors ≤0.01 rad, jitter RMS ≤0.2 rad and standard coordinate error ≤0.01. For b=0.1, use the same 9100 standards and 90900 samples. Suppose only D≥0.9 is supplied. The slope before cycling satisfies 0.98κD≤|a|≤D. LD2680D gives one regularized estimator with floor g=0.9(1−1/25000)²·0.98·0.99995. Use its U bound with the root rounded to 0.029 since 4/9100+0.02²≤0.029². Its worst risk is at most

    U=(4/90900+0.01·0.039²)/g².

For joint minimax risk over this class fix any admissible D=0.9 for the passive lower bound, even granting the exact transmissions. Conditional scores add, and the same radial prior integration as RC2679F gives

    L=4/[2400+100000·0.9·(f(0)+f(0.1))/2].

G checks U<L. This compares worst cases, not every point with the same floor. D is an amplitude product, not a per-orbital transmission.

## OA2682E · NO-GO · Eigenvalues alone
Take transmissions (1,1,t,t), with t=1/10. In the original basis B limits every output measurement to TV t|Δv|/2. Instead let the two unit-transmission eigenmodes be the RC2679B X plane, with the orthogonal complement attenuated by t. In the full line the chosen plane is transmitted unchanged, giving TV |Δv₁|/3 along X. This already refutes any orientation-independent extension of B.

The separation survives windowing. Use the same coefficient vectors for the two counted orbitals with L replacing F. Their signal projections after pulling back the new filter differ from the unchanged unit eigenvectors by at most δ=1/25000 each, since the filter is a contraction and ||F*L−I||≤δ. The projected wedge differs by ≤2δ, so the coincidence slope along X has magnitude ≥(1−4δ)/6 by the unit X eigenvalue. All four word slopes alternate, giving TV ≥(1−4δ)|Δv₁|/3. This exceeds even the aligned unrestricted bound. The same proof applies at t=0. Applying source quarter turns before this filter permits two-coordinate identification at fixed background even when the aligned filter erases everything. This is a changed channel, not optimization over the aligned measurement rows.

## OA2682F · PROVED · Limits of compensation
For 0<D≤1 let S=∧²T, invertible on the pair sector. The output center on that sector is S²/6. Since S X_j S = D X_j, normalizing the varying block by the inverse square root of the center restores v₁X+v₂Y exactly. This does not restore its probability weight. More precisely a heralded passive attenuation of each surviving orbital by amplitude min_i √η_i /√η_j on orbital j, followed by retaining the two-particle sector, returns the original state conditional on survival with probability (min_i η_i)². The product transmission amplitudes are equalized, and sectors with prior loss cannot supply two particles. This calculation assumes ideal access to the four isolated signal modes and a nondemolition number flag, outside the two-counter comparison. Per attempted copy its conditional distance multiplied by that probability is no larger than B's unrestricted distance since (min_i η_i)²≤D.

## OA2682G · NUMERICAL · Controls
[Code](checks/control.py), [output](experiments/control.txt). Check the complement multiplier including singular cases, the comparison at t=0.1 and the finite-risk and Fisher bounds. The analytical proof covers arbitrary passive modes. The finite grid is a sign and normalization control only.
