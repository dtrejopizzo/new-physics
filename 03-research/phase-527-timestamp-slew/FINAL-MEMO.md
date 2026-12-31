# CLOSED · A slew obstruction even with exact arrival records

## Record check

[526-1](../phase-526-trigger-slew-frontier/FINAL-MEMO.md) reopens for arbitrary classical use of signal time. [523-1](../phase-523-coded-energy-comb/FINAL-MEMO.md) used a whole translation cycle. Here short weighted translations price the variation of a moving measuring basis. [Search](bibliography/). Priority OPEN. Weights, speeds and polynomial bounds are post-design choices.

## TSC1 · PROVED · A weighted translation inequality

Keep TSF1 including the independent reference and fixed final port POVM. Grant the decoder the exact unwrapped arrival t and arbitrary measurable classical processing of the whole record. This includes instantaneous changes of the reported angle at no cost. Only the coherent mixer U(t) is constrained, with operator Lipschitz constant v. No joint signal-reference scattering or coherent processing after time detection. Condition on the independent reference outcome and all classical seeds, including a fixed common launch time if needed. The phase prior remains uniform.

Write g_j for the unit signal packet after any stationary isometry, as in TSF1. The arriving vector before mixing is Σ exp(ijθ)g_j(t)/√d. For weights p_l on distinct residues mod Q represented by integers l, put u_l=8πl. Translate the entire conditional score integral by t→t+u_l. Keep the decoder evaluated at t+u_l but replace the mixed amplitude by

    Σ exp(ijθ−2πi n_j l/Q) U(t)g_j(t)/√d.

Changing the mixer costs at most v|u_l| in global L² norm. Removing residual packet translation costs at most w|u_l|/2 by Plancherel, since c_j u_l=2πn_j l/Q and different cells have disjoint spectra before U. Both signals are normalized globally. The difference of event probabilities is at most the vector error by pure-state trace distance. This step does not differentiate any classical decision rule.

At fixed t and port write a_j for the frozen output amplitude including 1/√d and put S=Σ|a_j|². The integral of S is one. For general fixed port effects one may use the finite positive matrix measure of their matrix elements on the d vectors. Take its density with respect to its trace and factor the positive density by its square root. Each row supplies scalar amplitudes, summed over rows with the same decoder. Equivalently use the matrix measure on time times ports with dt included. Positivity follows by testing rational complex vectors, and the factorization depends measurably on the density.

For nonzero signed difference h with |h|<d, set

    C_h(l)=Σ_j a_{j+h} conjugate(a_j) exp(−2πi(n_{j+h}−n_j)l/Q),

using valid indices only. The frequency residues within each sum are distinct by the [finite check](checks/tags.py) and reflection for negative h. Hence Σ_{l mod Q}|C_h(l)|²=Q Σ_j |a_{j+h}a_j|². For each l the uniform-prior arc score density is at most

    (S + Σ_{h≠0} sinc(h/d)|C_h(l)|)/d,

by direct integration centered on whatever angle is reported at t+u_l. Here sinc(x)=sin(πx)/(πx). Average with p_l, apply Cauchy–Schwarz over l and then h, and use Σ_{h≠0,j}|a_{j+h}a_j|²=S²−Σ|a_j|⁴≤(1−1/d)S². Integrate. With A=Σ_{0<|h|<d}sinc²(h/d), worst success conditional on joint survival is bounded above through the prior mean by

    B(p,v) = [1+√(Q A (1−1/d) Σ p_l²)]/d
             + 8π(v+w/2) Σ |l|p_l.

The inequality is uniform in all conditioned data. In particular a decoder that tries to remove every beat separately still has to use a single reported arc per event. The collision test is essential to the proof. An affine comb n_j=j would give identical differences for fixed h.

## TSC2 · PROVED · Finite speed exclusion

Use p_l=(m−|l|)/m² for |l|<m, zero otherwise, with 2m−1≤Q. Summing squares and first absolute moments gives (2m²+1)/(3m³) and (m²−1)/(3m). For m=11 and v=1/550 the full score including flagged losses is at most

    (16/25) B(p,v) + 9/(25d) < 0.321893 < 0.327108.

The [receipt](experiments/tags.txt) uses an integer square-root upper rounding and 3.14<π<22/7. At y=3.14|h|/d use the lesser of 1/y and the sinc Taylor polynomial through degree eight by monotonicity on [0,π] and alternating remainder. A preliminary degree-four bound using 3 gave 0.328691 rounded down at this speed, insufficient. The scan over triangular weights is not an optimality claim. In particular its failure at 1/500 is not an achievable score.

The [TSF2 construction](../phase-526-trigger-slew-frontier/FINAL-MEMO.md) can ignore the timestamp. Thus with its line tolerances the infimum speed for the target is between 1/550 and 1/8. This does not establish that timestamps improve the optimum, or that the former 0.02 exclusion survives. Next test whether a moving basis can exploit timestamp-dependent decoding to beat the port-only ceiling at the same speed. No universal detector or laboratory speed follows.
