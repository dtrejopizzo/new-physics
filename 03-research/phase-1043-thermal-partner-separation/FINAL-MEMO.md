# CLOSED · A thermal partner beats the emitted plane at finite sample size

## Record check

[1042](../phase-1042-matched-readout-audit/FINAL-MEMO.md) route 1042-1 reopens by reading a direction outside the emitted plane. Use [085 CACT1](../phase-085-capture-action/FINAL-MEMO.md) and [1023 CSP3](../phase-1023-calibrated-soft-phase/FINAL-MEMO.md). [Design](DESIGN.md), [search](bibliography/), [checks](checks/partner.py), [receipt](experiments/partner.txt). Carrier, power, loss convention and sample split selected during analysis. This is a redesigned experiment, not a robustness claim at the three separate losses of 1041. Priority OPEN.

## TPS1043A · PROVED · Compact continuum block

Use 100000 disjoint unit slots on one chiral line with gauge-invariant quasifree thermal input of occupation N(x)=1/(1+exp(πx)) in dimensionless angular frequency. All source memories start occupied and independent. In each slot take the normalized real envelope w proportional to sin(πt)^32 on (0,1), zero outside. Its two sidebands w exp(±2πi·128t) are orthogonal since w² is a trigonometric polynomial of degree 32 there. Call the negative-frequency one a and the positive one b, using physical waves exp(−ixt). Put h=(a+b)/√2 and j=(a−b)/(i√2), both real. The only phase to be inferred is a continuous relative memory phase, not a binary promise.

Each sideband has wrong-occupation probability at most 2^−127. Indeed the zero extension has a weak derivative of order 32 in L² since derivatives below order 32 vanish at the endpoints. Finite Fourier series on the unit interval give ||w^(32)||₂≤(2π·16)^32. Plancherel bounds the spectral mass beyond distance 2π·64 from the carrier by 4^−64. On the remaining band the thermal error is at most exp(−128π²)<2^−128. The 200000 sideband occupation projections commute. By a union bound their reduced state has overlap at least 1−200000·2^−127 with the pure configuration filling all a and emptying all b. Projecting a purification and taking the pure-vector distance gives trace distance below 10^−15 from that product configuration. This is a bound on the selected input algebra, not a statement of independent thermal trials.

## TPS1043B · PROVED · Exact source and access comparison

Use a direct scalar causal Markov port with zero detuning as in CACT1. For a desired normalized input mode f and probability p<1 the terminal memory row is √(1−p) times the initial memory plus √p times f, using coupling

    b_f(t)=√p conjugate(f(t))/√(1−p ∫_t^1 |f(s)|² ds)

in the convention x'=−|b_f|² x/2+b_f y_in. This follows by integrating the scalar equation. The slot map is unitary by the flux identity and backward solution. Its integrated action is −log(1−p). Use f=h, p=1/2. Denote the final memory by m and choose the sign of the normalized emitted column g so that the output plane rows are m=(s+h)/√2 and g=(s−h)/√2 for initial memory s. Unitarity gives these identities because the image of s lies entirely in the plane. The output image j' of j is a pure line mode orthogonal to g, also in this slot. It is deterministic from the source propagator. There is no auxiliary with a persistent tail.

