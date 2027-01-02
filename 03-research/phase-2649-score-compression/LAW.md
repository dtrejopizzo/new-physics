# Two reported occupations can beat three passive ones
## Record check
[Screen](bibliography/), [SC2648](../phase-2648-sector-ceiling/LAW.md), [SD2647](../phase-2647-sector-design/LAW.md). Reopen 2648-6 using a commuting-score relaxation and physical charge-sector assignments. Priority open.

## CS2649A · CONDITIONAL · Matched inputs
Keep SC2648's three aperture modes including common loss. A scalar parameter t indexes incident density (I+t σ_j)/2 for one chosen Pauli axis j on the two packet span. In particular Y mixes the original Pauli partners with probabilities (1±t)/2. Thus both incident marginal densities stay fixed on the whole Y line by Paper 02. Each repetition uses the same unknown mixture. No label is available. Consider local precision at zero and nearby. A different analyzer may be used for each task.

Grant passive receivers any one-particle unitary on the three modes and simultaneous readout of all three occupations. Permit classical mixtures and adaptive choice across independent shots. Exclude extra modes, collective operations and in-shot feedforward. The other receiver may use independent number-preserving unitaries within the one- and two-particle sectors and reads just the first two occupations. It has a stronger interaction resource. No measurement of total charge or hidden third bit is needed. This is broader than SD2647's single spectator-controlled rotation.

## CS2649B · PROVED · Legal two-bit compression
Use SC2648's unnormalized sector matrices R₁,R₂ (the second conjugated in signed complementary coordinates), derivatives D₁,D₂, scalar endpoint probabilities p₀,p₃ and derivatives d₀,d₃. Choose independent orthonormal bases in the two sectors. Write a_i,b_i for their probability and derivative pairs ordered by increasing trial score eigenvalue (indices 0,1,2). The reported pairs are

    00: (p₀,d₀)+a₁        11: (p₃,d₃)+b₁
    10: a₀+b₀              01: a₂+b₂.

Indeed in sector one map indices 1,0,2 to occupation strings 001,100,010. In sector two map the corresponding physical vectors to 110,101,011. The conjugated representation is undone before mapping. Both maps extend to a single charge-preserving unitary with scalar actions on vacuum and full occupancy. Equivalently arbitrary Hermitian one-particle generators can first be implemented with quadratic terms; any remaining two-particle block can be set by quartic matrix units a_i* a_j* a_l a_k on ordered pairs. These vanish on lower sectors and induce only a scalar on the top one. Taking sector logarithms thus suffices. This is an algebraic construction without a pulse budget.

For each merged pair (p,d) sum d²/p. The lost information in merging two positive pairs is their probability product divided by their probability sum times the squared score difference, by expansion. The replay enumerates all 18 assignments up to exchanging output labels 10 and 01 for fixed trial bases. The lower bound needs only the displayed one.

## CS2649C · PROVED · Global passive converse
In a passive basis the two sector score operators A,B are Hermitian and commute in the common orbital coordinates of SC2648. Conversely simultaneous diagonalization permits arbitrary real marks in the two sectors. For a fixed basis, maximizing 2dx−px² over each mark yields d²/p. Therefore the passive directional supremum equals the scalar contribution d₀²/p₀+d₃²/p₃ plus the supremum over commuting A,B of

    2 tr(D₁ A + D₂ B) − tr(R₁ A² + R₂ B²).

For any anti-Hermitian T, subtract tr(T[A,B]), real and zero on feasible marks, then drop commutation. In the nine real Hermitian coordinates used for each block the quadratic penalty has symmetric matrix H with diagonal blocks tr(R_j {E_a,E_b})/2 and off-diagonal block tr(T[E_a,E_b])/2, the lower block its transpose. Here E_a are the coordinate basis matrices. With linear vector l formed by tr(D_j E_a), if H is positive definite the relaxed supremum is lᵀH⁻¹l by completing the square. No dual exactness assumption is necessary. This bounds all passive bases at once and hence their recorded mixtures and per-copy adaptive averages by conditional score orthogonality. Discarding an occupation cannot improve the bound.

## CS2649D · NUMERICAL · Certified comparison
[Replay](checks/), [output](experiments/control.txt). The input intervals include the entire SC2648 optimizer box. For each axis take the Hermitian trial obtained by rounding the interval SLD midpoints to the internal point grid. Bracket its three eigenvalues by distinct sign changes of det(L−xI), then bisect each interval 55 times. The projector for root x and other roots y,z is (L−yI)(L−zI)/((x−y)(x−z)). Traces against the original interval states and derivatives certify actual performance, without assuming the rounded matrix is the true SLD.

For the converse a regularized Newton iteration proposes T in eight anti-Hermitian directions modulo scalar matrices (two independent diagonal coordinates modulo identity, six off-diagonal). Only the final fixed coefficients, positivity of the quadratic penalty by interval elimination and the upper enclosure for the completed square are needed. Newton convergence and global minimization of the relaxation are not asserted.

| Incident direction | Achieved two-bit Fisher lower | All passive three-bit Fisher upper |
|---|---:|---:|
| X | 0.184592 | 0.184096 |
| Y | 0.178257 | 0.177414 |
| Z | 0.628050 | 0.628359 |

At zero the strict gains exceed 0.26 percent and 0.47 percent for X and Y respectively. On Y the two-bit design retains over 99.7 percent of the directional quantum information by SC2648's upper bound 0.178741. The percentages concern information, not success probability. A simpler family of dual witnesses proportional to the SLD commutator also separates X and Y (see dual rows). The numerical thresholds and directions reported as separated were selected after inspection.

## CS2649E · PROVED · Continuous neighborhoods and calibration
For any fixed event its probability is p+t d with |d|≤p by positivity at ±1. Thus Fisher information along that line is between its central value divided by 1+|t| and by 1−|t|. These bounds are uniform in the choice of basis, even one optimized at each point. D therefore separates X for |t|≤0.001 and Y for |t|≤0.002 by cross multiplication. The conservative intervals need not be maximal.

The result supports estimation: with known central probabilities and derivatives the mean of the observed central scores d/p divided by central Fisher information is unbiased on the whole line and attains inverse information per sample at zero. With a common unknown reference shift, signal at b+δ and standard at b, compare local displacement at δ=0. The nuisance path shifting b by minus half the target change bounds efficient per-trial information by one quarter of the per-setting average. Balanced pairs attain that factor by differencing scores, since nuisance and residual scores are orthogonal. Thus the strict comparisons survive the same local reference price. This presupposes nominal mode knowledge. No finite calibration guarantee for the sector rotations follows.

## CS2649F · OPEN · Third axis and scope
On Z the enclosures overlap. A supplementary relaxation for two reported passive bits uses tr A−tr B=x₀−x₃ and tr A²−tr B²=x₀²−x₃² for scalar marks x₀,x₃ because each middle word occurs once in each sector. The exploratory two rows vary the multiplier of the second identity and eliminate the first by constrained scalar quadratic maximization. They do not settle the ordering. Nor do separate scalar designs establish a common multiparameter advantage, a bound against general passive ancillary modes or a macroscopic experimental effect.
