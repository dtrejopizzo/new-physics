# Reconstructing through finite capture without matching gains across shapes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DR2099E–G](../phase-2099-chiral-return/LAW.md), [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [CL2080B](../phase-2080-capture-lifetime/LAW.md). Reopen 2099-5,6. The single auxiliary exchange and the loss variance bound were developed after design. Priority open.

## PF2100A · PROVED · Exact one-port control test
Time is in seconds. In the scalar passive memory of CACT1 use zero detuning, independent vacuum loss of known number rate γ and a complex drive b(t) of units seconds to the power −1/2. For a normalized target integration row f (including any conjugation) on [0,D] with zero endpoints, require amplitude √e f at D. Write
    R(t)=√e exp(γ(D−t)/2) f(t),    Q(t)=1−∫_t^D |R(u)|² du.
For absolutely continuous f and bounded controls, exact feasibility with bounds P on |b| and S on |b'| almost everywhere is equivalent to
    Q(0)>0,    ||R/√Q||∞≤P,
    ||R'/√Q − R|R|²/(2Q^(3/2))||∞≤S.
Indeed scalar integration gives the row b(t) exp(−∫_t^D (γ+|b|²)/2). Removing loss and integrating its squared modulus gives Q=exp(−∫_t^D |b|²), hence the unique drive b=R/√Q. Conversely this drive has the required propagator since Q'=|R|². Differentiate to get the last test. The integrated control action is −log Q(0). A constant pulse phase convention can be absorbed in f. This criterion permits optimizing e for a fixed row, not arbitrary multimode controllers. It concerns slew rather than strict Fourier support.