Apply the phase exp(iα) on m with a consistent sign convention. Pilots have α=δ and signals α=θ+δ, with arbitrary common δ. Grant the matched comparator the entire m,g record of each slot after equal vacuum attenuation d=4/5, with arbitrary collective measurement and preset pilot labels. This plane is the span of the phase-rotated emitted source columns. Grant the competing receiver m and one normalized output mode in span(g,j') after the identical d. The extra resource is waveform choice, not a free third counted output. Both choices can use a second CACT1 port with p=d and initially empty receiver, and an identical memory attenuator before ideal mixing and counting. The physical capture action is log 5 in both cases. Propagation is lossless. All shapes are smooth within the slot with bounded derivatives and vanishing endpoint values by the integral solution and the endpoint zeros of h,j. Equal action does not imply equal peak or slew. No common calibrated hardware cap has been established.

These exact identities imply that the entire relevant output depends only on s,a,b per slot and loss inputs. The trace approximation of TPS1043A therefore transfers to any retained-block decision, including adaptive counts. In the pure reference input the output triple has two occupied modes and a single hole, the image of b. Its memory amplitude has modulus 1/2. Its fixed line component has norm √3/2, with g amplitude of modulus 1/2 and j' amplitude of modulus 1/√2. Let l be this normalized line component, with its known phase chosen to absorb the initial memory sign. The partner receiver selects l. In m,l the reference has exactly one occupied orbital orthogonal to the hole. The perpendicular line orbital is occupied and decoupled. Thus the extra direction purifies the relative phase record. It is determined by the thermal edge and the controls, independently of θ and δ.

## TPS1043C · PROVED · Collective matched-plane lower bound

In the product reference the matched m,g covariance has diagonals 3d/4 and off-diagonal modulus d/4 with phase α up to a known sign. Its eigenvalues are d,d/2. Double occupation is d²/2 by the determinant law, so the one-charge block has weight 3d/2−d². The derivative is purely off-diagonal in that block and anticommutes with its off-diagonal part. Twice the derivative divided by block weight solves the symmetrized derivative equation there and zero suffices elsewhere. Its squared expectation is

    J_plane=(d/2)²/(3d/2−d²)=2/7.

For the two unknown arm phases use the periodic score direction (+1,−1). The product score operator is the signed sum, with squared expectation N J_plane by centering. Cauchy–Schwarz with each effect square root bounds any collective classical score second moment by this value. Integrate by parts over the uniform phase torus against the sine of estimate minus phase difference. Its score correlation is twice the mean cosine error. Since sine squared is bounded by chord loss, average squared chord risk R obeys R N J_plane≥4(1−R/2)². This includes every predetermined allocation and its independent randomizations. No coherent superposition of pilot and signal queries is granted.

Transferring bounded loss through the trace approximation, the actual worst-case risk of every such matched-plane decoder exceeds 0.000139. This lower bound applies even with a perfect collective quantum processor after the stated attenuation.

## TPS1043D · PROVED · Constructive upper bound with paid pilots

In the reference the partner pair has vacuum probability 1−d after loss, otherwise one electron. The balanced count difference Z at setting β has mean A cos(α−β) after known phase correction, A=d√3/2, and E Z²=d. Its local quadrature Fisher information A²/d=3/5 exceeds the matched value, but the following global construction is needed because α is unknown.

Use 50000 slots per arm, including the pilot arm. In each arm spend 4000 slots per quadrature for an initial direction, normalizing the two sample means and using any unit fallback. Hoeffding for range two bounds the probability of either mean missing by more than 0.1 by 4 exp(−20)<10^−8. Otherwise the residual angle u from the rough direction has |sin u|≤√2·0.1/A<0.21 and is acute, by distance to the estimated ray.

Set β to the rough direction plus π/2 for the remaining 42000 slots. Let X be the new mean divided by A. Conditionally E X=sin u and Var X≤v=d/(42000 A²). Add arcsin of X clipped to ±0.4 to the rough direction. On the good initial event the squared angular error expectation is at most v/0.84 by the Lipschitz bound. Its signed bias in absolute value is ≤v+10·10^−15: clipping changes the linear Taylor term only when |X−sin u|≥0.19, of probability at most 2 exp(−42000 A²·0.19²/2)<10^−15. The linear coefficient is below two and |X|≤1/A<2. The second derivative of arcsin has magnitude below one on the clipping interval. No wrap occurs on the good initial event. On failure bound the wrapped error by four.

Subtract arm estimates. The two wrapped arm errors are independent in the product reference. Chord loss is bounded by the square of their difference, so the physical worst-case risk is at most

    2(v/0.84+16·10^−8)+2(v+4·10^−8+10·10^−15)²+4·10^−15 < 0.000095.

Thus one shaped line capture plus memory beats every specified matched-plane decoder with the same total slots, attenuation and count allowance. No independent-copy assumption is made on the actual stream.

## Scope and open costs

The advantage is over the emitted plane, not over arbitrary optimized two-mode receivers: the partner receiver itself uses two modes. It uses a known high carrier and a different waveform. It is a thermal reference mechanism inside a quasifree model and is not a non-Gaussian witness. The relative phase is imprinted on a supplied memory. The direct Markov switch has the separate-moment issue of 1036. Finite action does not settle transport, source initialization, bandwidth, or delay-line costs. Next test a common causal filter and a common control ceiling at this finite risk gap. No closure of the hardware gate or assertion of novelty.
