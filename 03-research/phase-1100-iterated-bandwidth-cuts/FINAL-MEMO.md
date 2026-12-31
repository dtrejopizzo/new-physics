# CLOSED · A bandwidth-time bound from successive moving cuts

## Record check

[1099 BLB2–3](../phase-1099-bandlimited-ladder-barrier/FINAL-MEMO.md) construct one moving graph. [1094 SLC3–4](../phase-1094-slew-limited-clock-code/FINAL-MEMO.md) bound slew and compile independent links. Here each graph error is charged only to probability reaching its boundary. [Search](bibliography/) incomplete. [Checks](checks/) cover finite bookkeeping. Priority OPEN.

## IBC1 · PROVED · Joint lower bound

In the BLB1 interval convention let B≥0 depend on L=log(1/δ). Keep fixed global amplitude and first derivative caps on laboratory tridiagonal entries, a fixed input cutoff and the SLC1 one-wait model. Time and angular frequency are dimensionless in ground units. Leading gain requires

    T = Ω(L²),       (1+B) log(1+T) = Ω(L log L).

Hence polynomial time in L requires B=Ω(L). Even the [1098](../phase-1098-uniform-order-control/FINAL-MEMO.md) envelope exp(O(√(L log L))) requires B=Ω(√(L log L)). Both necessities hold for the single cosine profile as well as independent links. Constants are asymptotic, not hardware specifications.

## IBC2 · PROVED · Local residual estimate

Choose N=floor(η L/3) with η sufficiently small for the finite-support obstruction in SLC3. At every cut n between N and 2N use the same BLB2 order

    m=floor(N/[4(1+C B)]),

where C is the derivative constant there. First suppose m≥1. The graph map X has support between low columns n−m+1 through n and upper rows n+1 through n+m. Its residual R vanishes on columns ≤n−m−1: only multiplication on the right by the low tridiagonal block can extend the column support by one. The BLB2 norm bound is uniformly

    ||R|| ≤ C_g(m+1)(C_g/N)^m ≤ exp(−m log N/2) = ρ

for N sufficiently large since m+1≤2^m. Constants do not depend on B.

Let P(t) be the orthogonal projection onto the graph of X and Q=I−P. For the exact Schrödinger solution ψ put r(t)=||Q(t)ψ(t)||. Then

    r(t) ≤ ∫₀ᵗ ρ ||1_{j≥n−m} ψ(s)|| ds.

Indeed write Pψ=(y,Xy), y=(I+X*X)^(-1)(ψ_low+X*ψ_high). The map extracting y is contractive and acts identically on the untouched low columns, without mixing them with the rest. Therefore the norm of y on j≥n−m is bounded by the displayed boundary norm of ψ. Differentiating P(y,Xy)=(y,Xy) at fixed y gives P'(y,Xy)=Q(0,X'y), where Q acts on the indicated pair. The graph equation gives

    Q H (y,Xy) − i P'(y,Xy) = Q(0,Ry).

In the derivative of r² the diagonal blocks contribute zero by self-adjointness and Q Q' Q=0. The cross term thus has absolute value ≤2r ||Ry||. Integrate first for √(r²+ε²) and take ε down to zero. Initially r=0 by the fixed input cutoff. Finite truncations above 2N+m+2 suffice throughout, with the same graph coefficients, and strong convergence as in BLB3 passes the inequality to the ladder and inert references. Since the graph has no component above n+m, the output tail beyond that cut is bounded by r. This last localization is what a single global Gronwall estimate omits.

## IBC3 · PROVED · Iteration

Use cuts n_i=N+(i−1)(2m+1) through 2N inclusive, with count h=1+floor(N/(2m+1)). The next input threshold n_(i+1)−m equals the preceding output threshold n_i+m+1. Starting with unit norm, integration h times bounds the final tail at every time up to T by

    (ρ T)^h / h!.

Here hm≥N/3 and n_h+m<3N. If log(1+T)≤m log N/4, the tail is at most exp(−N log N/12)=o(δ). Resetting the tail as in SLC3 then gives a protocol below cutoff ηL with the same leading gain, contradicting CES2. Thus log(1+T)>m log N/4. When m≥1 the floor is at least half its argument, proving the product bound. When m=0 one already has 1+B≥cN and SLC3 gives log(1+T)≥c' log N. This completes IBC1.

## IBC4 · PROVED · Matching polynomial threshold with independent links

There are controls with B=O(L), T=O(L²) and the fixed positive amplitude and slew caps of SLC1. This is a preparation result under the BLB1 global-extension convention, with an unrestricted decoder. It does not require an exactly time-limited bandlimited function.

Start with the O(L) gates on links j≤C₀ L in SLC4. Put r=ceil(4L). Replace each unit-area pulse envelope by the convolution of a normalized centered box of width A L and r normalized centered boxes of width 2. Translate the support into its slot of length A L+2r. The sup norm is ≤1/(A L), and the derivative sup is ≤1/(A L) by differentiating a width-two factor (total variation one). Multiply by the angle of magnitude ≤π and modulate by the appropriate complex carrier with the absolute laboratory phase. This gives exactly the intended interaction-picture gate before filtering. Choosing fixed A large gives strict slack in both caps even after including the carrier. Slots are disjoint and total time is O(L²).

Truncate each envelope transform to angular frequencies |ξ|≤4 before modulation. For |ξ|≥4 the original transform has magnitude bounded by |ξ|^(−r) from the r sinc factors. The omitted sup amplitude and derivative are bounded by a constant times 4^(2−r) by Fourier inversion. Remodulation and summation over slots cost only polynomial factors in L. The resulting global waveform per link has strict support in |ξ|≤2C₀ L+5, respects both caps everywhere, and differs in integrated operator norm on the preparation interval by O(poly(L) 4^(−r))=o(δ). Here the tridiagonal row sum controls operator norm. Duhamel comparison preserves leading gain. The filtered tails do not imply exact spectral support of the output state. The integrated absolute drive remains O(L), so the weighted Dyson argument of SCD3 also preserves the mean waiting energy order.

## Decision

This resolves the minimum bandwidth order for polynomial preparation in the independent-link model. For one scalar profile, polynomial time is still unproved. At intermediate bandwidth the product converse need not be sharp. Next test whether indirect resonant link controls attain it without violating the global bandwidth convention. No source, measurement timing, or priority clearance is implied.