## PF2100B · PROVED · Width and loss
Put t₀=e exp(γD)<1. Sufficient budgets are
    P₀=√(t₀/(1−t₀)) ||f||∞,
    S₀=√(t₀/(1−t₀)) (||f'||∞+γ||f||∞/2) + P₀³/2.
These follow from Q≥1−t₀. Independently, an isolated target lobe of width τ with zero endpoints and unit norm needs P≥√(e/τ), S≥√(12e/τ³): the physical row magnitude is at most |b|, which is bounded by P and by S times distance to the nearer end. Integrate the squared tent. The drive vanishes wherever the target does. Thus for fixed e and bounded γD the powers of τ in the sufficient bounds are necessary on scaled smooth lobes. If storage continues beyond the pulse use the actual D in A, including all waits until the chosen read time.

## PF2100C · CONDITIONAL · Physical count model
Keep DR2099A's preparation, loading, propagation, sign toggle and splitter. Implement each active packet selection by an independent one-port capture before mixing. Apply A also to each bypass packet, choosing the same known power e and common terminal time. Use independent vacuum environments and no excitation in unused inputs. By row normalization and CAR each stored annihilator equals √e times the selected ideal mode plus √(1−e) times an independent vacuum mode. Thus the measured modes are equivalent to equal pure loss after passive mixing: rotating the vacuum completions preserves their joint vacuum. This also commutes with the independent random sign. If the terminal count efficiency is uniform and known, absorb it into e for the statistics below. Unpriced elements are the upstream preparation, switching, balanced mixers and their phase standards. No assumption of equal unknown phase visibility between distinct filter pairs is needed.
For a balanced pair difference D₁₂ and spectator occupation n₃, attenuation multiplies the expectation of D₁₂ by e and of n₃ D₁₂ by e². After the balanced rotation the squared ideal difference is the indicator of exactly one occupied member. After thinning, the chance of exactly one detection from two occupied members can equal 2e(1−e), exceeding e. Uniform second moment bounds allowing double occupancy are 2e and 2e², or 1 and e if smaller. For the private-sign weighted record the same bounds hold. The variance bound used in G is specified below.

## PF2100D · PROVED · Transferring the calibration
Write a=⟨α,h⟩, d=⟨β,k⟩, z=⟨α⊗β,Ψ⟩, z₀=⟨α⊗k,Ψ⟩. Fix known filters with |a|,|d|,|z| bounded below by positive constants (only a lower bound on |z| is known). Let g≥1/2 be the unknown phase visibility for this pair, stable across its settings and blank. The pair (α,k) can have a different visibility. Use moments divided by the known capture powers in C. By DR2099E and direct contraction of the untagged source hopping,
    H=gx[(1−r)a+r z₀],   U=gx r conjugate(d) z,
    T=xb z,   V=gb d,   T₀=xb z₀.
Here b now denotes the blank coherence of CC2098, with |b|≥B>0. In H the spectator is traced against its entire free bra k, independent of the selected β because its unused ports are traced too. T₀ is the exchange statistic of the auxiliary pair. It is invariant under its own output sign since the middle mode enters only by occupation. Consequently
    UV=g²r |d|² T,    x=[H/g−r g d T₀/V]/[(1−r)a].
This second equation uses only the selected pair's g. It divides by neither x nor T. At T=0 the first identity alone does not determine g, but then x=0 due to the overlap and reference floors. The extra filter setting measures the collision contribution to H even when the original return vanishes.

## PF2100E · PROVED · Stability and cost
For two feasible parameter sets with maximum moment discrepancy δ including p,r, the product identity bounds |g−g'| |x|≤Cδ by subtracting UV/r and using |T|≥B|z||x|. The constant depends on the stated floors, splitter and occupancy bounds. In the inverse for x, changes in g multiply H or T₀, both bounded by a constant times |x|. All remaining divisions have fixed positive floors. Changing g first while holding the unprimed moments fixed and then changing the moments thus gives |x−x'|≤C'δ, including the zero case. The target diagonals follow from p.
Allocate m=floor(N/10) per group. Measure H,U together in two signed quadratures, T in two, V on two blanks, T₀ in two signed auxiliary settings, then count port 1 on and off with port 3 on the blank in the original k basis for r. Use independent repetitions and divide the first-port difference by the appropriate known eηu² to infer 1−p. Each score mean has RMS O(1/(e√m)) after the known scaling by C. Fit the closest feasible moment vector using finite 1/N nets as in TA2095D (one may relax the overlaps to bounded complex disks with the stated floors). The trace norm RMS is O(1/(e√N)), capped by a constant. For fixed e this matches the phase lower order of DR2099E even if the apparatus has unequal visibilities across pairs. No matching lower order in e is claimed.

## PF2100F · PROVED · An entangled zero-return example
Use DR2099D's two and three lobes with temporal shape √(8/(3τ)) sin²(πt/τ) on each interval of length τ and zero outside. These are C¹, sufficient for A, and the spatial plateau construction extends directly to such packets with separated supports. Choose the first lobe on each active lead as α and β. Then |a|²=1/2, |d|²=1/3, |z|²=1/6. The original return is zero and z₀ happens to vanish for the exact example. D does not use that prior. Load all captured envelopes inside D≤4τ including gaps, with equally smooth single-lobe bypasses. For γD≤.15, γτ≤.05 and e=.4, B gives sufficient control budgets
    P=1.55/√τ,    S=7/τ^(3/2).
Indeed ||f||∞≤√(8/(3τ)), ||f'||∞≤π√(8/3)/τ^(3/2) for every required row including k. At given P,S choose τ at least max((1.55/P)²,(7/S)^(2/3)), while respecting the two upper loss constraints. For D=4τ it suffices that γτ≤.0375. This is a dimensioned feasibility window, not an experimentally measured switching speed.

## PF2100G · NUMERICAL · Finite budget
At N=100000, m=10000, q=1/2 and e=.4, the complex U RMS from the uniform second moment bound is at most .05. Indeed each quadrature divides by 2q e², and C gives total MSE ≤1/(m q² e²). This is one moment, not a bound of .05 on reconstructed state error. The inverse depends on B and overlaps. The first arithmetic draft used the single-occupation variance and was revised for double occupancy.

## PF2100H · NUMERICAL · Replay
[Checks](checks/control.py), [output](experiments/control.txt). Outward rational roots, π<22/7, exp(.15)≤1/.85 and real transfer fixtures. Independent priority and device audit open.
