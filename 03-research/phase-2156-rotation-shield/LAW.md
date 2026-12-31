# Quadratic stability of the four-rail receiver
## Record check
[Design](DESIGN.md), [screen](bibliography/), [circuit](../phase-2155-terminal-tetrahedron/LAW.md), [risk](../phase-2154-shared-offset/LAW.md). No priority claim.

## RS2156A · CONDITIONAL · Interface
Use SO2154A–D, N=40000, independent pairs, stable unknown p in [.47,.53], common offset at most .2 rad, known .98 capture. On double survival replace the last fair coin by a uniform proper signed permutation G of three axes, applied to both corrected qubits and inverted on reports. Quarter turns about coordinate axes generate these rotations by moving z to its destination then matching x. Fuse into the two ideal correction gates. Assume subsequent charge-conserving readout unitary differs in operator norm by at most t from ideal on the six-dimensional two-electron sector. It must be independent of the private frame and corrected inputs. Allow stationary iid mixtures. Counts and frame preparation are ideal. Missing pairs still return zero.

## RS2156B · PROVED · Response
Before averaging, the mean of the four reports 2u and two zero reports is polynomial of degree at most two in v=λs, by expanding the input pair. Averaging G inverse times this polynomial at Gv gives an equivariant polynomial. Half turns kill the constant, force diagonal linear terms and allow only yz in the x quadratic component and cyclic variants. Quarter turns about x reverse yz and preserve x, killing it. Permutations equalize slopes. Thus the mean is γv. With E_u the pulled-back logical effects and J_u=u·(σ⊗I+I⊗σ), tracing the linear coefficient and dividing by three gives

    γ = sum_u Tr(E_u J_u)/6.

Indeed input derivatives at zero are the corresponding Pauli sums divided by four. Averaging preserves the trace.

## RS2156C · PROVED · Stationarity at the optimum
Each J_u has eigenvalues 2,0,0,−2 with top vector |uu>. Hence J_u ≤ 2 P_triplet and completeness gives γ≤1. Each E_u is the outer product of one row restricted to the logical input. Its distance in row norm from the ideal row supported on |uu> is ≤t. Thus Tr E_u(2I−J_u)≤4t². The double A row has squared norm at most one and the double B row at most t² since ideally zero. The four remaining traces sum to at least 3−t². Together

    1−3t² ≤ γ ≤ 1.

This argument allows coherent leakage into either double occupation.

## RS2156D · PROVED · Second moment and storage
The averaged pair density has eigenvalue (1−|v|²)/4 on the singlet and (1+|v|²/3)/4 on the triplet. Indeed the averaged vector vanishes and the second tensor is isotropic by signed permutations, with sum of Pauli products equal to twice swap minus identity by direct action on the four words. The double A row has squared logical norm at least 1−t² since its component outside the logical space has norm ≤t. Hence E|W|² ≤ 4−(1−t²)(1−|v|²) ≤ 3+|v|²+t².

Assume a depolarizing generator κ(time)(Tr(ρ)I/6−ρ) throughout storage and readout on the pair sector. In the interaction picture this generator is unchanged, so the final state is the coherent output weighted by exp(−∫κ) plus the complementary weight on I/6. The latter has zero mean and second moment 8/3. If ∫κ≤z then the response retains at least 1−z. This is a specified noise model, not a general coherence-time conversion.

## RS2156E · PROVED · Joint risk
Write a=(1+2r)/3, r=e/(2−e), q=.99e, e=.98. For z≤1 and 3t²≤1 set

    l=(a−r d²/3)(1−z)(1−3t²), c=(a+l)/2.

SO2154C and the response bound put the unknown slope in [l,a]. Use the projected sample mean of W/(cq²) including zeros. Independence and the raw second moment bound imply N times worst squared risk at most

    2(3+a²R²+t²)/(c²q²) + N R² (a−c)²/c².

Compare with SO2154B at b=.03. No calibration of the actual slope enters. Additional adversarial variation from SO2154E is not included.

## RS2156F · CONDITIONAL · Pulse implementation
For two density phases each with integrated angular error at most h, operator error ≤2h by telescoping since |exp(ix)−1|≤|x|. With TT2155F nominal triangular controls allow proportional amplitude errors h/π and the same fractional headroom on rate and slew. For example 14 ns of nominal gate time plus 6 ns overhead permits z=.01 if the pair spends at most 20 ns exposed at κ≤1/2000 per ns. This assumes ideal preceding single-particle storage and no other faults. Neither the rate nor the overhead is measured.

## RS2156G · NUMERICAL · Finite comparison
[Exact rationals](checks/control.py), [output](experiments/control.txt). Columns give h in milliradians per density phase, 1000z and floored savings in ppm. At h=.03 and z=.01 the normalized risk upper bound is at least 11.3631 percent below the reference lower bound uniformly over nearby p. This is a guaranteed comparison of risks, not measured efficiency.

## RS2156H · PROVED · Frame dependence
Allow a frame-aware coherent error just after rotation applying G R_z(α) G inverse to both qubits. Its norm distance from identity on the logical space is at most |α| by the pair eigenphases, and it can act trivially on the two double occupations by orbital SU(2) rotations. The ideal averaged response then becomes R_z(α)v, with transverse error |v_x sin α| for v along x. Thus a uniform quadratic vector guarantee fails for arbitrary frame-dependent errors. Next quantify single-electron storage and errors correlated with the correction controls. Hardware feasibility remains open.
