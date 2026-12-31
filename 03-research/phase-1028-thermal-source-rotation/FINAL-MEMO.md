# CLOSED · Heating the source at fixed excess energy

## Record check

[1027](../phase-1027-thermal-vacancy-crossover/FINAL-MEMO.md) route 1027-2 reopens with the source itself thermal. Use [054 TC1](../phase-054-thermal-crossover/FINAL-MEMO.md), [1023 CSP1](../phase-1023-calibrated-soft-phase/FINAL-MEMO.md), [1025 RAF2](../phase-1025-rms-aperture-frontier/FINAL-MEMO.md) and [1026 LRF2](../phase-1026-loss-reservoir-frontier/FINAL-MEMO.md). [Design](DESIGN.md), [search](bibliography/), [checks](checks/rotation.py), [receipt](experiments/rotation.txt). The sharp joint cooling interpolation was added during analysis. Priority OPEN.

## TSR1 · NO-GO · Unmodified addition

Use dimensionless incident energy x, k=π k_B Θ T/ℏ as in TVC1, thermal vacancy V(x)=1/(1+exp(−πx/k)) and the cold step at k=0. Let f,n,L,b be the normalized positive packet, incident weight, logarithm and aperture amplitude from CSP1 and CAI1. Adding the cold rank-one occupied orbital (√(1−n), exp(iα)√n f) to an empty memory and a thermal line violates the upper covariance bound at every k>0. Its own expectation would be 1+n⟨f,(I−V)f⟩>1. This rules out this preparation alone.

## TSR2 · PROVED · Passive exchange

Start with an occupied memory and the thermal line. Rotate memory into f with sine √p and cosine 1−d, so p=2d−d². At phase zero the one-body unitary has first row (1−d,−√p f*) and lower row (√p f,U), U=I−d ff*. It is the identity off this plane. Rotate the memory phase afterwards to encode α. Conjugation of the initial vacancy diag(0,V) gives memory vacancy p v with v=⟨f,Vf⟩, cross column −√p(Vf−dvf) and port vacancy UVU. This conserves total number in the CAR sense and preserves covariance bounds. Port excess charge equals pv by the finite-rank trace. Both separate marginals are phase blind.

Price only the change of incident line energy relative to the thermal state. The difference is finite rank on the packet band, so no infinite thermal traces are subtracted. Put

    h = L⁻¹ ∫_e^(1/4) V(x) dx/x,    1/2 ≤ h,v ≤ 1.

The excess energy is Tr[x(V−UVU)]=(e/n)(2dh−d²v) since ⟨f,xf⟩=e/n. Choose d=n/(h+√(h²−nv)), the small root for sufficiently small e. It gives exactly e and p=(n/h)(1+O(n)) uniformly. At k=0 it gives p=n. At fixed k>0, h tends to 1/2 because (V−1/2)/x is integrable near zero. More generally for k>0,

    h = 1 − clamp(log(k/e),0,L)/(2L) + O(1/L).

Indeed below k the deviation from half is bounded by πx/(4k), and above k the vacancy deficit by exp(−πx/k). The corresponding log integrals are bounded independently of k. Energy to prepare the memory, maintain the bath and synthesize the rotation is not included.

## TSR3 · PROVED · Reduction to one thermal quotient

Mix the outgoing port at fixed transmission 0<η≤1 with a fresh independent bath at the same temperature. Retain ideal memory. Let Q restrict the inverse Fourier wave to the unit aperture, C_k=QVQ*, and write the retained occupation matrix as memory entry u=1−pv, cross column l=√(ηp) Q(Vf−dvf) up to phase and port block A'. Since ||Qf|| and ||QVf|| are at most b by direct integration,

    ||A'−(I−C_k)|| = O(nb²),
    l = √(ηp) b (h·1 + O(1/L)) in aperture norm.

