# A common geometric deficit through collisions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PS1908A](../phase-1908-passive-stability/LAW.md), [BS1906B](../phase-1906-blind-spectrum/LAW.md). Post-design refinement uses unused projection weights to replace the minimum cost by the third cost.

## RC1909A · PROVED · Receiver-independent comparison
Keep the passive disk, spin flip J and either objective f of PS1908A. Let H=2B≥0 have ordered costs b₁≤…≤b₄≤M, with M>0. Set R=(H+JHJ)/2. For a scalar function F write S_F(H) for the half sum of F on the lowest two costs and D_F=S_F(H)−S_F(R). Take F(t)=f(p+t) and Δ=S_F(H) minus the passive supremum. Suppose b₃>0 and on [0,2M] use positive constants m≤−F′≤L and h≤F″≤H₂. This includes Fisher for p>0 and entropy for cr<p. At cr=p and b₁>0 use [b₁,2M] instead. Then

    D_F/(1+C) ≤ Δ ≤ D_F,
    C = L [1/√(h m b₃) + M/(m b₃)].

Indeed R has a real orthonormal eigenbasis in J coordinates. Align the two lowest real axes via BS1906B. Their H Rayleigh quotients equal the corresponding R costs, so S_F(R) is attained on H. This gives the upper estimate.

For the converse take the weighted informative wedges of PS1908A with normalized cross vector x, q_i its eigenline probabilities, z the logical product modulus, D half the cross norm squared, τ=z/D=|⟨x,Jx⟩| and t=⟨x,Hx⟩. Put V=‖(H−t)x‖². Write d for S_F(H) minus the refined angular-average value (or trace). The center mass μ obeys μ/z≥p+t/τ. Truncating the cost at t+t(1−τ) and applying strong convexity gives

    Σ q_i F(b_i) − f(μ/z) ≥ m t(1−τ)+h V/2.

The unused budget for W_i=Σ z q_i is at least Σ_{i≤2}(1/2−W_i)(F(b_i)−F(b₃)), by ΣW_i≤1. Also 1/2−W_i≥Σ(D−z)q_i by completeness. Since D−z≥z(1−τ), this adds at least m Σ z(1−τ) Σ_i q_i (b₃−b_i)_+, with positive part denoted by the subscript. Combining and using t+Σ_i q_i(b₃−b_i)_+≥b₃ gives

    d ≥ Σ z [m b₃(1−τ)+h V/2].

Now phase Jx to a vector y with ⟨x,y⟩=τ. For s=⟨x,Rx⟩ the expansion of ⟨y,(H−t)y⟩ around x gives

    |s−t| ≤ √(2(1−τ)V)+M(1−τ).

By twice the geometric mean bounded by the sum, L|s−t| is at most C times the bracket in the preceding bound. In the R eigenbasis the same z-weighted projection budgets are at most 1/2 per line and one in total. Hence Σ z F(s)≤S_F(R) by convexity and ordering. The actual refined value is at most Σ z F(t)≤S_F(R)+Cd. Rearrangement proves the claim. Integration covers randomized networks. Worst-phase entropy is bounded by its angular average. All estimates precede any classical processing.

## RC1909B · PROVED · A single functional for both losses
Set Q(t)=(2M−t)². With constants from A,

    min(m/(4M),h/2) D_Q/(1+C) ≤ Δ ≤ max(L/(2M),H₂/2) D_Q.

For every decreasing convex function G on the cost interval D_G≥0. Indeed evaluate H on the lowest two real eigenvectors of R and use scalar Jensen and orthogonality to bound the resulting average by S_G(H). On [0,M] (or [b₁,M]) subtract the smaller multiple of Q from F and subtract F from the larger multiple of Q. Both differences are decreasing convex by the derivative bounds. This proves the comparison. The same Q therefore works for both losses at any fixed interior radius, without choosing eigenvectors at crossings.

If b₃=0 the kernel has complex dimension at least three. Its intersection with its J image has dimension at least two and is J invariant. Real and imaginary parts in that real structure span it, giving two orthonormal real kernel vectors. Thus both deficits and D_Q vanish exactly. The constants above are not uniform as b₃ approaches zero. At the entropy endpoint with b₁=0 the finite derivative proof is not asserted.

## RC1909C · PROVED · Why total asymmetry is insufficient
In SS1907C of [1907](../phase-1907-spectral-saturation/LAW.md) spin flip exchanges the two product words and fixes both Bell lines up to phase. For both experiments H−JHJ has eigenvalues ±1/20 and two zeros. Nevertheless in A real averaging changes only upper costs and D_Q=0. In B it merges the two lowest costs at their mean, giving D_Q=(1/40)² and a positive deficit. Thus even the full spectrum of the discarded odd part alone misses the loss.

## RC1909D · NUMERICAL · Control
[Exact rational control](checks/control.py), [output](experiments/control.txt). The script takes M=1/5 and rounds the square-root term upward by integer comparison for the Fisher test. The general comparison need not sharpen the [example-specific certificate](../phase-1908-passive-stability/experiments/control.txt).
