# CLOSED · Thermal memories, finite extraction and a four-bit score

## Record check

[703-1](../phase-703-finite-strength-loader/FINAL-MEMO.md) permits thermal initialization and timed readout. [Search limits](bibliography/README.md). The orthogonal bin weights, tolerances and rate choices were selected during analysis. [Exact checker](checks/thermal.py) adapts the phase 700 alignment test. [Receipt](experiments/thermal.txt). The time scales below are model ratios, not measured device parameters.

## TMR1 · CONDITIONAL · Fresh thermal reset up to a controlled error

Keep FSL1–4 with two initially independent banks of 24 modes, but replace the vacuum target by a gauge-invariant quasifree product of occupation f≤.001 per mode. A thermal model f=1/(1+exp(Δ/kT)) satisfies this for Δ≥7kT. This assumption concerns memory preparation only. Incident leads remain at zero temperature.

Model reset by independent passive rotations into fresh bath modes of occupation f, with residual amplitude exp(−ΓT_reset/2) and ΓT_reset≥40. Compared with a full swap each mode pair has rotation angle error arcsin(exp(−ΓT_reset/2))≤2 exp(−20). The Fock rotation is identity on vacuum and double occupation and a planar rotation on single occupation, so its operator distance is bounded by the angle. Telescoping 48 factors bounds trace distance of output states by 96 exp(−20)<10⁻⁶, even for entangled starting memories: expand the density conjugations, take half trace norm and trace out the discarded bath. The full swap gives the fresh target. This uniform bound applies given every classical history with fresh baths and fresh input. Write r=10⁻⁶. No assumption about Gaussianity of the residual error is required.

After ideal balanced mixing suppose each occupied mode empties independently into a counted drain at rate κ or an uncounted drain at rate ℓ, with no refill. During T_read=5/κ the per-particle report probability is q=κ(1−exp(−(κ+ℓ)T_read))/(κ+ℓ)≥.98 for 0≤ℓ≤.01κ, by integrating the first jump density. Each of four cells also has independent Poisson dark rate ≤.0001κ, hence dark probability p≤.001. Require equal q and p for the two signs in each cell pair. The usual time here is the readout duration after loading. Reset and extraction are separate steps. Mixing and isolation errors are outside the model.

## TMR2 · PROVED · Exact cancellation and its limitation

First use the target reset. For a given bin s let C_s be the 12 by 12 compression of the average of the two loaded background covariances. The backgrounds are rail diagonal, so each sign after balanced mixing has the same C_s. With the inserted packet let v_{s,±} be its loaded sign components. The covariance of that output cell is C_s+v_{s,±} v_{s,±}*. By the Bernoulli eigenmode expansion of FRSQ1 the no-click probability is

    (1−p) det(I−q C_s−q v_{s,±} v_{s,±}*).

Indeed conditional on the cell occupation count n the no-click probability is (1−p)(1−q)^n. Rank-one determinant expansion yields the exact expected difference of threshold bits

    (1−p)q [ v_{s,+}* J_s v_{s,+} − v_{s,−}* J_s v_{s,−} ],
    J_s = adj(I−q C_s).

Thus the background-only contribution cancels, while its action on packet response remains. Neither independence of the two sign counts nor an additive classical noise approximation is needed. Equal efficiencies matter. Even an empty input with unequal dark probabilities gives their signed difference. Four bits alone cannot infer the absolute single-particle gain without assumptions: in a one-mode single-sign subexperiment with no dark counts and packet probability a the bit law depends only on qa. Different admissible pairs with equal product coincide.

## TMR3 · PROVED · Scalar normalization under mode-dependent loading

Use η=.90, operator error e=.0001 and t=(.00759+7e)² as in FSL4. Let A₀=sqrt(η)T be the nominal one-rail loading map and A_i the actual maps. The initial memory contribution on rail i is f(I−A_i A_i*) by unitarity. Define C₀s as the bin compression of f(I−A₀ A₀*). In each bin

    ||C_s−C₀s||₁ ≤ t+24ef.

Indeed the positive sea contribution is bounded by its total trace t. The thermal matrix difference has norm ≤2ef by contraction on each rail, hence trace norm ≤24ef on twelve modes after averaging. No commutation with the bin is needed.

Set D_s=det(I−q C₀s)≥1−12f and m=(1+1/(1−f))/2. The eigenvalues of adj(I−q C₀s)/(D_s m) are within f/(2−f) of one by diagonalization. For positive contractions X,Y the absolute determinant difference is at most ||X−Y||₁ by integrating the determinant derivative on their segment, whose adjugates have norm at most one. Applying this fact to the compression orthogonal to each unit vector bounds the adjugate difference in operator norm by the same trace norm: the corresponding quadratic form is that complementary determinant. Consequently

    ||J_s/(D_s m)−I|| ≤ a = f/(2−f)+(t+24ef)/(1−12f).

Correct the bit difference by the scalar 1/[η(1−p)q D_s m] per bin. Assume implemented scalars within relative c=.00005 of these true values, fixed before each draw or calibrated uniformly per setting. This is a stringent external calibration requirement. Then residual operator distortion is ≤d=a+c(1+a), and the scalar is ≤G=(1+c)/[η×.98×.999×(1−12f)]. Summing over bin and sign uses total packet squared norm ≤η+2e. The resulting normalized mean distortion is at most (η+2e)d/η before the bin vector norm. There is no further multiplicity bias term since TMR2 treats thresholding exactly.

## TMR4 · CONDITIONAL · Risk and costs

Change the bin vectors to y_s=(1,s) with s=±1. In the FRSQ4 vertex test replace .75 by 1 throughout the matrix formula. The 48 rational tests give alignment μ=1/4: the matrices at both ends of each bin and sine ratio are combined at the three mass vertices, subtracting μI and checking both diagonals and determinant. The conditional alignment remains valid by convexity. This gain in the bound comes from a scoring change, not thermal assistance.

The vectors are orthogonal with norm sqrt(2). Each signed bit difference has square bounded by the number of reported clicks in its pair. With the target reset, expected total clicks are ≤η+2e+t+48f+4p by the packet norm, sea trace, thermal trace and dark events. For arbitrary reset error use the sum of squared differences directly: it lies in [0,2], adding at most 2r to its expectation. Before interpolation the corrected vector norm is ≤2G, so the mean changes by ≤4Gr in trace distance r, conservatively adding 4Gr inside the normalized tolerance. With W=40/31, C=.801×15/(4×.19996)+3×.801²+.801³ and δ=4/(7×4^7), take

    ε=.000048+2δ+1.415 C/32³+.0001415+[2e+(η+2e)d]/η+4Gr,
    B²=2(3/32768+W ε)²,
    V=2(WG)²(η+2e+t+48f+4p+2r).

These use the FSL4 pre-threshold waveform, projection and packet error bounds with the new vector norm. In the same projected update use step 1/[μ(n+1)]. FSL4's induction at β=.18 gives

    4[V/((1−β)μ²×50001)+B²/(β(2−β)μ²)] < .008964.

The resulting energy-shift RMS is below .095 ℏ/L for 50000 signal and 50000 reference emissions. The high capture, bounded band, stable affine drift and lock box assumptions persist. A serial schedule adds 40/Γ for reset and 5/κ for readout per injection at the specified design point, besides loading, mixing, computation and switching. This gives no throughput without measured rates. Independent calibration of the normalizers is not included in those emissions.

## OPEN

Remove or price the 50 ppm scalar calibration requirement. Test signed common-gain uncertainty separately from sign imbalance. Thermal leads, loading while resetting and non-Markov feedback remain outside this certificate.
