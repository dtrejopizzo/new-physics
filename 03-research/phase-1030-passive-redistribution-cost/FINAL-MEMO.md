# CLOSED · Net work controls positive-orbital redistribution

## Record check

[1029](../phase-1029-positive-source-optimum/FINAL-MEMO.md) routes 1029-1 and 1029-2 reopen with arbitrary mixing outside the exchange plane. Keep [1028](../phase-1028-thermal-source-rotation/FINAL-MEMO.md) and [1026](../phase-1026-loss-reservoir-frontier/FINAL-MEMO.md) conventions. [Design](DESIGN.md), [search](bibliography/), [checks](checks/transport.py), [receipt](experiments/transport.txt). The integrated primitive estimate and continuum domain were selected during analysis. Priority OPEN.

## PRC1 · PROVED · Nonnegative transport cost

On the direct sum of the memory atom at zero and the positive half-line with Lebesgue measure, use energy multiplication x on its maximal graph domain. The initial vacancy V is zero on the atom and the thermal vacancy of TSR1 at x>0. Keep negative energies unchanged. Prepare with a number-conserving one-particle unitary U=I+K where K is Hilbert–Schmidt and

    ∫∫ (x+y)|K(x,y)|² dx dy < ∞.

Integrals include the atom unless restricted. This permits infinite rank, all finite rotations of finite mean energy packets, and no uniform bound on the Hilbert–Schmidt norm. Passive here means linear mixing without creation operators. External work can be needed. Encode phase by rotating memory after preparation. Keep fixed memory vacancy q and port excess energy ≤e as in PSO1. The matched loss and detection model are unchanged.

For bounded spectral bins define integrated occupation changes by the diagonal of the covariance difference. More explicitly UVU*−V=V(K+K*)+[K,V]+KVK*. The first and last terms are trace class, K+K*=−KK*, and the commutator has zero spectral diagonal in the following sense. For a step approximation of V on spectral cells its same-cell blocks vanish. In the continuum we use the trace of the trace-class part against energy multipliers, equivalently the limit of the diagonal changes computed with stepped V. This is a relative work convention, not a trace assertion about a general Hilbert–Schmidt commutator. For finite-rank K it agrees with the ordinary integrated diagonal by cyclicity for bounded multipliers and energy truncation. Uniform approximations of V converge in the stated prescription by weighted integrability. Hence outgoing minus incoming vacancy density is ∫(V(y)−V(x))|K(x,y)|²dy. Its integral vanishes because K*K=KK*, so excess port charge equals q=∫_{y>0}V(y)|U(0,y)|²dy.

Put G(x)=∫₀ˣ V(t)dt and D(x,y)=G(x)−G(y)−V(y)(x−y). The total excess energy is exactly

    E=∫∫ x(V(x)−V(y))|K(x,y)|² dx dy
     =∫∫ D(x,y)|K(x,y)|² dx dy.

The difference integrates to zero by equal incoming and outgoing squared kernel marginals applied to xV(x)−G(x). Convexity gives D≥0 including the atom where zero is a valid subgradient. Thus for f(x)=U(x,0) on the positive line,

    ∫ G|f|² ≤ E ≤ e,      ∫ |f|² = 1−|U(0,0)|² ≤ 2q.

This is a net energy bound even when occupied orbitals are rearranged in both directions.

## PRC2 · PROVED · Uniform control of the rest of the unitary

For positive x,y, D(x,y)≥x|V(x)−V(y)|²/8. For k=0 this is immediate. Otherwise tV'(t)≤1 by the logistic formula. On [x/2,∞) the slope is ≤2/x. Write Δ=|V(x)−V(y)|. The segment starting at x of length xΔ/4 toward y lies before y by the slope bound, and |V(t)−V(y)|≥Δ/2 throughout it. Integrate to obtain the claim. At y=0 use G(x)≥x/2. Consequently

    ∫_{x>0} x ∫ |[U,V] (x,y)|² dy dx ≤ 8e.

