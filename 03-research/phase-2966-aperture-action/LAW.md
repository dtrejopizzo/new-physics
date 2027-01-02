# Spectral price of simultaneous causal loading
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AC2965](../phase-2965-aperture-cost/LAW.md), [FC1287B](../phase-1287-fixed-source-criterion/FINAL-MEMO.md), [CP2770](../phase-2770-coupling-price/LAW.md), [CA2788](../phase-2788-capture-action/LAW.md). Reopen 2965-7. The inverse loader and determinant identity are prior internal results. The comparison here optimizes the packet plane jointly with the bank under one rate integral.

## AA2966A · CONDITIONAL · Single-line contract
Use AC2965A in a carrier-rotating frame. Write W=BT, time s in [0,1], and R for restriction from the centered spectral band to the aperture in normalized time. Its squared singular values are λ_j(W) in descending order. Use a finite initially empty passive Markov bank with coupling column H(s) and drift −HH*/2−iD for integrable Hermitian D. The bank is read only at the end. Scattered fields and the aperture complement are unavailable. Allow a fixed final orthonormal selection of four bank coordinates. The loading requirement is √u times identity between four freely chosen orthonormal incident modes and those four outputs. All other inputs are vacuum. Thus u is the net intensity entering the downstream splitter in DA2964, without any second charge for aperture loss. The dimensionless action is A=∫‖H‖² ds, not energy in joules. Control of the final splitter and access to its drains remain separate assumptions.

## AA2966B · PROVED · Sharp action
For 0<u<λ₄ the infimum is

    A_min(W,u) = Σ_{j=1}^4 −log(1−u/λ_j(W)).

Let V(s) propagate the initial bank at s to time one. Then V'=V(HH*/2+iD) and V(1)=I. The terminal field map S has kernel VH. Integrating (VV*)'=VHH*V* gives I−SS*=V(0)V(0)*. The determinant is exp(−A) by the logarithmic derivative, so SS*<I. Compressing to four outputs K cannot increase the ordered eigenvalues of SS* by min-max.

For the chosen incident isometry U put F=RU, G=F*F. Since KF=√u I, F has full rank. Orthogonal projection onto its range gives KK*≥KFG⁻¹F*K*=uG⁻¹. Eigenvalues of G in decreasing order are at most λ_j by min-max. Applying the increasing function −log(1−x) to the ordered eigenvalues and summing yields the claimed lower bound and excludes u≥λ₄ at finite action. This reasoning does not require commuting matrices.

Choose the first four concentration modes and K=√u G⁻¹F*. Then KK*=uG⁻¹. Part C realizes it with exactly four levels. Smooth spectra supported in the open band approximate that plane with arbitrarily small action change by continuity at strict slack. This is an infimum also under finite but unspecified peak and slew with switched endpoints by D's taper taken arbitrarily narrow. It is not the optimum for independently fixed peak and slew caps.

## AA2966C · PROVED · Causal realization
Write k(s) for the four-component column kernel of K, so Kf=∫k(s)f(s)ds. Put P(s)=I−∫_s^1 kk* and solve V'=kk*P⁻¹V/2 backwards from I. P≥I−KK*>0. By differentiating, VV* and P solve the same linear matrix equation with terminal identity. Hence H=V⁻¹k gives V'=VHH*/2 and precisely the desired kernel without internal detuning. In particular

    ‖H‖²=k*P⁻¹k,    H'=V⁻¹k'−H‖H‖²/2.

The passive input-output dilation preserves the fermionic mode relations by the isometric row identity in B, with a vacuum initial bank. Since KU after restriction equals √u I, the selected input contribution plus orthogonal vacuum noise realizes equal attenuation even on correlated occupations. No storage of an incoming waveform before this operation is assumed.

## AA2966D · PROVED · Explicit switched design
Take W=6, u=.985. Choose four incident packets whose restriction to the central fraction 59/60 of the window has Gram strictly above L I, L=.99. This is possible by E at W=5.9 and persists for sufficiently close smooth spectral approximants. Let m be one there, zero at both aperture ends, linear on the two ramps of length 1/120. With F now the full restriction define G_m=F* m F and K=√u G_m⁻¹ F* m. Then KF=√u I, G_m≥LI and KK*≤uG_m⁻¹ since m²≤m. Thus P≥(1−u/L)I.

For normalized band width W, the row of packet values at any time has norm ≤√W by Bessel applied to the Fourier evaluation vector. The derivative row has norm ≤πW√W by the same argument on the centered band. Consequently

    ‖H‖² ≤ M = uW/[L(L−u)],
    ‖H'‖ ≤ √M (120+πW+M/2) almost everywhere.

The coupling extends by zero as a Lipschitz function. Physical peak rate is at most M/T and physical envelope slew at most the second bound divided by T^(3/2). Carrier rotation is not charged. The integrated action is ≤−4 log(1−u/L) by B. Bounds are sufficient and deliberately conservative.

## AA2966E · NUMERICAL · Spectral and control certificate
[Rational replay](checks/control.py), [output](experiments/control.txt) reuse AC2965D's continuum error 10⁻⁹ and exact parity-block inertia with outward threshold shifts. They give λ₄(5.9)>.990, .994<λ₄(6)<.995 and λ₃(6)>.999. For v=1/64, r=1/2 and complete downstream access, use the AC2965 root u₀ for half of ideal central information. At W=6,

    17 < A_min(6,u₀) < 17.5.

For the lower comparison bound the first three eigenvalues above by one and the fourth by .995. For the upper use .999 and .994 as lower bounds. Compare exponentials using positive Taylor sums and a geometric bound on the remaining tail. D exceeds u₀ with action <21.2, peak rate <1200/T and envelope slew <26000/T^(3/2). No device performance is inferred.

## AA2966F · NO-GO · Ideal endpoint
As W decreases to the ideal threshold from above, the fourth logarithm diverges by AC2965C. No fixed finite action reaches that endpoint. For zero-ended physical coupling with rate cap Γ and derivative norm cap S, the action is at most min(ΓT,S²T³/12) by integrating the squared distance to the nearer endpoint times S². Thus at W=6 the two necessary inequalities are ΓT>17 and S²T³>204. The large gap to D's sufficient peak and slew bounds precludes calling either necessary value a device specification.

## AA2966G · OPEN · Remaining optimization
The action alone is now sharp in this contract. Simultaneous hard caps may favor nonprolate input planes or kernels outside the minimum-norm inverse. Determine a joint cap frontier with certified upper and lower bounds, retaining a finite rise time. The model still assumes vacuum loss ports, no internal decoherence and no cost for the downstream rail analysis. Independent priority review remains open.
