# CLOSED · A count threshold under coherent pooling

## Record check
[Design](DESIGN.md) and [screen](bibliography/). Reopen [1812](../phase-1812-passive-emulator/) with copy mixing and a coherent disk instead of a charge mixture. Compare [920](../phase-920-uncapped-parity-tomography/) for single-copy moment obstructions. The general equivalence and calibration bound are post-design extensions. Priority OPEN.

## CT1813A · PROVED · Operational equivalence
On a separable accessible one-particle space take gauge-invariant CAR states. Allow any finite number of independent copies, independent common auxiliary state, passive unitaries and at most k binary mode occupations **total per batch**. The family of all such laws agrees for two inputs iff their normal ordered moments through body order k agree. This includes number-preserving non-Gaussian inputs with no particle cap.

Indeed expand each word of clicks and vacancies in occupation products. Pull back the orthogonal counted modes and normal order by CAR. Each term has at most k creators and k annihilators. Group factors by copy with the fermionic permutation sign. Gauge invariance kills unbalanced terms in each signal copy, and the rest factor into the specified moments and common auxiliary moments. Finite sums suffice by norm continuity of smeared fields. Conversely, single-copy all-click probabilities give diagonal wedge forms on arbitrary j-tuples for j≤k by orthogonalization and multiplication by the Gram determinant (dependent tuples give zero). Substitute arbitrary finite linear combinations for each vector independently. The polynomial in coefficients and conjugates determines every mixed matrix element by coefficient extraction, since the change from real and imaginary parts to formal complex variables and conjugates is invertible. Thus coherent pooling does not refine this equivalence. This is informational equivalence across settings, not simultaneous tomography in one shot.

## CT1813B · PROVED · Exact disk diameter
Let A and B be ordered m-electron determinants on disjoint orthogonal orbital lists, m≥2. In that basis take diagonal weights 1/2 and off-diagonal z/2 with |z|≤1, vacuum on unused input ports. A common isometric loss dilation delivers mutually orthogonal accessible orbital images with norms a_i,b_i in [0,1]. Write D=∏ a_i b_i. Permit arbitrary independent backgrounds on other input ports including those of the loss mixer. The independent signal copies have identical transfer into disjoint batch slots before the joint analyzer.

For k<m every law is constant on the disk. At k=m the supremum total variation between z and w is exactly

    D |z−w| / 2.

In particular an opposite-phase test at visibility v has optimal equal-prior success (1+vD)/2. This corollary uses a continuous model.

Proof. Connecting the two determinants requires replacing all m occupied orbitals, so no lower moment varies. At order m a varying term spends every creator and annihilator on one copy. For a word with h vacancies the change is therefore

    (−1)^h D Re((z−w) Σ_c det X_c conjugate(det Y_c)),

choosing X,Y as the counted-mode overlap matrices with normalized accessible A,B columns respectively (rows are counted bras). This follows by antisymmetrizing the m annihilations on each determinant. Zero columns give zero contrast. The remaining copies contribute their unit expectations. For row-block weight t_c = (||X_c||²_F + ||Y_c||²_F)/(2m), orthogonality gives Σ t_c ≤ 1/2. Arithmetic-geometric mean on the 2m squared singular values gives |det X_c det Y_c| ≤ t_c^m. Indeed the total row norm squared is m. Hence Σ t_c^m ≤ 2^(−m). Summing absolute changes over 2^m words and halving proves the bound. Equality for distinct inputs and D>0 requires all counted weight in one copy by strict convexity, both blocks scaled unitaries of scale 1/√2 and aligned determinant phase. These conditions suffice. Count balanced sums of corresponding rails with one adjustable phase. Randomization cannot improve the bound. Even sequential destructive counts with passive feedforward obey it, since each leaf pulls back to orthogonal measured modes by extending each subsequent rotation by identity on discarded outputs. No nondestructive reuse is assumed.

## CT1813C · PROVED · Continuum and reconstruction
Use 2m parallel chiral channels at unit speed. In each choose a normalized smooth frequency envelope supported strictly inside a finite positive interval, Fourier convention exp(−iEt/ℏ) with measure dE and normalization 1/√(2πℏ). Restrict the temporal wave to a bounded open gate. The resulting norms are strictly between zero and one by entire continuation (compact spectral support permits differentiation on every compact complex set) and Fourier isometry. Different rails stay orthogonal. The dilation splits the wave into gate and complement. A filled negative band may be included on the orthogonal input complement before restriction. This yields exactly B, without treating the window as a periodic domain. Ideal arbitrary aperture mode selection is assumed. Neither same-rail overlapping truncations nor a hardware bandwidth certificate follows.

For matched pairs, record product of signs (+ click, − vacancy). Its mean at analyzer phase α is c_α + D Re(exp(iα) z) by B, where c_α is the unknown diagonal response. Thus one setting sees only one real projection, and settings 0 and π/2 identify the disk for D>0. At D=0 the whole disk remains equivalent at this budget. A second copy with a second available counter already defeats one-count blindness for m=2 if both counts may be spent on the first copy. Hence no blindness claim for an accumulating count budget. At m=1 the one-body density itself varies and strict concentration of the optimal analyzer in one copy fails.

## CT1813D · CONDITIONAL · Paid calibration
Assume stable independent batches, known analyzer axes, a trusted z=0 standard and known lower bound D≥δ>0. For unknown gain also supply a trusted z=1 standard. Allocate 20000 each to the unknown and zero standard at each of two settings and 20000 to the unit standard at zero angle. Subtract zero means to estimate the signed Cartesian components of Dz (reverse the second sign). Estimate D by unit minus zero at angle zero, floored at δ. Divide the vector by this estimate and project onto the unit disk. Each difference has mean squared error ≤2/20000 before clipping by independence and bounded signs. Floor and projection cannot increase distance to the true scalar and vector respectively. By the squared triangle bound, even with shared calibration data, disk squared risk is at most 12/(20000 δ²). At δ=.64 this is below .001465. A common unknown phase without calibrated axes or standards confounds rotation and signal. This calculation prices samples only.

## CT1813E · NUMERICAL · Checks
[Replay](checks/local.py) and [output](experiments/local.txt) enumerate ideal balanced words after independent vacuum loss of efficiency 4/5 for m=2 through 8. A uniform copy rotation with amplitudes 3/5 and 4/5 gives the displayed sum of m-th powers of weights by B. These finite checks are separate from the proof.

Next determine the optimal information per consumed copy when the total number of passive counts grows with the batch. No unconditional interaction advantage, priority or gate closure follows.
