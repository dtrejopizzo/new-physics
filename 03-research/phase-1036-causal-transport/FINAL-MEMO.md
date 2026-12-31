# CLOSED · Causal dot emission and a transfer-domain boundary

## Record check

[1035](../phase-1035-compact-source-leakage/FINAL-MEMO.md) route 1035-2 reopens with [085 CACT1](../phase-085-capture-action/FINAL-MEMO.md) and [258 CSC1](../phase-258-causal-source/FINAL-MEMO.md). Retain [1033](../phase-1033-absolute-transport-frontier/FINAL-MEMO.md) and [1034](../phase-1034-duration-transport-law/FINAL-MEMO.md) notation. [Design](DESIGN.md), [search](bibliography/), [checks](checks/causal.py), [receipt](experiments/causal.txt). The transfer-domain extension follows from inspecting the causal diagonal. Priority OPEN.

## CAT10361 · PROVED · Exact waveform and sea response

In dimensionless time let g be the unit time envelope of the outgoing packet in CSL3, compactly supported on the length H interval. Use the scalar CACT1 dynamics with zero detuning and coupling

    F(t)=∫_{−∞}^t |g|²,    w(t)=1−p F(t),    b(t)=−√p conjugate(g(t))/√w(t),    0<p≤1/2.

The schedule is known before the unknown phase. Integrated action is −log(1−p). The homogeneous propagator from s to t is √(w(t)/w(s)). Thus the outgoing column is √p g, the final memory row on the line is the adjoint of −√p h with h=√(1−p)g/w of norm one by substitution in F. The memory amplitude is √(1−p). The line-to-line map is I+K with

    K(t,s)=−p g(t) conjugate(g(s)) 1_{s<t}/w(s).

These identities follow by integrating the scalar equation. Flux conservation and backward solution with the output prescribed give a unitary. This is a causal wide-band Markov source including the incoming sea. The phase is encoded on the retained memory after preparation. Reading that memory jointly with an earlier output may require separate storage. No real-time analyzer is assumed.

## CAT10362 · PROVED · Transfer estimates

Write M(g)=∫|x||ĝ(x)|² dx. By Plancherel the integral of ||g(·+r)−g||² dr/r² equals C M(g), with C=∫|exp(iu)−1|² du/u² finite positive. The same identity on kernels translating t,s together gives C times the squared kernel integral weighted by |x−y| in the operator Fourier representation. These identities hold also at infinity by Tonelli.

For a unit envelope of finite M=M(g)>0,

    ||g||₈ ≤ C₁ M^(3/8),    sup_t |F(t+r)−F(t)| ≤ min(1,C₂(M|r|)^(3/4)).

Indeed split frequency at M and then into dyadic shells up to infinity. On a band of length O(B), Fourier Cauchy–Schwarz bounds the sup norm by O(√B) times the L² norm. Interpolating by integrating the eighth power gives the factor O(B^(3/8)). Above M each shell has L² norm at most √(M/B), giving a convergent geometric series. Hölder on the time interval gives the second claim.

For m=g/w the difference m−g has L² norm O(p) and first moment O(p² M): the multiplier 1/w−1 has size ≤2p and increments ≤4p times those of F. Apply the difference identity to the product. The squared increment majorant min(1,(M|r|)^(3/2)) integrates against dr/r² to O(M). Consequently M(h−g)=O(p² M) and M(h)=M(1+O(p)) by the weighted triangle inequality. Joint translation of K leaves its step unchanged. Expanding the difference of g and m factors and discarding the step in the upper bound now gives

    ∫∫ |x−y| |K̂(x,y)|² dx dy = O(p² M).

All constants are independent of pulse duration and shape. This also controls the occupied price since occupations are at most one.

## CAT10363 · NO-GO · Separate frequency moments

For a continuous nonzero g choose a subinterval where its modulus is bounded below. Translating t alone by small r>0 moves the causal boundary across a strip of area at least a fixed multiple of r in that square. On this strip the kernel difference is bounded below in modulus by a positive constant times p. The preceding difference integral diverges logarithmically or faster. Translating s alone gives the same obstruction. Thus both separate first absolute moments of the line scattering kernel diverge. Smooth control endpoints do not cure this instantaneous response. The original PRC1 domain with weight |x|+|y| excludes this source even though both endpoint transfer prices are finite. The CSL3 time envelopes are continuous by the chart Gaussian decay and the smooth compact truncation.

## CAT10364 · PROVED · Extension and matching frontier

Use the explicit larger domain U−I Hilbert–Schmidt with finite symmetric transfer S, rather than assuming separate frequency moments. In this domain the signed net transport integral with weight (x−y)N(y) is absolutely convergent. For bounded clipped energy labels the trace-class diagonal convention of PRC1 gives this same expression with clipped differences, by equality of the two marginals of |U−I|². Dominated convergence gives the net transfer limit. This does not assert existence of separate absolute individual energy traces. ATF1–3 use only equal kernel marginals, cut crossings, the atom first moments controlled by cuts, and the bounded thermal derivative. Those arguments are unchanged. In particular under either price the memory column and incoming row have the same squared norm 2q+O_k(e) and the rescaled moment estimates of DTL2 hold. The compact-support converse CSL2 therefore extends to this domain.

For the CSL3 construction M=O(a), a=e/(2cq), and the spectrum outside |x|≤1/L² contributes o(a) to M. The incoming row vacancy fraction is ⟨h,Vh⟩ in frequency notation, equal to 1/2+O_k(M) by the bounded thermal slope and CAT10362. It varies continuously with p. The final memory vacancy p⟨h,Vh⟩ equals the prescribed q for some p between q and 3q for small e by continuity, and any such solution satisfies p=2q(1+O_k(M)). The two memory legs give S cost p(M(g)+M(h))/2. Their occupied P cost is p M(g)+p∫|x|N(x)|ĥ(x)|²dx. Outside the shrinking neighborhood the h moment is o(a) by CAT10362, while N=1/2+o(1) inside. Adding the line cost yields

    S=p M+o(pa),    P=(3/2)p M+o(pa).

Consequently the strict construction slack in CSL3 covers all scattering costs. The outgoing column is exact, so its leakage is unchanged. The full ATF3 estimates control the readout covariance and memory coherence without assuming a bare added electron.

For τ=aH diverging with τ=o(L), fixed k>0, and log(1/ε)/τ tending to β in [0,π/2), the optimal causal-source information divided by the ideal signed J₀,₂ tends to 1−2β/π under either price in this enlarged domain. The calibrated risk follows under the same independent fresh-use assumptions as CSL4. Above threshold the impossibility statement remains. This is an ideal causal emitter result, not a finite-response implementation. Next test whether a passive auxiliary level can remove the diagonal jump while preserving capture and the full leading transport price.