Let l be the outgoing port-memory vacancy column before attenuation. Since UVU*−V=[U,V]U*,

    l(x)=−V(x)f(x) conjugate(U(0,0)) + r(x),
    ∫ x|r|² ≤ 16qe,      ||r||₂ ≤ 2√(2q).

Indeed the remainder multiplies the positive-input part of the memory row of norm ≤√(2q), using the weighted kernel bound and ||[U,V]||≤2. With Q the unit aperture Fourier restriction, splitting at e and 1/4 gives ||Qr||=O(√e). The first piece costs O(√(eq)) by its width, the middle O(√(qeL)) by weighted Cauchy–Schwarz, and the last O(√(qe)) by Plancherel.

The local port covariance changes by o(q) in operator norm uniformly. On output x below √e use ||Q 1_(0,√e)||≤e^(1/4)/√(2π) by the Fourier kernel and the contraction difference bound. Above √e the weighted Hilbert–Schmidt estimate bounds the remaining norm by √8 e^(1/4). Right multiplication by the unitary and restriction do not enlarge either bound. The independent matched loss only reduces the perturbation. This excludes arbitrary accumulation of local distortion as rank increases.

## PRC3 · PROVED · Sharp source amplitude and equality

On B=[e/q,1/4] put W=∫_B V²/G. Since x/2≤G≤xV,

    0 ≤ V²/G−V/x = (xV/G)(G/x)' ≤ 2(G/x)'.

Integration shows W=Lh+O(log L) uniformly in temperature, with h as in TSR2. The omission of [e,e/q] costs at most log(1/q). Thus the vacancy column on the aperture is a constant plus O(√e) in L², with constant

    A=−conjugate(U(0,0)) ∫_B Vf /√(2π),    |A|² ≤ eW/(2π).

Indeed apply PRC2 to the remainder. For the main term use the norm bound below e/q, the energy bound above 1/4 and the exponential difference estimate of PSO2 on B. Weighted Cauchy–Schwarz with G gives the displayed ceiling.

For leading equality it is necessary and sufficient that √(G/e) f on B approach V/√(GW) up to global phase in L². The latter vector is unit, the former has norm ≤1 and |U(0,0)| tends to one. The distance identity proves the equivalence. In particular saturation forces the entire transport cost outside the memory-to-B transitions to be o(e). Large mixing within almost degenerate energy regions is not excluded by that statement.

## PRC4 · PROVED · Collective and calibrated conclusion

With fixed matched transmission η>0 and known temperature in a bounded range, the supremum over this class has the same leading value as PSO3,

    J_D ∼ (2η/π) e L h F_k(q,D).

For one mode use the exact TSR3 charge block with cross column √η Ql and the PRC2 covariance error o(q). The additional squared coherence term O(eL) is also o(q). On square roots the replacement error is O(√(e/q)), negligible against √(e L F_k) for diverging D by TSR4. At bounded D use the positive RAF1 and TVC3 floor to reduce the error to O(√e). Thus uniformly the information is 4η|A|² F_k+o(e L F_k), proving the equality criterion above. The TSR2 exchange belongs to the class and attains the leading bound.

At infinite D the same leading result holds for the full aperture. In the LRF2 finite-bank proof the variance is O(eL), mean 1−q and tail-pair error O((eL)²/q⁸)=o(eL). The block inverse perturbation is o(q) by PRC2 and the column norm O(√(eL)). The proof extends to local records by CAI2 and to products by additive directional derivatives. For prescribed independent preparations the balanced signal and pilot risk is asymptotic to 4/(N J_D) when N J_D diverges, using CSP3 and CAI3. No finite-shot practical gain follows.

The result concerns positive-energy, number-preserving linear optics with the stated finite-work domain. It does not price the full apparatus or include negative-energy holes. Extending the same convexity proof directly to both signs fails because memory vacancy zero is below the thermal vacancy immediately to its left. Next test if spectral access below the chemical potential permits extraction of preparation work from the initially pure memory and invalidates a net-work-only comparison.
