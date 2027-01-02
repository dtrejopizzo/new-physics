# Three compatible occupations in one passive setting
## Record check
[Sources](bibliography/), [complement disk](../phase-2678-complement-disk/LAW.md), [aligned losses](../phase-2682-orbital-attenuation/LAW.md), [one-body contrast](../phase-2658-passive-contrast/LAW.md). Change the one-body packet model of 2658 to constant one-body data. Reopen 2678 with a third counter. No priority claim.

## PT2688A · CONDITIONAL · Task
Take OA2682's four positive-frequency orbitals, WT=2000 and fixed aligned losses D≥D₀>0. Estimate the two real coordinates v in |v|≤b=0.1 using repeated independent copies. The unknown signal is never rotated or mixed with a reference. One fixed setting counts orthogonal modes of the bounded window, with coherent buffering inside that window only. The spectator is independent and gauge invariant. Calibration uses separate known states of the same complement family and is charged. The upper bound allows affine drift of the measured offset within each four-trial group, common to all labels in the group, with fixed gain. This includes a fixed unknown background. No arbitrary time-varying interaction or detector gain is assumed.

## PT2688B · PROVED · Necessity
One occupation has constant law by the one-body data. Two occupations have fixed marginals and one affine coincidence, hence at most one real slope even with a known spectator and no drift. A diameter perpendicular to it has identical endpoint laws for every repetition and every separate calibration trial. Averaging squared distances to opposite endpoints forces worst risk ≥b², attained by zero. This argument requires fixed rows and forbids source cycling on unknown copies.

## PT2688C · PROVED · Exact aperture embedding
Write F for the incident isometry, Q for window restriction as a projection, G=F*QF and c=1−1/25000. By CD2678D, G≥cI. Put B=√c QF G^{-1}. Then F*B=√c I and B*B=cG^{-1}≤I. Choose an isometry U of four columns inside the window perpendicular to QF, possible by infinite dimension. The aperture isometry L=B+U(I−cG^{-1})^{1/2} satisfies F*L=√c I. Padding carries actual spectator noise, not assumed vacuum. Only the four incident factors can vary in a coincidence; terms with fewer incident factors have fixed expectation. Thus all ideal pair slopes are multiplied by c²D exactly.

## PT2688D · PROVED · Three slopes
Set ω=exp(2πi/3). Multiply the columns of the following real rows by (1,1,ω,ω²), divide by two and use the resulting coefficients as vectors in L:

    1  1  1  1
    1 −1  1 −1
    1  1 −1 −1

They are orthonormal. For each ordered-by-index pair form its normalized wedge ξ (components are the two-row minors). Identify a planar slope with a complex number. The ideal coincidence slope times six is

    s=⟨ξ,Xξ⟩+i⟨ξ,Yξ⟩=2 Σ_j ε_j ξ_{1j} conjugate(ξ_{kl}),

where j=2,3,4, k<l are complementary indices and ε=(−1,1,−1). Indeed X maps 1j to the signed complement by CAR, and XY=i(1−2n₁) gives the orientation. The three values of 2s in pair order 12,13,23 are −1+ω, −1−2ω, 2+ω. Thus Σs=0 and Σ ssᵀ=(9/8)I in real coordinates (norm squared 3/4, pairwise dot −3/8).

For occupation bits n define T=(8/9)Σ s_ij n_i n_j. It vanishes except on exactly two clicks, so ||T||²≤16/27. Its mean is offset + h v, h=c²D/6. Consequently three counters suffice and two fail. This recovers the disk density through its known affine parametrization. The settings do not measure individual canonical values.

## PT2688E · PROVED · Calibrated fibres and rate
Use n trials in repeated groups (signal,center,center,signal), and m trials in groups (+e₁,−e₁,−e₁,+e₁), both multiples of four. Weight each group +−−+, which kills both offset moments. Twice the signed signal average Y estimates hv. The signed reference average of the first component estimates h. Hence equal calibrated laws imply equal h and v. Clip the gain estimate to [h₀,c²/6], h₀=c²D₀/6, and project the ratio onto the disk. Independent centering of signal noise and contraction under clipping give risk at most

    (16/27)(4/n + b²/m)/h₀².

This is an order bound, not the sharp risk constant. For a matching lower order take the fixed lossless, drift-free submodel. DH2683C and HP2684B give risk ≥4/[(m+n)/(1−b²)+2400] even with separate oracle measurements, hence squared risk Θ(1/N) at fixed positive allocations. For a fixed known background the single-setting Fisher matrix is also nonsingular at each interior point: for unit direction d, the derivative of E[d·T] is h, so score Cauchy–Schwarz gives dᵀI d≥27h²/16. A zero-probability affine word is identically absent in the interior.

## PT2688F · NUMERICAL · Control
[Exact code](checks/control.py), [output](experiments/control.txt). Verify minors in Z[ω], all word norms and drift moments. Scope excludes arbitrary packets, unknown phase orientation of the standards, and control bandwidth.
