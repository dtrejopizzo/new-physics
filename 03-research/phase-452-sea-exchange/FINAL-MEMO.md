# CLOSED · Register exchange across a sharp sea

## Record check

[451-1](../phase-451-causal-code/FINAL-MEMO.md) reopens with a nonempty transmission channel. [Search](bibliography/). Priority OPEN. The energy price and carrier choice were added after the charge identity. All prices below concern the channel or the explicitly named registers. The control work is unknown.

## SEXC1 · PROVED · Exact transfer under a specified interface

Take the chiral envelope space L² of the real time line, Fourier energy operator H (multiplication by e on the domain of finite second energy moment), F=1_{e<0} and the gauge-invariant quasifree sea of covariance F. Use [CEC1–3](../phase-451-causal-code/FINAL-MEMO.md) with carrier +2, L=3600. For one block write P=WW*, Q=I−P. Assume dispersionless transport up to a known delay. Permit two interfaces with access to the entire block after buffering it. This is a finite-rank operation with a continuum input. It is not an instantaneous point contact.

At the writer rotate the source register and the P modes by a right angle, leaving Q alone. Explicitly for corresponding CAR annihilators a_j and b_j use the anti-Hermitian generator Σ_j (a_j† b_j−b_j† a_j). Its commutators with a_j,b_j are −b_j,a_j by CAR, so exponentiation through π/2 swaps the lists with one known minus sign. The unitary is even and conserves number on the rotated modes. All operators in this generator are bounded and there are finitely many terms. At the reader repeat with a fresh empty register, compensating the sign in the output convention. The reader now holds the entire source state, since every output register polynomial pulls back to the same source polynomial. This includes entanglement with an untouched ancillary system under the same CAR convention. Route it through the W isometry into an empty measurement rail for the specified count experiments. No sea degrees are available as extra outcomes.

The old P state and its correlations with Q have gone into the discarded writer register. In particular it is incorrect to approximate the original sea by a tensor product across P and Q. For disjoint blocks the even swaps act on orthogonal modes. Even conditional on earlier records the current readout depends only on the fresh input, by the polynomial identity. Discarding writer registers and observing only the transmitted source cannot steer the remaining sea conditional on a fixed control path: the measured algebra pulls back entirely to independent sources, and the remaining field pulls back to old field modes and independent vacuum inputs. Induct on the records for adaptive schedules. This permits accounting with the sum P of all pathwise code projections after the last block. The same argument applies to prefixes. It would fail if the writer registers were measured and fed back.

## SEXC2 · PROVED · Exact particle and hole balance

Let A=PFP on ran P, τ=tr A and S the embedded input covariance supported on P, 0≤S≤P and tr S=n. Immediately after writing the field covariance is C=QFQ+S by independence and gauge invariance. Define holes and particles as traces on the occupied and empty spectral sectors of F. Expanding Q gives

    holes = tr F(I−C)F = 2τ−tr A²−tr AS,
    particles = tr (I−F)C(I−F) = τ−tr A²+n−tr AS.

These expressions expand only finite-rank differences. The net charge in electron units is n−τ, the missing τ being exactly the mean occupation transferred to the writer. After reading use S=0 for the residual channel and n electrons have entered the readout. In both cases τ−tr A² ≤ holes ≤2τ. In particular the empty-register read removes correlations even if the source never populates the negative band directly. For any nonzero compact mode both spectral halves have positive weight by CEC2, so on the finite code 0<A<I and τ−tr A²>0. These are expectations, not deterministic fractional particle counts.

The ideal V has FV=0 at this carrier. Consequently

    tr W*FW ≤ ‖(χ−1)V‖²_HS /(1−E) ≤ E/(1−E)

per block, where E is CEC1's trace deficit bound. For up to 26 blocks the [check](checks/) gives total τ≤9.933×10⁻⁹ and residual holes ≤1.9866×10⁻⁸. There are 299970 register modes per side summed over all blocks, including empty slots. Registers can be reused after reset. This cost is separate from the 98 detectors and 99990 incident source electrons.

## SEXC3 · PROVED · Field energy after extraction

For the residual state define excess energy in units h/T by weighting both positive particle and negative hole operators by |H| as a quadratic form. On each block ‖HW‖≤3.23 from CEC2 and the carrier. This also holds on the direct sum since weak derivatives of the disjoint supported columns have disjoint supports. The hole operator is bounded by 2FPF and the particle operator equals (I−F)W A_W W*(I−F), where W now includes all blocks and A_W=W*FW. The first energy trace is at most 2·3.23√(rank(P) τ) by Cauchy–Schwarz on the columns of FW and |H|FW. The second is at most 3.23τ by the operator norm and positivity of A_W. The [receipt](experiments/sea.txt) bounds their sum by .352624. This excludes energy carried out in the registers and energy dissipated by control and reset.

## Scope and OPEN

Under this interface the CEC3 statistics transfer unchanged with additional storage latency and resources. Both receivers must use the same fixed interface and lack access to the discarded registers. This is active exchange with a filled channel, not passive extraction of correlations from that sea. No passive advantage has been established. A local implementation with finite memory time, a cost for filtering into an empty rail, and stability against imperfect mode selection remain required. Compact support alone does not give such an implementation.
