# CLOSED · Work of the discarded field

## Record check

[CAL1–3](../phase-127-causal-loading/FINAL-MEMO.md), [search](bibliography/). The switching term reopens 127-1. Priority OPEN.

## SWK1 · PROVED · Relative energy convention

For a single switch take the direct sum of one level at ε and the full line of phase 126, using frequency as energy. Let U be CAL1 scattering in free coordinates and K=U−I (remove carrier phases in the rotating frame). Below K and [h,K] are Hilbert-Schmidt. In the energy representation including the discrete atom, define transition measure μ by |K(out,in)|² times product spectral measure, writing a for incoming and b for outgoing energy. Its marginals coincide since K*K=KK*. The joint measure is finite with second difference moment ||[h,K]||²_HS.

Use the limit of net outgoing minus incoming diagonal populations weighted by clipped energy h_R=max(−R,min(h,R)). Specifically for diagonal occupation g the redistribution is K g K* minus the diagonal loss with density g times the incoming marginal. This follows by expanding U g U* and using K+K*=−K*K on diagonal blocks. For precision, with simple spectral bins and occupations constant per bin the compressed difference on each bin is trace class by that identity and its trace gives exactly this redistribution. Bounded uniform simple approximations to g and h_R then converge in the integral by finite mass. Taking R to infinity gives

    Wsw = ∫ (b−a)g(a) dμ

by Cauchy-Schwarz and dominated convergence. This specifies the regularization without a trace of the infinite sea.

For g=F subtract G(b)−G(a) where G′=F. This integrates to zero by equal marginals, first clipping the primitive and then using its Lipschitz bound. Monotonicity and |F′|≤1/4 give

    0 ≤ Wsw ≤ ||[h,K]||²_HS / 8.

Changing the initial level occupation arbitrarily adds zero because its outgoing field column is real in rotating coordinates and has even frequency density about ε. The next argument treats all captures jointly to retain bath correlations.

## SWK2 · PROVED · Joint switch bound

Use one common bare h with four discrete energies fixed at their carriers throughout capture. Isolated ramps commute with occupations and are accounted separately by CAL3. The single joint K is the sum of four disjoint kernels. The preceding transition argument applies directly to this sum, including the four independent occupation corrections. The commutator kernels have disjoint supports as shown below, so their squared norms add. This suffices for the total bound without decomposing the work into individual field traces. Release uses independent fresh lines with levels at zero. Even if M is correlated, energy is additive on separate leads and only the marginal occupations enter.

For either pulse orientation write A=∫β²=ln 1000<7, α=sup β² and J=∫|β′|². In rotating coordinates the field block of K is

    −1(t>s) β(t)β(s) exp(−∫_s^t β²/2).

The cross blocks are β times survival to the end or from the start up to sign, and the level block is scalar. These give square integrable kernels. Commuting with h differentiates the field block by −i(∂t+∂s), annihilating the step derivative, and differentiates the cross envelopes by one derivative up to sign. Endpoint terms vanish. These weak identities on smooth test functions extend by graph closure on H¹. Carrier factors cancel. For the field derivative the two β′ terms have squared norms at most J each by integrating β² times squared survival on the other variable (at most one). The exponential derivative contributes at most α²A/4 since the difference of endpoint rates is at most α and the kernel squared norm is at most A. Each cross derivative has squared norm at most 2J+α²/2 by the same survival integral. Hence per switch the commutator squared norm is at most

    10J + (1+3A/4)α².

## SWK3 · PROVED · Explicit ledger

At L=40000 set a₀=6/L^(3/2), bounding |f′|. The preceding triangle of height f(x) and slope a₀ fits before x, so ∫₀ˣ f²≥f(x)³/(3a₀). Thus β²≤min(f²/δ,3a₀/f) for f>0, giving α≤(3a₀)^(2/3)δ^(−1/3)<80/L=0.002. Differentiating CAL1 gives J≤2π²/(δ L²)+α² A/2<0.000034. Reversal preserves these bounds. The six switches together cost between zero and 6(0.00034+6.25·0.002²)/8<0.00028.

Therefore for either processor the total bare work exceeds 0.92 and is below 1.39(1.2+4·0.0008)+0.00028<1.70. The released contrast gap exceeds 0.037 by CAL2. This is a common cap, not optimality over all apparatuses. Capture alone lasts 160000 thermal time units, followed by 40000 for release plus control time. Fresh leads and fair memories, ideal isolation, cyclic zero-energy processing and no controller dissipation are assumed. Next compare a direct thermal preparation at this enlarged budget and test whether coherent storage is necessary.

## SWK4 · NO-GO · Work alone cannot protect the separation

As a post-design control allow a larger carrier range at the same work and time caps. Tune M directly to ±ln 5 for two consecutive CAL1 captures, return to zero and release identically. Each ideal occupation differs from one half by 1/3, so the stored contrast lies within 2(δ/3+π/(2L))<0.001 of 2/3 by the same spectral estimate. Delivered contrast exceeds 0.664 while the quartic construction gives at most 0.648+10·0.0008=0.656. Releveling and switching together cost below 2(2/3+0.001)+0.00028<1.34 since ln 5<2. This quadratic rival needs fewer windows and no auxiliary storage. It refutes an advantage for this protocol based solely on the upper work and duration budgets. A fair test must now constrain frequency access including modulation sidebands.
