# Which readout bases can improve the pulse?

## Record check

12 December 2026. Read [design](DESIGN.md), [project routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [decision scores](DUAL.md), [allocation](FIXED.md), [receiver](RECEIVER.md), [CD1](../phase-013-charged-record/DRIVE.md) and [search records](bibliography/). Searched project and literature for phase conventions, charged sector rotations, comparison of experiments, unitary optimization and costs. This is a post-inspection test of the symmetry used in the pulse search. The class keeps the two-dimensional capture plane, the third gate and its transmission fixed. It allows **every** readout basis of the equal pair. No added charge port, setting randomization or real-basis restriction.

## BV1 · PROVED · Two decisions rule out any improvement by rotation

Use [BF1 notation](FIXED.md) with effects in order $w,x,z,y$, and the [pulse certificate](experiments/certificate.txt). Put
$$
 u=s_F f+s_C c+s_G g,\qquad a_g=g(A)<0.
$$
At the reference basis consider the two scores $u$ and $u+(\delta_A/a_g)g$, zero in the fourth coordinate. The first is tight for F,C,G and underprices A, while the second is tight for A,C,F and underprices G. On each of the two B words the first is larger and exceeds its cost. Their total excess is $-\delta_B$. Thus [BG1](DUAL.md) for just these scores gives (4) of BF1. The maximizing decision depends on the sign of g. This is why one integrated test misses the cap cost.

### Geometry of the readout

The two levels of transmission 4/5 may undergo a constant unitary rotation with no change of price by CD1. By construction the pre-rotation sine gates x and y have real sea and signal matrices in the real logical basis. Only the sectors with exactly one particle in the pair distinguish its axes. F,A,G and 000 are unchanged. Projective readout of that sector is specified by a unit vector $(r_z,r_x,n)$, with n measured along the reference circular axis. Relabel the two outcomes to take $n\ge0$. This uses the rank-one projections $(I\pm\mathbf n\cdot\sigma)/2$, with the last coordinate oriented to the stated reference.

For each $J=B,C$ write $J_y$ for the positive y **difference** of the two words at the reference basis. On tilting, their sum stays fixed. Their difference in the first three coordinates and the off probability becomes $D_J r$ and $d_J r$, respectively, where $r=(r_z,r_x)^T$. The y difference becomes $nJ_y$. To see this, write the covariance on a pure input or the off control, before rotation, as
$$
 \begin{pmatrix}X&P&Q\\\bar P&Y&S\\\bar Q&\bar S&U\end{pmatrix}.
$$
The two real components of the B difference are $(X-Y)U-|Q|^2+|S|^2$ and $2\operatorname{Re}(PU-Q\bar S)$. For C subtract these from $X-Y$ and $2\operatorname{Re}P$. This follows by taking the difference of occupations times the third occupation using two-by-two minors. The double occupation cancels. The x and z contrasts are even under input conjugation and the circular contrast is odd. This also proves the decomposition for mixed inputs by affinity. At $n=0$ all y entries vanish, precluding the target.

For a form h and scalar b define two row vectors
$$
 \alpha(h,b)=(b d_C-hD_C)/C_y,\quad
 \beta(h,b)=hD_B-b d_B+B_y\alpha(h,b)
$$
and let $\widetilde h_b=(h,\alpha(h,b)r/n)$. This extended score has zero difference from b times cost on the C *contrast*. On the B contrast its difference from b times cost is $\beta(h,b)r$.

Use the two tilted scores
$$
 \widetilde u_1,\qquad \widetilde u_1+(\delta_A/a_g)\widetilde g_0 .
$$
The [rotation check](experiments/rotation.txt) certifies
$$
 u(B)-s_B>\|\beta(u,1)\|,\qquad
 g(B)>\|\beta(g,0)\|,\qquad
 f(B)>\|\beta(f,0)\|.
$$
In fact the ratios exceed 1.55, 2.06 and 2.32. Since $\|r\|\le1$, the first score still exceeds the cost at **both** B words and the second is smaller there. On C both remain tight. The other words have no change of score. The total raw penalty therefore stays exactly $-\delta_B$.

In the target integral the first score has unchanged average by reflection in Y. The maximum adds
$$
 \delta_A \int [ ( g(X)+\alpha(g,0)r\,Y/n )/a_g ]_+\,d\mu.
$$
Averaging opposite Y values and using convexity gives at least the original addition. By BG1 the best off probability can never improve. If $\alpha(g,0)r\ne0$, the inequality is strict. The g plane cuts the interior of the x,z disk by the strictly positive determinant factor in BR2 and $g_0>0$. On the sphere choose a point of this cut with nonzero y. The two arguments under reflection have opposite strict signs throughout a neighborhood of positive measure by JT2. There Jensen's inequality is strict. This includes every feasible nonzero tilt along either individual real axis since the certified entries of $\alpha(g,0)$ are near $-3.76997,28.05943$.

## BV2 · PROVED · Exact ties exist and large tilts are impossible

Suppose $\alpha(g,0)r=0$ and $\|r\|\le10^{-9}$. This small sufficient interval avoids any numerical decision near equality. Take BF1's original scalar densities $a,b,p_F,p_C,p_G$, with transverse capacity $H=B_y b+C_y p_C$ in the same notation. In the B pair use mean b and half-difference $d_b=bY/(nH)$. For C use half-difference $d_c=p_C Y/(nH)$. Their y sum is Y. The extra vector in the first three entries is $z=D_B r d_b+D_C r d_c$. Replace the means for F,C,G by $p_F-f(z),p_C-c(z),p_G-g(z)$, leaving both half-differences unchanged. This exactly cancels z. All corrections are odd in Y, hence every row has its original load and the off price is unchanged.

Here are explicit positivity checks. BR2 gives $H>|Y|+0.024$, hence $|Y|/(nH)<0.85$. The original centre equation gives $b<6$ and $p_C<3$ by the pair weights. The operator norms of the rows of each $D_J$ are at most one, as a contrast of probabilities on each pure input is in $[-1,1]$, and each effect coordinate is a mean or half-difference. The certified one-norms of f,c,g are below 200. So the corrections are below $1800\|r\|$. The C mean exceeds 0.001, leaving at least 0.00015 after splitting. For F on $g<0$ the floor exceeds 0.0029. On $g\ge0$, $b\le f/(S b_f)$ with $S>1.02$, hence $p_F>(1-1/1.02)0.001$. For G, $gD_C r=0$ exactly, so its correction has magnitude at most $200\|r\| b$. At $g<0$ both b and $p_G$ vanish. Else $p_G\ge(S-1)b_g b$ with $b_g>0.56$. This proves nonnegativity also at zeros. There is a continuum of optimal bases on this plane of collection.

Conversely the tilted forms $\widetilde f_0$ and $\widetilde d_0$ for $d=f+(a_f/(-a_g))g$ are nonnegative on every charged word by the three contrast bounds above and the signs on F,A,C,G. For each $h=f,d$ it follows by full support that
$$
 |\alpha(h,0)r/n|\le \sqrt{(h_0/v)^2-h_x^2-h_z^2}.
$$
The two-by-two matrix of those rows has absolute determinant above 1868. Applying its inverse to the certified budgets yields $|r_z|/n<0.03374,\ |r_x|/n<0.02874$ and $\|r\|/n<0.0444$. Thus, up to exchanging the outputs, any feasible *projective axis* lies within 0.0444 radians of the reference. These are Bloch-axis angles. The full interval of feasible ties has not been determined.

## BV3 · NUMERICAL · Inputs and scope

[rotation.py](checks/rotation.py) repeats the interval construction of the [certified pulse](checks/certificate.py), with explicit real contrasts as above. The three norm tests and the inverse bound use outward arithmetic. Run it with the [review instructions](checks/). The tilt result holds on the entire output sphere for the fixed capture subspaces. Rotations mixing the third mode across unequal transmissions, changes to the input waveforms or transmission, and more general quantum measurements are outside this conclusion.
