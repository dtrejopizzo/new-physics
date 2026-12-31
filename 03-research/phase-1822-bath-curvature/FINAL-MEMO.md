# CLOSED · In-drive dephasing with a persistent environment

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1741](../phase-1741-fourier-echo/FINAL-MEMO.md), [1742](../phase-1742-matched-rails/FINAL-MEMO.md), [1821](../phase-1821-noisy-register/FINAL-MEMO.md). Reopen the drive limitation with differential quantum exposure in a persistent frequency register. The smoothness budgets were selected during analysis. Priority OPEN.

## BC1822A · PROVED · Discrete bath bound

Keep the unknown-gain disk and weighted estimator of [1820](../phase-1820-streaming-disk/FINAL-MEMO.md) with N=99990, M=66660, B=404, n=1600 and R=4096 as in 1821. Change the physical memory basis. Modulate the initial binomial position amplitudes by alternating signs and Fourier transform once per block, using the convention of FE1741A. Use a private fair sign s on all shifts of a block, undoing it on the signed terminal position. Translation by ±j picks up only a common modulation sign. Keep the direction faults of 1821. No waiting reflections.

Throughout processing, including drives, allow an interaction-picture Hamiltonian in angular units diagonal in physical frequency k, with bounded integrable self-adjoint bath entries H_k(t) on any common bath space. The bath persists, initially independent of fresh inputs. Entries are prescribed independently of flags and private choices, with identical time padding. They need not commute. For forward differences on the ordinary list 0 to R−1 require per block

    ∫ max_k ||ΔH_k|| ≤ A=.01,      ∫ max_k ||Δ²H_k|| ≤ C=.0001.

There is no cyclic endpoint condition. All ideal processing gates preserve k, acting on the spin or by phases conditioned on k. Thus the bath contributes controlled unitaries U_k. By Duhamel ||ΔU||≤A. Subtracting the evolution equations twice gives forcing terms Δ²H times a unitary and twice ΔH times a first difference. Integrating the running first-difference bound gives ||Δ²U||≤C+A². For example H_k=H₀+kF with ∫||F||≤A qualifies regardless of the common term, even when different times do not commute.

Purify any incoming bath state to a unit vector v. Let f_k be the modulated Fourier amplitudes, and let Z be the signed position after inverse transforming f_k U_k v without the intended translation. Put S=sin(πZ/R)/(π/R), l=R/(2π). The cyclic first and second difference norms of this vector sequence, scaled by l and l², equal √E S² and √E S⁴ by Fourier orthogonality. For the scalar f the corresponding bounds are √V<15 and √K<350 from the initial position variance and fourth moment. The first difference squared of fU differs from that of f on each edge by at most |f_k f_{k+1}| A² since neighboring scalar products of the Fourier amplitudes are real (centered symmetric position envelope, with a possible alternating origin phase) and 2−2 Re⟨U_k v,U_{k+1} v⟩≤A². The wrapped edge contains f₀=0. Hence E S²≤V+l²A².

The second difference product rule gives √E S⁴≤350+30lA+l²(C+A²)+1. At a stencil ending at index zero extend U constantly from R−1, charging the single possible derivative jump A times |f_{R−2}| if needed. More directly use the product rule in the orientation with the scalar endpoint f₀ multiplying the second difference of U and the interior adjacent U difference multiplying the scalar first difference. This costs no endpoint correction. For the stencil R−1,0,1 compare to the scalar second difference times U_{R−1}, adding at most 2|f₁|. The binomial transform gives |f₁|≤(π/R)^n by Cauchy on the normalization, so the unit allowance suffices. In summing the product rule use the same backward scalar first difference on ordinary stencils and the stencil ending at zero (expand about the left unitary, so the first difference is f_{k+2}−f_{k+1}).

