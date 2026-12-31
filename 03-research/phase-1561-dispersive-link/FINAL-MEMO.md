# CLOSED · Contiguous capture through a dispersive link
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1560](../phase-1560-thermal-cascade/FINAL-MEMO.md) with a propagation element after collection-port mixing and before the capture memories. The polynomial order, bandwidth grid and numerical enclosures were fixed in analysis. Keep its thermal source and Markov end couplers. Timing and the common filter are known. This is a link bandwidth test, not a cutoff on the CAR field.

## DL1561A · PROVED · Causal two-port
Use baseband Laplace variable s in units of angular half-width B/T. Put b=2+√2, a=√(2b) and D=1+as+bs²+as³+s⁴. It factors as the product of 1+cs+s² for c=√(2±√2), so all poles lie strictly to the left. On each of the ten lines take the transfer matrix

    [[1,s⁴],[−s⁴,1]] / D(s).

It is proper with a causal stable impulse response including direct terms. On s=ix the numerator columns are orthogonal and have squared norm 1+x⁸=D(ix)D(−ix). Thus multiplication is unitary on two full-line fields and preserves CAR. The second input is independent gauge-invariant noise and its output inaccessible. Power transmission is 1/(1+x⁸), half at |x|=1. Group delay in units T/B is Re D'(ix)/D(ix) (real part of the quotient), equal to a at zero and tending to zero at infinity. Delay capture by aT/B and match carrier phase. With the Laplace boundary convention the resulting relative multiplier is H(ix)=exp(aix)/D(ix). The receiver delay does not require a noncausal link.

## DL1561B · PROVED · Uniform finite-section bound
For dimensionless time t/T let G synthesize N translates of the real unit envelope h of [1558 A](../phase-1558-band-collection/FINAL-MEMO.md) at integer slots. Write ν for dimensionless angular detuning. In Fourier coordinates the overlap is M=G*H(iν/B)G (Fourier transformation implicit). For even k≤8 define

    μ_k = Σ_{j=0}^8 binom(8,j)² ((2j−8)π)^k / binom(16,8).

This equals the squared norm of derivative k/2 by the sine-power expansion. Compression of (iν)^k through degree seven is scalar: disjoint derivative supports kill all off-diagonals, odd diagonal integrals vanish by symmetry, and even entries are (−1)^(k/2)μ_k. No boundary distribution occurs through order eight.

Let C=Σ_{j=0}^7 c_j s^j be the Taylor polynomial of H. Multiplying by D gives c₀=1, c₁=c₂=0, c₃=a³/6−a. Since H(s)H(−s)=1/(1+s⁸), c₄=0 and c₆=c₃²/2. Hence compression of C gives αI with α=1−c₆ μ₆/B⁶. Along the imaginary axis Taylor's integral remainder for exp(as) is at most a⁸|s|⁸/8!. For the remaining terms of DC, |s|^j/|D(s)|≤|s|⁸ for 8≤j≤11 by splitting at unity. Consequently

    |H(ix)−C(ix)| ≤ W |x|⁸,
    W = a⁸/8! + Σ_{j+k≥8} |D_j c_k|.

Cauchy–Schwarz with weight |ν|⁸ and the disjoint fourth derivatives of every synthesized vector give ||M−αI||≤R=Wμ₈/B⁸ independently of N. This includes all causal tails even across touching windows. A pure delay of a whole slot left uncompensated would instead compress to a shift with a missing boundary column despite perfect magnitude response. Power transmission alone cannot justify this estimate.

## DL1561C · CONDITIONAL · Both experiments
Under [1560 A–B](../phase-1560-thermal-cascade/FINAL-MEMO.md), all eighteen emitter columns share the same envelope. Identical filtering on the retained rows gives signal block A=(1−r)M repeated ten times, r=10⁻¹⁰, on m=10N ideal output modes. Unused emitter combinations have zero coefficient. The remaining fields and initial memories are independent of the source as a group and gauge invariant. Let s₀=(1−r)α. For s₀>R the polar factorization A=UP has singular values in [s₀−R,1] since the full rows preserve CAR. Thus ||P−s₀I||≤R and ||U−I||≤2R/(s₀−R). Rotating the rows by U* gives the positive block of [1559 B](../phase-1559-common-sea/FINAL-MEMO.md). Restoring U costs at most m||U−I|| in trace distance: telescope each exterior power via its tensor power, take the maximum over particle sectors and use the triangle inequality on the conjugated density. This comparison requires no physical inverse or future data in the capture hardware.

With d=1−(s₀−R)² either projected disk risk moves from [1557 D](../phase-1557-fixed-charge-flag/FINAL-MEMO.md) by at most

    P₀ = 4N [10(d/(1−d)+2R/(s₀−R))+18·10⁻¹³].

The last term uses the 1560 Gibbs loading bound. This comparison precedes scrambling, counting, and collective decoding. Both risks charge all N=100000 slots. Port and decoder uncertainties are as before. It does not cover calibration drift in the added filter.

## DL1561D · NUMERICAL · Decision
[Exact certificate](experiments/local.txt) uses rational enclosures of the radicals and π<22/7. Unsigned coefficient recursion initially gave an excessively large remainder, so the final check propagates signed intervals before taking magnitudes. At B=200 the resolved risk is ≤.059994 versus a smaller-algebra floor ≥.081368. At B=400 the corresponding bounds are .044015 and .097347. These are sufficient bandwidths, not measured thresholds. Priority, microscopic end-coupler bandwidth, thermal loading cost and all four gates remain OPEN. Next determine how to tolerate unequal link phases without an oracle timing reference.
