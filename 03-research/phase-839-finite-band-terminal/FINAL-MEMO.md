# CLOSED · A single finite-band contact with exact memory

## Record check

[838](../phase-838-sea-trine-swap/FINAL-MEMO.md) STS1–3 use coherently extended tunnel profiles. [200](../phase-200-occupied-line-loader/FINAL-MEMO.md) OLL1 and [703](../phase-703-finite-strength-loader/FINAL-MEMO.md) FSL1 use a Markov input. Here the full finite-band kernel enters the terminal inverse. [Search limits](bibliography/). No priority claim.

## FBT1 · PROVED · Exact inverse with all-cut condition

Use energies in W and time in ℏ/W. On the finite energy interval I of positive length let h_t(E)=exp(iEt)/sqrt(2π). At a fixed spatial point this is the interaction-picture vector of a flat tunnel form factor. With m empty degenerate dots the one-body evolution generator (minus i times the interaction Hamiltonian in units W) on dots plus line is

    L(t) = [ 0         b(t) h_t* ]
           [ −h_t b(t)*    0     ].

The column b contains m complex controls at the same contact. The lab free energy is bounded real multiplication on the line and zero on the dots. The lab interaction is i times the displayed skew-adjoint block with h₀ in place of h_t. These are bounded self-adjoint Hamiltonians on the entire space. Finite-band point coupling means a band-projected field at a point, not a delta operator on an unbounded spectrum.

Prescribe a continuously differentiable column R(t) on [a,T] and target line-to-dot terminal block Y(a), where

    Y(t)=∫_t^T R(s) h_s* ds,     D(t)=Y(t)h_t.

There exists a bounded continuous control attaining this target with nonsingular terminal dot block at all cuts iff ||Y(t)||<1 for every cut. In that case use

    F'(t)=D(t) R(t)* F(t)^(−*),    F(T)=I,     b(t)=F(t)^(−1) R(t).

Indeed the right-hand side is locally Lipschitz on invertible matrices. Differentiating gives (FF*+YY*)'=0, since Y'=−R h_t*. Compactness of the interval and the strict inequality bound the inverse and F stays contractive. Continuation therefore reaches a. The row [F,Y] satisfies the backward equation row' = −row L, with terminal row [I,0]. Uniqueness gives the desired propagator. Computing the prescribed waveform backwards uses no future measured data. The forward device is causal. Memory enters through D(t), which integrates the exact kernel ∫_I exp(iE(t−s))dE/(2π).

For necessity any realizing control has terminal row [F₁,Y₁], with Y₁(t)=∫_t^T F₁(s)b(s) h_s* ds. Equality at a forces F₁b=R: the Fourier transform of the compactly supported difference is entire, vanishes almost everywhere on I and thus identically by continuity and analytic uniqueness, then Fourier inversion in L² applies. Therefore Y₁=Y on every cut. Unitarity gives ||Y||≤1 but does not exclude equality. In fact the strict condition is only necessary for an everywhere invertible dot block. For general controls equality at a cut must be treated separately.

## Scope of the criterion

The precise equivalence above is for bounded continuous controls **with nonsingular terminal dot block at all cuts**. For arbitrary bounded continuous controls the proved necessary condition is non-strict and any cut above one is impossible. There is no claim of general impossibility at equality. Under strict contraction the control is unique by the same argument and ODE uniqueness.

## FBT2 · PROVED · Explicit bounds for the filled trine

Set I=[−100,100], fill [−100,0), and use the [836](../phase-836-edge-grating/FINAL-MEMO.md) three positive bins. Let U have the trine columns of STS1, and let A(t) be their row of time amplitudes with Fourier sign minus, A(t)=h_t* U. Set R(t)=sqrt(η)χ(t) A(t)* with η=17/20 and the even cutoff of STS1 on [−28,28]. Plancherel and restriction imply ||Y(t)||≤sqrt(η) on every cut, since synthesis, multiplication by the cut taper and overlap against orthonormal time modes are contractions. Thus ||F inverse||≤1/sqrt(1−η)<3.

For any unit combination of columns the energy support has length three. Cauchy–Schwarz gives ||A||≤sqrt(3/(2π))<0.7 and ||A'||≤3 sqrt(3/(2π)). Hence ||R||<0.7 and ||R'||<2.4. Also ||h_t||=sqrt(100/π)<6. The inverse equations imply

    ||b||<2.1,  ||F'||≤||Y|| ||h_t|| ||b||<12.6,
    ||b'||≤3(||R'||+||F'|| ||b||)<87,
    ∫ ||b||² dt ≤ 3η/(1−η)=17.

The last inequality uses Plancherel on all three columns. Both b and its derivative vanish at the endpoints. The lab one-body peak is below 12.6 W and slew below 522 W²/ℏ. Each instantaneous exchange uses just one normalized dot combination and one line mode, so the same interaction norm bounds hold on fermionic Fock sectors by the two-mode exchange spectrum, also for the derivative. These conservative bounds do not certify that available electronics can implement the waveforms.

## FBT3 · PROVED · Risk including the occupied band

The final dot annihilators are the propagated row applied to the initial CAR modes. This follows from the linear Heisenberg equation for number-conserving quadratic couplings; equivalently finite Slater states propagate by exterior powers of the one-body unitary and their finite dot expectations converge as occupied projections increase strongly to the negative band. Indeed every finite dot occupation product is a determinant of a finite compressed covariance by antisymmetry for each pure extra orbital, then average over the injected mixture. The dots begin empty. Thus with S the filled projector, the final count means are the diagonal of Y(a)(S+ρ(z))Y(a)*. Counts commute, and no independence is required.

Write H=Y(a)U/sqrt(η)=∫χ A* A. As in STS1, ||H−I||≤π²/576<0.018 and H is a positive contraction. The expected total sea counts are ≤3ηπ²/576 by subtracting the uncut time modes before projecting onto S and applying Plancherel. For the same root report as STS1 the signal response differs from η z/2 by at most 2η·0.018 since ||H D H−D||≤2||H−I|| for the diagonal root unitary D. The sea contributes a constant offset. Antipodal subtraction yields least singular value at least η(0.5−0.036)>0.394.

Use STS3's 75000 trusted cardinal references and 25000 unknown electrons, one setting. Keep inversion threshold 0.30, now require entry errors at most 1/25, giving operator error ≤0.08. With m=6250 the same vector residual bound and entry tail give worst expected disk loss

    1/(2m·0.30²) + 8 exp(−3m/625) < 0.0009.

Here exp(30)>10^6 by exp(7)>1000. No nulls or multiple clicks were removed. The negative half remains occupied and coupled throughout loading. The finite upper band is a physical model assumption, not a postselection.

## OPEN

The result replaces extended spatial synthesis within a specified flat finite-band model. It does not demonstrate operation on an unbounded spectrum or on a device with dispersion errors, uncertain transfer function, timing jitter, warm dots or interactions. The response calibration does not price identification of the tunnel waveform itself. Next bound sensitivity to a distorted port and the cost of identifying it. No amplification over coherent signal-span access is claimed.