Let J be the square of the displayed bound with l replaced by R/6. As in FE1741B, arcsin² t≤t²+2t⁴ for |t|≤1. Thus

    E Z² ≤ v₂=V+(RA/6)²+20J/R²,
    Pr(|Z|≥R/2−3B) ≤ b=(25/4)J/(R/2−3B)^4

by |Z|≤(π/2)|S| and π²<10. Both bounds are conditional on arbitrary prior bath history.

## BC1822B · PROVED · From bath moments to reconstruction

For the X marginal ignore Y. Pre-sample the independent flags, shift faults and logical X signs of all sites, giving integer block sums T of magnitude ≤3B before the private block sign. This is valid by tracing in the X basis. Conditioned on this list and past meter outcomes, the reported integer is s times the signed representative of sT+Z. The law of Z is independent of the fresh s. The error relative to T therefore has conditional mean bounded in magnitude by Rb (the unwrapped term sZ cancels) and second moment at most v₂+R²b. On wrap the correction subtracts R in the direction of Z. Center the error at each block by its conditional mean. The centered increments are orthogonal to each other and to the pre-sampled list, even for bath memory. Divide the reports by three as in 1820.

For Y ignore position. Tracing the register leaves the original frequency probabilities in each fresh block since the bath is acted on unitarily conditional on k. Given k, signs have the cosine response of ST1820B, with either block polarity and either inversion. The relevant harmonics through 12 coincide with the line values by finite support. Hence no waiting phase term enters W of NR1821B. No independence between the two marginal estimators is required.

Use NR1821B with D=0, e=2p and replace V/(9B) by (v₂+R²b)/(9B). Before division by M((1−h)g)² multiply that numerator bound by 1.01 and add 101M(Rb/(3B))² by Young's inequality for the discarded conditional means. Keep the tail allowance. The bad denominator event depends only on the flags. This prices coherent correlations across blocks without treating Z as independent additive noise.

## BC1822C · CONDITIONAL · Drives and operating assumptions

Use the binary charge controls and common fractional gain error ≤10⁻⁶ of MP1740B as in NR1821C. Tilt only the logical spin side during controlled rotations, so the preceding bath still factors. For each block the two Fourier boundaries and modulation cost 1213 five-pulse equivalents by FE1741A. Each shift changes the angle by j times the private sign, reduced modulo π for each Pauli factor. Two spin basis changes, a combined spin phase and twelve ZZ rotations cost 87 equivalents. The padded maximum is 29997825 pulse lengths across 165 blocks, each length at most the chosen triangular duration max(2π/G,2√(π/L)) for nominal angular peak G and slew L. It excludes acquisition, meter initialization, flags, logical decoding and readout. The cap inflation and residual assumptions of 1821 remain. In particular the noncommuting Fourier boundaries are outside the diagonal bath guarantee. All unmodeled interactions including those boundaries must have integrated residual norm in angular units ≤10^−10 per block after scalar removal. Add four times the sum of this allowance and the composite error per five-pulse equivalent over the run. These are stringent assumptions, not a device validation.

## BC1822D · NO-GO · Unrestricted diagonal noise

In each block let the environment copy the frequency label into a fresh orthogonal record before final readout. This diagonal controlled unitary can be generated by a bounded blockwise logarithm without the difference limits. After tracing the bath the register is classical in k. Conditional on k, the spin Y reports depend only on y, and the terminal position is uniform. The full record therefore identifies neither sign of x at y=0. The two endpoints force worst squared risk at least one by averaging, attained by the zero estimate. This obstruction is specific to the stated readout.

## BC1822E · NUMERICAL · Checks
[Rational replay](checks/local.py), [output](experiments/local.txt). Exact binomial fourth moment and overlap bounds, 200 interval comparisons as in 1821. At matching η the upper risk is over 6.7 percent below the separate oracle lower bound. The pulse comparison is for the specified serial circuits under different noise assumptions. Next determine how binary rail mismatch with large frequency carry discontinuities affects the smoothness requirement, and retain the open pooled-plane comparison. All gates OPEN.
