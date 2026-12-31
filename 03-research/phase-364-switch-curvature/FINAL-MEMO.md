# CLOSED · No terminal accumulation for the twelve-command code

## Record check

[363-1](../phase-363-terminal-rails/FINAL-MEMO.md) permits oscillatory secants. We now exploit a common decoder rotation metric across commands. [Search](bibliography/). Priority OPEN. The matrix and counting argument were developed during analysis. Use the GCO1 global optimum for 0<D≤4, free terminal values within the rails, and SWJ1 notation. Finite-piece means a finite partition into affine segments. Suppose the nonempty set I of commands with no finite-piece suffix exists. All others are affine sufficiently near D.

## SCV1 · PROVED · Rotation price

Translate means by a common vector into their difference span H, writing them as m_j. For a fixed optimal span decoder use weighted gradients g_j=μ_j G_j and **weighted** p_j=K* g_j throughout. DJT1 gives Σg_j=0 and symmetry of T=Σ m_j ⊗ g_j on H. Also T≥0. For any vector q in H, transform the old Gaussian observation by sqrt(1−ε q q*) and add independent centered Gaussian noise of covariance ε q q*. For small positive ε this preserves unit noise. The decoder score cannot improve by randomized processing, so its right derivative −〈q,Tq〉/2 is nonpositive.

Change only command i by feasible δ on the last L units. Write d=Kδ, λ=||d|| and v its H projection. By PAC2's support argument ||v||=o(λ) uniformly as L shrinks. For λ>0 use the extra observation Z along (d−v)/s with s=||d−v||=(1+o(1))λ, subtracting the same old common offset. Feed the decoder

    sqrt(1−λ² q q*) X_H + λ q Z.

Unit noise is preserved. For fixed q the shifts from old means are

    −λ² q q* m_j/2 + 1_{j=i}(v+λ q s) + o(λ²).

The bounded payoff Gaussian convolution has bounded Hessian on compact mean sets, so the Taylor remainder is o(λ²). Global optimality implies

    −∫ p_i δ ≥ (〈g_i,q〉−〈q,Tq〉/2−o(1)) ||Kδ||².

For i in I, SWJ1 gives vanishing jets through order four and p_i(D−x)=O(x⁵). RAI1's ramp has price O(L⁷) and squared output at least a positive constant times L⁷. Thus the quadratic coefficient is bounded above over q (take L to zero first). Testing multiples of kernel vectors gives g_i in ran T. PAC2 excludes g_i=0.

Set A_ij=〈g_j,T⁺g_i〉 for all indices using the Moore–Penrose inverse, r_i=√A_ii. This Gram matrix has zero row sums and |A_ij|≤r_i r_j. For i in I, r_i>0 and q=T⁺g_i gives coefficient r_i²/2. Moreover

    g_i=T T⁺g_i=Σ A_ij m_j=K w_i,    w_i=Σ A_ij u_j,

since common translations cancel.

## SCV2 · PROVED · Secant envelope

For i in I, SWJ1 gives w_i(D)=0. As in RAI3, integrating the fourth-order cascade equation with vanishing jets gives

    p_i(D−x)=∫₀ˣ (x−s)³ w_i(D−s) ds/(6a²b²)+O(x⁷).

Indeed the lower derivative terms are O(x³). For Q_i(t)=∫_t^D p_i the analogous kernel is power four divided by 24a²b² with error O(x⁸). The limiting lower and upper secants w_i(D−s)/(Ss) bracket zero, since strict separation forces a fixed strict sign of p_i and hence a finite-piece suffix by SWJ1.

Split I into m interior endpoints and n rail endpoints. For each rail index j define

    c_j=limsup_{s↓0} (P−sign(u_j(D))u_j(D−s))/(Ss) ∈ [0,1].
    R=Σ_{I} r_j,    B=Σ_{rail in I} c_j r_j + 2Σ_{interior in I} r_j.

Normalized command secants have limiting width zero outside I, at most two for interior indices and at most c_j for rail indices. Subadditivity of width and the bracket property give limsup |w_i(D−s)|/(Ss)≤r_i B.

## SCV3 · PROVED · Interior endpoint price

For i in I with interior endpoint take PAC3 simple zeros t=D−L of Q_i approaching D. Reverse the constant slope on [t,t+h] and hold the resulting offset thereafter. This is feasible for small h. Integration by parts bounds the price −∫ Q_i δ′ by S h²(|p_i(t)|+o_h(1)). Dividing squared output by h² and taking h↓0 gives by dominated convergence four times S² times the integrated squared step response on [0,L]. The step response is z²/(2ab)+O(z³), giving S² L⁵/(5a²b²)(1+O(L)). SCV1 therefore gives

    |p_i(t)| ≥ (r_i²/10−o(1)) S L⁵/(a²b²).

Put d_j(z)=−u′_j(D−z)/S. Substituting w_i(D−s)=S∫₀ˢ Σ A_ij d_j(z) dz into SCV2 yields

    120a²b² [p_i(t)−6 Q_i(t)/L]/(S L⁵)
      = ∫₀¹ [5(1−x)⁴−6(1−x)⁵] Σ A_ij d_j(Lx) dx + O(L²).

Constant slopes cancel. The bracket has absolute integral 3125/23328<1/7 by splitting at 1/6, as [checked](checks/curvature.py). Since |d_j|≤1 and Q_i(t)=0, taking limits gives 12 r_i²≤r_i R/7, hence r_i≤R/84.

## SCV4 · PROVED · Rail price and exclusion

Reflect the scalar variation and weight together for a lower rail. At an upper rail take L↓0 realizing c_i and replace the suffix by slope −S. At elapsed z from its start the old deficit below P is at most S(c_i+o(1))(L−z) uniformly, while the replacement deficit is S[(c_i+o(1))L+z]. Thus δ≤0 and

    S[(1+c_i)z−o(L)] ≤ |δ| ≤ 2Sz.

Convolution with the positive impulse z/(ab)+O(z²) bounds the output magnitude below by S(1+c_i)z³/(6ab)−o(L³) uniformly. Squaring the positive part and integrating gives

    ||Kδ||² ≥ S² L⁷/(a² b²) [(1+c_i)²/252−o(1)].

SCV2 gives |p_i(D−s)|≤S s⁵(r_i B+o(1))/(120a²b²). Integrating against 2Sz uses ∫₀ᴸ z(L−z)⁵ dz=L⁷/42. The price is at most S² L⁷/(a² b²) [r_i B/2520+o(1)]. SCV1 implies

    5(1+c_i)² r_i ≤ B,    r_i≤B/5,    c_i r_i≤B/20,

using (1+c)²≥4c. Summing both endpoint bounds gives

    R ≤ mR/84+nB/5,    B ≤ nB/20+2mR/84.

As m+n≤12, R>0 forces B>0. Substitution gives

    1 ≤ n/20 + 2mn/[5(84−m)] ≤ 12/20 + 72/(5·72) = 4/5,

a contradiction. Each command thus has a finite-piece suffix. Intersect the twelve suffixes for the asserted common neighborhood.

## OPEN

No uniform suffix length or global switch count follows. At an interior accumulation time a local perturbation can leave a filtered tail. Test variations restoring both pole states and command value.
