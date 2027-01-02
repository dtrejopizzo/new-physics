# Field area and coherence limits for a direct charge gate

## Record check
[Design](DESIGN.md), [screen](bibliography/), [prescribed pulse](../phase-3027-finite-probe/LAW.md), [earlier screened potential](../phase-2400-screened-decoder/LAW.md), [disk prior](../phase-3023-raw-likelihood/LAW.md). Reopen 3027-7 by replacing the arbitrary conditional field by a normalized single-charge kernel. The dimensions, prior radius and bounds were chosen after design. They define a conditional engineering test.

## SF3028A · CONDITIONAL · Geometry
Keep the 3027 stationary signal, free thermal rings, known-channel signal oracle and fixed nuisance across copies. Assume bath quadratic coefficient in [.56,.58] eV nm² and unit energy E₀=2.38·10⁻¹¹ eV. Thus the unit length ℓ lies between 153000 and 157000 nm by taking the square root of coefficient over E₀. The active segment is straight. Ring coordinates outside the segment are either decoupled or satisfy the same straight-line envelope without repeated passes. The periodic boundary is a kinetic idealization. At most six rings, each density ≤.541/ℓ. No conditional field on rail zero. During the first pulse of duration Δ=τℏ/E₀, τ=3·10⁻⁷, allow any time-dependent longitudinal probability distribution of the rail-one electron. Its position is treated as a prescribed density, with no orbital entanglement. Subsequent processing may be arbitrary.

At each instant the field on each ring is a mixture of translates of the kernel below, optionally attenuated pointwise by any factor in [0,1], with transverse distance d≥200 nm, height H≤50 nm above a common grounded plane, and effective Coulomb coefficient g≤.12 eV nm. Assume bounded piecewise continuous time dependence in multiplier norm. These are trial assumptions, not measured device parameters. Reflecting the source at the plane with opposite sign cancels the potential on the plane and preserves the physical source singularity, giving the static homogeneous dielectric kernel

    V(x)=g[(x²+d²)^(-1/2)−(x²+d²+4H²)^(-1/2)].

The bare comparison drops the second term. Neither covers a resonant circuit, a conditional voltage source, or a folded array of repeated passes.

## SF3028B · NO-GO · Area required by the plateau
At the peak of 3027 the .97ℓ plateau alone requires integrated potential at least .97ℓ·2(π−.001)E₀/τ >70 eV nm per line. The image kernel integrates on the full line to g log(1+4H²/d²) by the inverse hyperbolic sine primitive, at most .03 eV nm. Translation and convex averaging preserve this bound. The shortfall exceeds a factor 2300. Even the bare kernel integrates over the plateau to at most 2.4 eV nm. Centering maximizes the integral by monotonicity, and each half needs only [0,d] and nine successive doubling intervals, each contributing at most g. This excludes field matching even without screening. It does not by itself exclude other phase profiles.

## SF3028C · PROVED · Uniform channel comparison
Set c=1 for bare and c=1/8 for screened. The latter follows from 1−(1+y)^(-1/2)≤y/2 with y=4H²/(x²+d²). Thus the squared spatial L² norm is at most π g² c²/d, also for mixtures by Jensen. In the freely evolved thermal purification let W(t) be the sum of all conditional bath potentials in second quantization. Independence and the variance identity in 3027B give

    Var W(t) ≤ Σ Tr(C_j V_j(t)²) ≤ (6·.541/153000) π g² c²/d.

Here uniform density evaluates each trace. Compare the driven state to the free state multiplied by the scalar phase from the integrated free mean of W. The residual norm is the free standard deviation. Sectorwise bounded perturbation and Duhamel, followed by the purification norm limit justified by the finite second moments, bound their distance by √D with

    D=(τ/E₀)² (6·.541/153000) π (.12)² c²/200.

Consequently the modulus s of the signal coherence factor is at least 1−D/2 by expanding squared distance. This keeps the kinetic energy throughout and allows rapid changes of the spatial charge distribution. Deterministic phase is removable by the known-channel oracle. Probe operations after the interaction cannot change the reduced state when restricted to the bath and probe and averaged over outcomes.

## SF3028D · PROVED · Decision boundary independent of the detector
The downstream signal oracle measures the two block-corrected quadratures on 50000 electrons each and undoes the known rotation and attenuation. The sum of coordinate variances is at most 4/(100000 s²). Disk projection cannot increase squared error. For a joint receiver with n independent unknown targets all operations pull back to a POVM on those inputs at fixed nuisance, including adaptive and collective strategies with independent reference states. On the disk of radius a=1/8 the input per-coordinate quantum Fisher information is bounded by 1/(1−a²) by 3026E, additive for the product input. The rescaled radial prior of 3023E has integrated squared score 24/a². Vector integration by parts therefore bounds full-disk minimax risk below by

    4/(24/a² + 2n/(1−a²)).

This applies to the larger disk because the prior is supported inside it. At the center the maximum directional Fisher information per target for any joint strategy relative to the best direct single-axis measurement is at most 1/s² by the same input bound and the binary quadrature measurement. This last statement concerns one direction at a time.

## SF3028E · NUMERICAL · Budget
The [rational check](checks/control.py) and [output](experiments/control.txt) bound oracle risk divided by joint risk. Both experiments spend at most 100000 injected electrons. The first column of ratios retains 22500 reference pairs. The second even allows all pairs as targets with perfect nuisance knowledge.

| Kernel | Coherence above | 27500 targets, ratio below | 50000 targets, ratio below |
|---|---|---|---|
| Ground plane | .994040 | .580995 | 1.043635 |
| Bare | .618606 | 1.500205 | 2.694805 |

These conservative envelopes use the maximum allowed field for the full duration. The screened upper bound below one is a consequence of probe and reference costs relative to an oracle. It does not order experiments with equal target counts or unknown nuisance on both sides.

## SF3028F · NO-GO · Interpretation
The 393-fold guarantee cannot transfer to either direct kernel here, even with a redesigned downstream readout. In the screened case the 3027 split cannot beat the oracle at all. This result does not invalidate the prescribed-drive calculation. It identifies the externally imposed conditional field as a substantive resource. A common unconditional voltage cannot supply the missing difference between rails in this model.

## SF3028G · OPEN · Alternative
A smaller spatial unit changes the thermal spectrum, transit time and kinetic estimates together. Next test whether any rescaled unit at fixed temperature and fixed dimensionless pulse duration can meet both the field area and thermal requirements, accounting for possible loss of the dilute regime. An actively mediated gate needs a separate noise and backaction model.
