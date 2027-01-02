# Stationary pair coherence changes the usefulness of a fixed analyzer
## Record check
[Design](DESIGN.md), [screen](bibliography/), [translated spin](../phase-2910-translated-spin/LAW.md), [Gaussian bound](../phase-091-paired-mixture-witness/FINAL-MEMO.md). Reopen 2910-7. The numerical stress point and conservative window were selected after deriving the formulas. No priority claim.

## SP2911A · CONDITIONAL · One chiral line
Take four disjoint positive frequency bands of width w, with centers ν₁<ν₂<ν₃<ν₄ and ν₁+ν₄=ν₂+ν₃. Use normalized flat spectra b_j on those bands. Translate all four in time by (n+u)/w for n integer and common u uniform on [0,1). For fixed u the translated modes form an orthonormal basis by Fourier series. Each cell independently has vacuum probability 1−p and otherwise the pair

    (|14〉+exp(iφ)|23〉)/√2

in ascending orbital order. The dephased control replaces this ket by the equal incoherent mixture. Take vacuum on two additional positive reference bands and an independent stationary exterior, e.g. a sharp negative sea. Products of even cell states define consistent finite-cell states and extend by norm continuity to the CAR algebra. Average over u. Time translation changes u modulo one and relabels n, so the state is stationary. This is an infinite train at finite particle density, not a finite total energy state.

On an occupied cell the pair can be produced from |14〉 by a quartic rotation: let B=a₂* a₃* a₄ a₁ in CAR notation. The self-adjoint generator i(exp(iφ)B−exp(−iφ)B*) at dimensionless pulse area π/4 produces the ket by exponentiation on its two-state invariant sector. Use independent commuting cell rotations and the uniform shift mixture. This is a specified mode interaction, not a microscopic Coulomb or energy-conserving scattering derivation. Flat spectra are allowed here since TS2910 only needs bounded spectral supports and L² vectors.

## SP2911B · PROVED · Averaging the four-point function
All three controls have one-body covariance (p/2)I on the bands, with no anomalous pairing. The overlap of b_j with cell n on rail j is sinc(n+u) times its carrier phase, with sinc(t)=sin(πt)/(πt). Thus in the four-point cumulant of the unshifted modes only same-cell terms survive: different cells factor into two-point contractions by even independence. Phase factors cancel for diagonal pairs and for 14 versus 23 by the center identity. The mean coefficient is

    ∫₀¹ Σ_n sinc(n+u)^4 du = ∫_R sinc(t)^4 dt = 2/3,

by Plancherel on the triangular convolution of two unit rectangles. Truncated expansions converge by the CAR norm and the fourth-power sum is bounded by one. The common covariance permits averaging the cumulants directly. In particular the unshifted transfer coherence has magnitude p/3 in the coherent cases and vanishes on dephasing.

## SP2911C · PROVED · Convex Gaussian exclusion
Order the analyzer arms as (1,2) and (4,3), retaining the orientation of |14〉 and |23〉. Choose XX or YY fairly and report the product of local signed number differences, negated for YY. Zeros outside one per arm are retained. Its mean operator (XX−YY)/2 is |14〉〈23| plus its adjoint, equivalently B+B* on these four modes. The expectation is 2p cos(φ)/3. The operator is the difference of two orthogonal Bell projections. Each has unconditional weight at most 1/2 in any convex Gaussian mixture by GW1, hence the absolute mean is at most 1/2. At p=.9 and φ=0 or π the magnitude is .6. This is a trusted observable witness. It does not exclude all classical response tables.

## SP2911D · PROVED · Same input and same analyzer
Choose the signal rails f=(b₁+b₂)/√2 and g=(b₄+b₃)/√2, disjoint in frequency. Use the empty reference bands. For the injected disk state, A vacancy v equals 1−p+〈n_f n_g〉. The disconnected contribution to the latter is p²/4. In one cell the pair projection on f wedge g has probability p(1+cos φ)/4, since the two relevant amplitudes in the test pair are both 1/2. Apply B to the difference from p²/4, with cos φ replaced by zero for dephasing. This gives

    v=1−p+p²/12+p(1+cos φ)/6.

The success probability d=1−p/2 is common to all inputs and controls by the common one-body covariance. The joint four-column vacancy is v. In particular the states all satisfy the same floor .16 at p=.9. The TS2910 spin identity uses only the two rails and their separation into disjoint frequency sets, here the lower and upper two bands. Phase reversal changes the useful sector even though all one-body data and the herald rate stay fixed.

## SP2911E · PROVED · Continuous Fisher comparison
For a chosen spin direction x_j in the disk, record the two signed singles after injection, mapping all other outcomes including failure to zero. Successful single-A events have mass v and ideal spin mean x_j within that sector. Double-A mass d−v gives equal false singles after independent loss η. Thus the three probabilities are

    (m+ηv x_j)/2, (m−ηv x_j)/2, 1−m,   m=η[v+2(1−η)(d−v)].

At the center the Fisher information for that axis is η²v²/m. Choosing X or Y fairly and keeping the axis gives half this quantity times the identity matrix. This is a fixed measurement comparison at a known response, not an optimized or nuisance-profiled Fisher bound. In particular changing the analyzer phase can exchange the two coherent cases. No gain over every reoptimized receiver follows.

## SP2911F · NUMERICAL · Finite aperture and finite testing
On [−T/2,T/2] multiply each b_j in time by a real taper equal to one on the middle half and decreasing linearly to zero at the ends. The squared lost norm per column is at most 8/(π²wT) by integrating the sinc tail. The four-column operator error is at most twice its square root. Polar normalization at most doubles this by singular-value perturbation. At wT=2²⁴ the resulting mismatch is below e=1/512. Gates are in H¹₀, with no small RMS budget asserted. Four-factor telescoping gives error ≤8e for B+B*. Independent .8 thinning scales the witness by .64. For φ=0 and known efficiency the Gaussian ceiling is .32 and the alternative at least .374. Threshold .347 on 40000 independent bounded [−1,1] reports has each tail below 10⁻⁶ by exp(−40000·.027²/2). This run tests the background before injection.

For the separate disk experiment, keep the input fixed and use the tapered polar frame for readout. Each rotated number projection changes by ≤2e in norm. A signed single event has effect η n₁(1−η n₂) or the swap, so error is ≤4e. Since the response is affine the same bound applies to each coordinate derivative by taking opposite endpoints. For b=ηv/2, E=4e the center diagonal Fisher component with that axis selected lies between

    2(b−E)²/(m/2+E) and 2(b+E)²/(m/2−E)+4E²/(1−m−2E)

when b>E and denominators are positive. [Exact calculations](checks/control.py) give disjoint [intervals](experiments/control.txt) for π, dephased and zero respectively, (.051,.094), (.165,.233), (.308,.395). The 40000 trials do not pay for disk reconstruction. This very large sufficient aperture is not a hardware claim.

## SP2911G · OPEN · Interpretation
The dephased source is itself a mixture of cell Slaters. More generally classically varying pair populations can change vacancy. Does a convex Gaussian mixture match the entire spin experiment of the coherent source at the same one-body covariance, while failing the separate witness? Resolve this before attributing the Fisher contrast uniquely to quantum coherence.
