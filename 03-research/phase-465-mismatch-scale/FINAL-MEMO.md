# CLOSED · A critical scale for action mismatch

## Record check

[464-1](../phase-464-unmatched-interface/FINAL-MEMO.md) reopens for waveform convergence and a joint limit. [Search](bibliography/). Priority OPEN. The matrix factor gauge and early-pulse construction were chosen after fixing the scale test. Symbols E and C denote the emission and capture maps of TSP1. All norms labelled HS include every register column.

## MIS1 · PROVED · A determinant deficit controls the extra field directions

Consider the one-rail two-stage Markov cascade with active transfer CE=Λ diagonal, 0<Λ<I. Let X=I−CC*, Y=I−E*E and H=I−Λ. Write δ for excess action above −2 log det H. Then

    δ = tr[H⁻¹ (C−E*)(C−E*)*] + d(X) + d(Y),
    d(X)=tr[Z−I−log Z],     Z=H^(−1/2) X H^(−1/2).

Indeed 2H−X−Y=(C−E*)(C−E*)*, and the determinants give the remaining terms. All terms are nonnegative. In particular ‖C*−E‖²_HS≤δ. Choose the initial reader basis so that the reader survival matrix R=√H √Z. This is possible by right unitary rotation because RR*=X. Then ‖R−√H‖²_HS≤d(X) by H≤I and (√z−1)²≤z−1−log z for z>0, from log t≤t−1. This basis convention costs no state change for an empty reader.

Let U be the full initial-register to outgoing-field block and Π the projector onto the matched radiating graph, the range of [−√H,I]*. Its orthogonal complement has columns [I,√H] vertically stacked and normalized on the right by (I+H)^(−1/2). Before reader scattering those unnormalized columns present field E and initial reader √H. In contrast the stacked pair C*,R* is the adjoint terminal reader isometry, so maps to zero outgoing field. Contraction of the field row gives

    ‖U(I−Π)‖²_HS ≤ ‖E−C*‖²_HS + ‖√H−R*‖²_HS ≤ δ.

The last inequality uses the sum identity, not two separate δ bounds. No commutativity of X and H is required.

## MIS2 · PROVED · Uniform protection below inverse square

Fix finite rank, duration and transfer. Keep the common first-slew, amplitude and generator bounds of OCR2. Take any independent writer covariance between zero and identity, an empty reader, and an independent thermal field at 0≤θ≤Θ with Θ finite. If ν²δ→0 then

    liminf [ν² Δ − C_θ(a)] ≥ 0

uniformly for such families with that common rate. Here Δ is the signed below-edge depletion of THD1, and a is the current envelope intensity.

In the scaled register term restrict the Fourier row to negative output frequencies after carrier shift and multiply by ν. Its HS norm is bounded by ‖U′‖_HS/(2π) via Plancherel, uniformly by the control bounds. Its component perpendicular to Π has norm ≤ν√δ by MIS1. Replacing the whole row by its Π component thus changes the quadratic integral by at most twice the uniform norm bound times ν√δ, since ‖f_θ I−S‖≤1. The projected integral is nonnegative by RTH1 since the writer contribution on that graph is ≤max_j (1−s_j)/(2−s_j)<1/2. The field crossing part of OCR2 used no matching assumption and is bounded below by C_θ(a)−o(1) after scaling. This proves the assertion.

## MIS3 · NO-GO · Exact transfer and uniform waveform convergence do not protect the boundary

Fix any smooth matched envelope pair E₀,C₀ supported in a later subinterval of the same fixed duration, with Λ as above. Reserve an earlier open interval. Select a full writer coordinate v of unit norm (one basis vector) and an empty reader. Let h be a real normalized smooth compact pulse in the earlier interval. For fixed α>0 prescribe

    E_ν=E₀+(α/ν) M_{−ν} h v*,    C=C₀,

where M shifts Fourier frequency as in ESC1. These are envelopes before the common carrier. Then C E_ν=Λ exactly and Y=H−(α²/ν²)vv*>0 eventually. The action deficit is

    δ=−log(1−α² v*H⁻¹v/ν²),    ν²δ → α² v*H⁻¹v.

This follows by factoring H and using the sole nonzero eigenvalue of the rank-one update. The [check](checks/) verifies example brackets and scalar Gram determinants in the [receipt](experiments/scale.txt).

For clarity, implement the emission with no internal Hamiltonian. Given any row e(t) of the emission isometry into the field (a strict contraction here), solve A′=−A^(−*)e*e/2, A(start)=I, b=−A^(−*)e*. Then A*A=I−∫ e*e, and −b*A=e. On the early interval the change in e*e is O(ν⁻²), on the later interval it is zero. The solution differs uniformly from the baseline by O(ν⁻²) by the integral equation and Gronwall on a common bounded inverse set. The coupling converges uniformly at rate O(ν⁻¹), with bounded first derivative by differentiation. The early intensity contains no oscillating phase because the pulse is rank one on its separate support. The total intensity converges in H¹ by the same equations, so C_θ(a_ν)→C_θ(a₀) by domination by the cold form.

The input field kernel subtracted from identity in the emission stage is

    1_{s<t} e(t) [I−∫_start^s e*e]⁻¹ e(s)*,

by inserting the propagator A(t)A(s)⁻¹. Compared with baseline, its early-to-early and late-to-late differences are O(ν⁻²) in HS norm by bounded inverse and disjoint supports. Its early-to-late part is (α/ν) E₀ v (M_{−ν} h)* plus O(ν⁻³). The reader has no early coupling. Thus the cascade's corresponding leading cross part has E₀ v replaced by the fixed reader field map applied to E₀ v. After carrier translation and projection to negative output frequencies the latter column has norm tending to zero. Consequently ν times the restricted kernel difference tends to zero in HS norm. The signed thermal field integral therefore has unchanged scaled limit by Cauchy–Schwarz with absolute thermal weight and THD2's uniform bound for the baseline.

The writer column at output instead has an exact additional component α h/ν after modulation, since the reader acts trivially at that early time. The reader columns are unchanged. The restricted scaled baseline columns tend to zero by THD2. Thus for every fixed θ>0,

    lim [ν² Δ − C_θ(a_ν)] = −α² ∫_{x<0} (1−f_θ(x)) |ĥ(x)|² dx < 0.

The integral is strictly positive by normalization, reality of h and positive temperature. At θ=0 this term vanishes. The correction is to signed depletion and does not imply negative particle counts. The construction works for arbitrarily small positive limiting scaled action slack. It preserves transfer and converges to a fixed code but does not keep the emitted waveform exactly fixed.

## OPEN

An exact waveform constraint, a common second-derivative limit or a strict band filter might remove the early resonance. Determine whether the actual reader can distinguish it through its register alone, or whether independent field monitoring is required.
