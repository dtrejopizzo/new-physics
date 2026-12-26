# Delayed displacement signs with one reference excitation

## Record check

12 December 2026. Read the [design and inputs](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 024-18, [preparation bound](../../02-foundations/COMPOSITE-MOTION.md), [QT1](../phase-023-reference-limits/TAGGED.md), [DA1](../phase-024-delayed-axis/DECISION.md), [DF1–DF4](../phase-024-delayed-axis/FOCK.md) and [DI2](../phase-024-delayed-axis/INTERNAL.md). Record, context and literature checks are in the design and [priority audit](bibliography/). Searches also screened restricted channel discrimination and entanglement-assisted displacement sensing including [arXiv:1004.0888](https://arxiv.org/abs/1004.0888) and [arXiv:2402.18809](https://arxiv.org/abs/2402.18809) at abstract level. The resource comparison is related to those questions. No claim of first discovery. Constructions and additional controls after the two step choices are exploratory.

## WC1 · PROVED · The quantum value

Use the [design](DESIGN.md), [WA1](MEMORY.md) and [QT1 domains](../phase-023-reference-limits/TAGGED.md). The transverse oscillator has length L. The real displacement magnitude is $h>0$ in oscillator units, with $v=h^2/2$. The four possible Weyl amplitudes are $\pm\sqrt v,\pm i\sqrt v$, equally likely. Use inner products linear in the second argument. The shift acts only on the motion. The independent standard is $(|0\rangle+|1\rangle)/\sqrt2$. Phase averaging is applied jointly to standard and motion after the drive. For the prescribed marginal
$$
 \rho=\tfrac12(|0\rangle\langle0|+|2\rangle\langle2|)
$$
a neutral two-state spectator realizes the optimum over all extensions via the purification $(|0,A\rangle+|2,B\rangle)/\sqrt2$. All that remains at disclosure of the axis is the classical report. Use the same four sign pairs in every total number sector. The separate erasure event at probability $1-\eta$ always counts. A fixed guess on that event suffices.

Use [DF1](../phase-024-delayed-axis/FOCK.md) for the two real translated columns. For $n\ge0$ put
$$
 a_n=e^{-v/2}v^{n/2}/\sqrt{n!},\quad
 K_n=((n-v)^2-n)/v,\quad b_n=a_n K_n/\sqrt2,\quad A_n=a_n^2+b_n^2 .
$$
For positive Q, sector $s=t+1\ge1$ has amplitudes $(a_s,b_s,a_t,b_t)/2$ in the order $(s,0,A),(s,0,B),(t,1,A),(t,1,B)$ of motion, reference, spectator. Positive P multiplies by $i^s,i^{s-2},i^t,i^{t-2}$ respectively, including the phase of the *input* level. Opposite signs multiply each row by motion parity. Sector zero gives no contrast. These vectors include the probability of their sectors, so no further conditioning factor is needed.

Define
$$
 S_n=\sin\alpha_n=2|a_n b_n|/A_n,\qquad
 C_n=\cos\alpha_n=|a_n^2-b_n^2|/A_n,\qquad
 0\le\alpha_n\le\pi/2 .
$$
With the gain convention of [DA1](../phase-024-delayed-axis/DECISION.md), the optimal incident success is $1/2+\eta\sum_{s\ge1}q_s$. Its gains for an axis given before detection, and for two and four reports given before the axis, are
$$
 \begin{split}
 q_{s,\rm early}&=\sqrt{A_s A_t}/4,\\
 q_{s,k}&=q_{s,\rm early}\sqrt{(1+g_k)/2},\\
 g_2&=S_s S_t,\qquad
 g_4=\sin(\min(\alpha_s+\alpha_t,\pi/2)).
 \end{split} \tag{1}
$$
Indeed the four coordinates occupy four distinct rotation residues. Apply [DF4](../phase-024-delayed-axis/FOCK.md) after removing real amplitude signs and ordering the residues $0,2$ versus $1,3$. Thus a physical POVM in the model can be specified as follows. Use the real-orthonormal odd frame of DF4 with the prescribed imaginary inner product, the polar maximizing even frame there, the complex Gram seed divided by four and its three symmetry images. Undo the ordering and phase changes. Direct-sum the effects by their guesses. Inactive coordinates can be completed by equal effects. The two-report version uses the spectral sign of one opposite pair and the three-report value is given by DF2 equation (4) with one missing corner common to all sectors. Each sector has dimension at most four. A neutral outcome pointer implements the isometry $\psi\mapsto\sum_d\sqrt{E_d}\psi\otimes|d\rangle$ by extension to a unitary in that sector. This specifies an invariant analyzer without pricing its Hamiltonian.

For any finite $h>0$, sufficiently large s have both angles nonzero, with sum below $\pi/2$, since $K_s$ grows quadratically. There $g_2<g_4<1$. By DF2 and the common symmetries the two-, three-, four-report and early values strictly increase, for positive retention. One report gives chance. The gains past $s=N$ are bounded by $\sum_{n\ge N}A_n/4$, from half the omitted mass. The bound holds for every extension at the prescribed marginal.

## WC2 · PROVED · A sharp classical reduction without an eigenbasis assumption

For a known pure member $\sqrt r|0\rangle+e^{i\phi}\sqrt{1-r}|2\rangle$, set $z=\sqrt{r(1-r)}$, $x=|\sin\phi|$. In one sector write
$$
 l=a_s a_t,\quad m=b_s b_t,\quad d=|b_s a_t-a_s b_t|,\quad
 e=|b_s a_t+a_s b_t|,\quad c=r l+(1-r)m .
$$
In particular $e^2-d^2=4lm$. Let $R=z\cos\phi\,(b_s a_t+a_s b_t)$ and $I=z\sin\phi\,(b_s a_t-a_s b_t)$. The off-diagonals of the two half-differences $D_i=(\rho_{i+}-\rho_{i-})/2$ are $(c+R+iI)/2$ and $i(c-R-iI)/2$ respectively. Diagonals vanish. Each sign-pair payoff $(\pm D_Q\pm D_P)/2$ has eigenvalues plus and minus the modulus of its off-diagonal. The largest modulus times identity is dual feasible, and the spectral test of its opposite pair attains the corresponding gain. It is
$$
 \frac{F_s(r,x)}{2\sqrt2},\qquad
 F_s(r,x)=\sqrt{(|c|+zdx)^2+z^2 e^2(1-x^2)} . \tag{2}
$$
At a fixed flag the best pair may depend on the sector. Four common labels allow every such assignment.

Thus the optimal classical sum of gains is the upper concave envelope at $r=1/2$ of $\max_{0\le x\le1}\sum_s F_s(r,x)/(2\sqrt2)$. Necessity follows by refining the preparation as in WA1. For sufficiency pair any chosen phase with $\phi+\pi$ at equal mass. This preserves the value and cancels the coherence. Two populations suffice by the supporting line at the interior point, so four classical flags suffice for all h. Uniform convergence follows also from WA1. The unflagged value instead uses $|l+m|/(4\sqrt2)$ per sector by taking the differences of the marginal. Revealing its number eigenstate gives $(l+|m|)/(4\sqrt2)$.

**Early axis.** The flags
$$
 \psi_\pm=(|0\rangle\pm i|2\rangle)/\sqrt2 \tag{3}
$$
already attain the quantum optimum with the axis known. For either axis their two output amplitudes have magnitudes $\sqrt{A_s}/2,\sqrt{A_t}/2$ after including the reference. The binary test therefore gives the first line of (1). This equality uses the early choice of analyzer.

## WC3 · PROVED · Both steps lie on a common exact optimum

For $0<h\le4/5$ the optimal classical preparation with four reports is precisely (3) up to refinement into identical rays. The sector gains are
$$
 c_s^*=\frac{|l+m|+d}{4\sqrt2}. \tag{4}
$$
An optimal two-value classical memory thus suffices even against unbounded classical side information. We prove a supporting line for the **sum** of the sector functions.

**Tail, $s\ge3$.** Here $l,m>0$, and $d/l=\sqrt2(t-v)/v>4$ since $v\le8/25$. For all populations and phases
$$
 F_s(r,x)\le c+d/2.
$$
The difference of the squares is
$$
 cd(1-2zx)+d^2(1/4-z^2)-4z^2lm(1-x^2).
$$
Putting $u=\max(r,1-r)$ gives $1-2zx-u(1-x^2)=(\sqrt u x-\sqrt{1-u})^2$. Also $cu\ge m z^2$. The bound follows, with equality only at $r=1/2,x=1$. It remains true at either endpoint, with strict slack.

**First two sectors.** Here $m<0$, so (2) is maximized at $x=1$ as follows by squaring. Divide $l,m,d$ by $e^{-v}\sqrt v$ in these two sectors only. The scaled triples are
$$
 (1,-a,\sqrt2),\qquad (b,-f,1-v),\qquad
 a=v(1-v/2),\quad b=v/\sqrt2,\quad
 f=(2-v)(2-4v+v^2)/(2\sqrt2).
$$
Set $Z=\sqrt2+1-v$. At the center the signs of c are $+,-$. The affine line obtained by keeping those signs and replacing $Z z$ by $Z/2$ majorizes that branch. Relative to this line, changing either or both signs adds $Lr+M(1-r)+Z(z-1/2)$ where
$$
 (L,M)\in\{(-2,2a),(2b,-2f),(-2+2b,2a-2f)\}.
$$
The last pair is strictly negative in both coordinates. For the first two the difference is negative by positivity of the two-by-two matrix with diagonal $Z/2-L,Z/2-M$ and off-diagonal $-Z/2$, applied to $(\sqrt r,\sqrt{1-r})$. The determinant conditions are $Z>4a/(1-a)$ and $Z>4bf/(f-b)$ respectively. Indeed $a\le0.2688$, $b<0.227$, $f>0.488$ by monotonicity, and $Z>2.09$, which also ensure the positive diagonals. Thus this is a global support with contact at the center.

Summing all the supports proves (4). Tail equality forces every refined flag to use the two indicated rays, with equal total masses to cancel coherence. Fewer than four reports cannot achieve this optimum. In sector one, both c and I are nonzero at these flags, and changing the flag reverses which opposite pair has strictly greater norm. Equality with the scalar dual requires both spectral rays of that pair. No common triple contains both pairs. Compact attainment from WA1 excludes even a limiting tie.

## WC4 · PROVED · Even a block-dependent local readout falls short

Consider the middle protocol of [WA1](MEMORY.md). Measuring total s alone preserves the signal–reference multiplicity. Next measure the spectator, with arbitrary dependence on s, then analyze the remaining system using both results. This is a quantum protocol. Its value upper bounds all classical flags. For $0<h\le4/5$ the gains for $s\ge3$ are exactly (4) by the individual supports of WC3. For $s=1,2$, define $A=l+|m|$, $B=l-|m|$. The gain is
$$
 b_s^*=\frac{1}{4\sqrt2}
 \begin{cases}
 |B|+d,& |B|d\ge4l|m|,\\
 A\sqrt{1+d^2/(4l|m|)},& |B|d<4l|m|.
 \end{cases} \tag{5}
$$
Here $b_s^*$ denotes a score, distinct from the displaced column $b_s$.

Indeed, set $y=2r-1$ and choose $x=1$ as in WC3. After multiplication by $4\sqrt2$ the function to majorize at zero mean is $|B+Ay|+d\sqrt{1-y^2}$. Reflect y to take $B\ge0$. Subtracting the slope term $u y$ gives the upper bound
$$
 \max\{B+\sqrt{(A-u)^2+d^2},-B+\sqrt{(A+u)^2+d^2}\}.
$$
At $u=A$ the first branch dominates exactly when $Bd\ge A^2-B^2$. It is attained by $y=0$. Otherwise the branches meet at $u=B\sqrt{1+d^2/(A^2-B^2)}\in[0,A)$, giving the second line of (5). Their maximizing y values have opposite signs, since they have numerators $A-u$ and $-A-u$. Mix them to mean zero and pair phases as in WC2 to achieve the bound. The dual and the steering construction therefore agree.

**All nonzero finite steps.** For any fixed $h>0$, on a sufficiently high sector the WC3 tail proof still applies since $K_t,K_s>0$ and $d/l$ grows linearly. Write $u_n=b_n/a_n$. There $u_s>u_t>1$ and $\alpha_s+\alpha_t<\pi/2$. Expanding the square root in (1) gives
$$
 4\sqrt2\,q_{s,4}=l(u_s u_t-1+u_s+u_t),\qquad
 4\sqrt2\,(q_{s,4}-c_s^*)=2l(u_t-1)>0. \tag{6}
$$
The second identity compares against the best **block-dependent** spectator-first strategy on that sector. Every other block has nonnegative deficit by WA1. Thus for every nonzero finite step and positive retention there is a strict joint advantage even over the middle term of (1) in WA1. The argument uses the untruncated oscillator. A tiny remote contribution alone would be poor evidence of observability. The [finite receiver](TEST.md) avoids relying on it.

## WC5 · PROVED · The loss is invisible at first order

For the fixed standard and small positive h the classical and block-first optima coincide because (5) uses its first branch in both low sectors. The sign advantage of the joint analyzer over either one satisfies
$$
 P_{\rm joint}-P_{\rm cl}
 =\frac{\eta}{16}\left(2-\sqrt2+\sqrt{2/3}\right)h^3+O(\eta h^5). \tag{7}
$$
To check the expansion, as $v\downarrow0$, $u_0=v/\sqrt2$, $u_1\to-\sqrt2$ and $u_2,u_3$ grow as positive multiples of $1/v$. In the first two sectors the angle sums tend to $\arcsin(2\sqrt2/3)<\pi/2$, and both inequalities in the first branch of (5) are strict for small positive v by the scaled triples in WC3. For all $s\ge3$ the sums tend uniformly to zero by monotonicity in n of $u_n$ for $n\ge2$. For positive small v expand (1) using the relevant signs. In units of $4\sqrt2$ the first sector gap is $2l u_0(|u_1|-1)$, the second zero and the third $2l(u_2-1)$ by (6). Their nonzero leading coefficients at $v^{3/2}$ are $2-\sqrt2$ and $\sqrt{2/3}$, with errors $O(v^{5/2})$ by the explicit polynomials times $e^{-v}$. The remaining absolute sum is $O(v^{5/2})$ since $l=e^{-v}v^{s-1/2}/\sqrt{s!t!}$ and $0<u_t\le t(t-1)/(\sqrt2 v)$ there. For $v\le1$ the remaining majorant after factoring out $v^{5/2}$ is a summable factorial series. This proves (7). For a signed step replace h by its modulus. At zero all detectors give chance.

## WC6 · PROVED · Which phase reference is being charged?

For any two-level standard with fixed diagonal the only differences involve the 0–1 entry. Motion parity flips both contrasts, whereas the two members of the input support have identical parity. Conservation therefore forces a reference transition in either contrast. A phase of that entry can be removed by a diagonal unitary on the standard. All gains, including the three comparisons in WA1, scale by $2|R_{01}|$ relative to the balanced pure standard. Positivity bounds this factor by $2\sqrt{R_{00}R_{11}}\le1$, with equality precisely at balanced populations and a pure standard. In particular a diagonal standard, or $D=0$, gives chance on this marginal. The density matrix here is conditional on every label accessible to the analyzer. If the reference preparation is randomized independently and its phase is disclosed to the analyzer, the same ceiling applies on each branch. For example a balanced superposition with a random, disclosed relative sign has a diagonal average yet permits the full coherent gain by conditional rephasing. Retaining that external label changes the comparison. The blind control requires that it be inaccessible.

For a larger pure standard with populations $p_j$ on $0,\ldots,D$, use the same four residues in each total-number block. The squared amplitudes to enter DF4 are now
$$
 a_{s,r}^2=\tfrac12\sum_{j\le\min(s,D)}p_j
 \left[a_{s-j}^2\,{\bf1}_{s-j\equiv r}
 +b_{s-j}^2\,{\bf1}_{s-j-2\equiv r}\right]
$$
with residues modulo four. Orthogonal coordinates with identical phase factors compress to their common amplitude vector. For a fixed diagonal any mixed standard can be produced from the pure one by an excitation-preserving channel. Multiply entries by the positive correlation matrix $R_{jk}/\sqrt{p_jp_k}$ on the support, equivalently apply diagonal Kraus operators from a Gram factorization, and complete off support. This channel can be pulled into the analyzer. With the axis given early, (3) still suffices since the squared coordinate lengths in each motion parity agree with those of the purification, and the sign flip acts as parity for both axes. The delayed classical supports in WC3 use exactly two adjacent levels. No extension of their closed formula to larger D is assumed.
