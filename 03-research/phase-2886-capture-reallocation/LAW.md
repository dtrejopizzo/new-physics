# Reallocating weak capture erases a fixed-transfer advantage
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two tasks](../phase-2885-contrast-circle/LAW.md), [finite window](../phase-2882-uniform-design/LAW.md). Reopen 2885-7 by changing the empty rows before measurement. Keep the original physical discrimination target, not a renormalized contrast threshold.

## CR2886A · CONDITIONAL · Budget
Use CC2885A's preparations, known gate and filled analyzer P. Keep the sharp aperture of UD2882R, two rows, vacuum completion, KK*≤.8I, signal trace .195 and one fixed device for both tasks. Permit a different transfer matrix within these bounds. Choose the orbital phase so P is the real transverse Pauli matrix. This relabeling leaves population inputs and row budgets unchanged. Retain null records. Task-specific decoding remains permitted. No extra command shape constraint is assumed.

## CR2886B · PROVED · Empty device
Set u=.010, v=.024, l=.161. Use signal rows (√u,√v) and (0,√l) in that phase convention. Thus the coherent click has rank-one effect and the population click has effect l times the second orbital projector. The trace is u+v+l=.195. Append a zero spectator column to obtain C and use the exact dual restriction K=C D⁻¹ W*Q from UD2882R. Then KW=C and tr KK*≤.195/(1−δ)<.795, below even the old full-line top squared row norm. This respects both operator and total row costs, with the same vacuum completion. The two tabulated clicks and no click exhaust the empty law.

## CR2886C · PROVED · Discrimination and direct risk
The two binary inputs shift the coherent probability from (u+v)/2 by ±√(uv). The population click is invariant and the null shift is opposite. Total variation 2√(uv) exceeds √(.005·.19), the original filled contrast. For a diagonal population p the second click has probability lp. Its frequency divided by l is unbiased with variance p(1−lp)/(Nl), bounded by p/(Nl). Clipping to the parameter interval cannot increase squared error. Use the same 90000 population and 10000 binary trials as CC2885F. These upper bounds alone would not order optimal population risks.

## CR2886D · PROVED · Exact population simulation
Let q₀,q₁ be the actual filled four-cell laws on the first and second orbital, in order double, vacuum, positive single, negative single. With U=.005,V=.19,a=.79 the nominal laws are

    (0,1−a−U,(a+U)/2,(a+U)/2),
    (aV,(1−a)(1−V),(a+V−2aV)/2,(a+V−2aV)/2).

Every entry is within 3ε for ε=10⁻⁹ by UD2882Q: double increases by at most ε, total trace by at most 2ε, and each single expectation changes by at most ε before subtracting double. These formulas use P transverse to physical z.

On a coherent click draw a synthetic word from c=(0,0,1/2,1/2). On no click draw from n=(q₀−uc)/(1−u). On a population click draw from h=(q₁−vc−(1−v−l)n)/l. Both sum to one. The double entry of n is nonnegative by positivity, and all other entries and the entire numerator of h are positive by F. Substitution reproduces q₀ and q₁ and hence every diagonal mixture by affinity. Independently repeating this state-independent kernel reproduces any population sample size. Every decision procedure on those filled records can therefore be matched. This uses known endpoint laws for simulation. The direct estimator in C does not require them. No common kernel for coherent and diagonal tasks is asserted.

## CR2886E · PROVED · Sharp rare-population cost
For any fixed empty measurement with signal trace budget τ≤.195, refine by number and let the click effects on the incident pair have diagonal densities f,g with respect to their trace measure. Their total integrated trace is ≤τ. The null flag has probability ≥1−τ. Then

    lim_{p→0+} p J(p) = ∫_{f=0} g =: L.

Indeed the null contribution vanishes and p(g−f)²/[(1−p)f+pg] tends to g on f=0 and zero otherwise. For p≤1/2 it is bounded by f+g. Any unrefined measurement has at most this limiting upper bound by Cauchy. Positivity forces zero off-diagonal entry on f=0. For the transverse binary pair the total variation including the null flag is at most the integrated absolute click probability difference, bounded by ∫_{f>0} 2√(fg)≤τ−L. Thus absolute contrast plus the limiting rare coefficient cannot exceed τ. For every desired contrast d in [0,τ], choosing u=v=d/2 and l=τ−d saturates both bounds, with the same finite-window construction. This sharp endpoint law does not by itself order finite-p risk.

## CR2886F · NUMERICAL · Exact controls
[Replay](checks/control.py) gives total variation floors .030983 versus .030822 at six decimal places. The worst and prior mean squared risk ceilings for C are 553 and 277 in billionths. The [output](experiments/control.txt) also bounds the residual numerator in D. The first exploratory slack .004 failed for the vacuum cell. The corrected strict common lower bound .001 follows by rational subtraction, with the vacuum residual above .001337. The protocol was unchanged.

## CR2886G · NO-GO · Meaning
The finite joint-task advantage of CC2885 does not survive this permitted change of empty capture. It remains valid at its original fixed transfer. Neither device is claimed optimal over all priced controls. A stronger question is whether one common positive postprocessing reproduces the entire filled count experiment for arbitrary coherent inputs under the same trace budget. That would compare all classical decisions without even knowing which task is being scored.