The first bound expands ηQ(V−UVU)Q*. The second uses |exp(ixt)−1|≤x/2 on the window. For a chosen unit g the exact information is

    4|⟨g,l⟩|² / (⟨g,[uI+(1−2u)A']g⟩ + 2|⟨g,l⟩|²).

This follows from the determinant for double occupation and CSP1. The denominator differs from the form of pv I+(1−2pv)C_k by O(nb²), negligible against pv comparable to n. The normalized numerator amplitude error in the weighted quotient is O(1/(L√n))=o(1). Hence for optimal single capture under RAF1 cost D≥π,

    J_D ∼ 4η n b² h F_k(pv,D),

where F_k is TVC1. It is bounded below by a positive constant using the first sine mode. For D infinite this also matches all collective local records to leading information per copy: in LRF2 use spectral mean u, variance at most ||l||²=O(nb²), and core radius (pv)². The denominator floor is pv and the off-diagonal perturbation is O(√n b)=o(pv), so the same inverse-form upper estimate applies with column l and block A'. The tail-tail error O((nb²)²/(pv)^8) is o(nb²). Bounded-column approximation applies in the thermal representation as the phase derivative is still a bounded memory commutator. Thus no purity of the thermal line is required.

## TSR4 · PROVED · Sharp thermal bandwidth interpolation

Let 0≤k≤K fixed or varying, R=log(1/(pv))=log L+O(1), M=min(R,πD/2) diverging. Use P_k of TVC2 and define

    I(k,M)=2π ∫₀^(M/(2π)) |P_k(s)|² ds.

Then F_k(pv,D) ∼ I(k,M), sharpening TVC3 for the pure thermal form. To prove the upper bound for finite D, add exp(−πD/2)/D to the denominator. RAF1 and C_k≥C₀/2 make the relative cost O(1/D). Factoring out one plus twice the addition replaces R with a cutoff M+o(M): if R≤πD/2 the change is O(1), otherwise it is at most log D+O(1). TVC2 applies, including directly at infinite D.

For precision about cutoff errors, when kM tends to infinity TVC2 gives I∼(2/k)log(kM), unaffected by a bounded positive multiplicative cutoff change bounded away from zero. When kM stays bounded, the rescaled density in TVC2 converges uniformly relative to the arcsine density. Consequently

    I(k,M)/M = ∫₀¹ J₀(kMt/(2π))² dt + o(1),

where J₀(y) is the integral of cos(yv) against the unit arcsine density on (−1,1). This continuous integral is bounded away from zero on compact argument ranges, so a relative o(1) cutoff change is harmless.

For the lower bound use j_k of TVC2, with j₀(0)=1/4. Set

    r=4j_k(0)(M−M^(9/10)),    z=exp(−r),    ε=r^(−1/4),    a=1−2ε.

Here 4j_k(0)=2 tanh(k/2)/k lies between a positive K-dependent constant and one. On the centered interval of length a write C for thermal vacancy compressed there, H=⟨1,(C+zI)⁻¹1⟩. Dilation and TVC2 give H=a[I(ak,r)+O_K(1)] · (1+O(z)), using the bounded integrand for the O(z) cutoff shift. Thus H∼I(k,M): for kM large the factor a cancels the inverse temperature scaling in the coefficient, and for kM bounded r/M tends to one. The two regimes suffice by subsequences.

As in TVC3 convolve √(z/H)(C+zI)⁻¹1 with the probability box of width ε after zero extension. The resulting q has integral √(zH), norm ≤1, derivative norm ≤2/ε and vacancy ≤z. Supply the norm with a thermal chart packet w as in RAF2 with chart density Gaussian of variance r^(−1/2) and carrier S=(r+r^(4/5))/(2π) oriented toward low vacancy. Its vacancy is ≤exp(−2πS+π²√r/2)=o(z r^(−j)) for each fixed j. Its physical derivative norm is at most

    S (1/j_k(0)+O_K(r^(−1/2))) + O_K(r^(1/4)).

Indeed 1/j_k(y) is affine in cosh y with uniformly bounded coefficients and |j'_k/j_k|≤1. In the RAF2 derivative integral the mean square inverse Jacobian is j_k(0)^−2+O_K(r^(−1/2)) by the Gaussian exponential moments. The amplitude derivative term has squared norm O_K(√r) by differentiating those moments twice. Endpoint traces vanish by Gaussian decay.

Combine w and εq with integrals aligned. Normalization costs at most 1/(1−ε), so derivative norm is ≤(2/π)(M−M^(9/10))+O_K(M^(4/5))≤D eventually. Before normalization the denominator is ≤(1+o(1))ε²z since pv≤exp(−M) and the vacancy seminorm satisfies the triangle inequality. The squared integral is ≥ε²zH. This proves the matching bound.

## TSR5 · PROVED · Consequences and limits

Combining the results gives J_D ∼ (2η/π)e L h I(k,M). At fixed positive k this is

    J_D ∼ (2η/(πk)) e L log M.

For kM tending to zero it is instead asymptotic to (2η/π)e L h M. In particular k=e^α (power of the incident energy, 0<α<1) restores the cold aperture factor but h tends to (1+α)/2. Cooling enough to recover the aperture alone need not recover the source contrast. The unknown stable phase offset costs a balanced minimax squared chord risk ∼4/(N J_D) if NJ_D diverges by LRF2, since the same quadrature sector and rare-event bounds apply. This assumes known temperature, energy and transmission. Fixed N does not realize this limit as e decreases.

The rotation is an explicit number-conserving preparation, not an optimum over all hot sources. It need not model a deterministic excess electron. The unequal-temperature mixture coefficient in 1027 remains open. Next test whether the source penalty is compulsory for more general passive exchanges under the same excess-energy and charge resources.
