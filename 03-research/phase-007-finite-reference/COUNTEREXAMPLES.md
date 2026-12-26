# What the reference marginals miss

## Record check

12 December 2026. The [prior screen](bibliography/), [design](DESIGN.md), [earlier fixed-Fisher counterexample](../phase-006-modular-reconstruction/TRANSFER-TEST.md) and [phase 007 profile law](REFERENCE-PROFILE.md) distinguish a reference observable from an output experiment. A phase histogram determines the sums along each coherence band. It generally does not determine where on that band a coherence lies. The following pairs use only finite positive states. They were chosen after deriving (1). The 25-level test holds additional quantities fixed beyond the 5-level example.

## FQ10 · NO-GO · Full number and phase distributions are insufficient

For an ancillary ladder of dimension five use the basis $|0\rangle,\ldots,|4\rangle$ and
$$
 R(v)=\frac15\big[I+|2\rangle\langle v|+|v\rangle\langle2|\big],\qquad
 v_A=|1\rangle,\qquad v_B=(|0\rangle+|1\rangle+|3\rangle-|4\rangle)/2 .
$$
These are unit vectors orthogonal to level 2. Each matrix has spectrum $(2,1,1,1,0)/5$, identical purity and entropy and uniform populations. The canonical phase POVM has density $|\phi\rangle\langle\phi|/(2\pi)$ with $|\phi\rangle=\sum_n e^{in\phi}|n\rangle$, an unnormalized vector. Its integral is I. The first band sum is $1/5$ for each state and the second band in B cancels. All higher bands vanish. Thus both complete phase densities are $(1+(2/5)\cos\phi)/(2\pi)$. The aligned visibility is $1/5$ in both cases and the entire channel after label deletion agrees. Their temporal optima agree for **every** admitted detector budget by FQ2.

Interior tags have weight $1/5$, $x=0$ and v equal to $(0,1,0,0)$ or $(0,1/2,1/2,0)$ in increasing order. Ends have weights $1/10$ each with $|x|=1$ and zero coherence. Even the full label law for every input is identical. The second conditional moment $M=\sum w v^2$ equals $1/5$ and $1/10$, respectively. With $a=0$ in FQ4 the transverse bound $\eta cM$ is attained. The tag already supplies longitudinal information $1/5$, exceeding the transverse bound, and the same holds with only $\eta/5$ on successful detections. Hence the two best weakest-direction information coefficients are exactly
$$
 \Lambda_A=\eta c/5,\qquad \Lambda_B=\eta c/10 .
$$
The factor of two concerns **per-incident-electron Fisher information at the centre**. It halves the optimal number of independent shots for a given worst central directional variance of an unbiased estimator, up to rounding. It does not double success probability or change the canonical commutator.

For independently flagged retention probability $r\in[0,1]$, let $y=\mathbb E_D Z^2$. Then
$$
 J_{zz}=b+\eta(1-r/5)y,\qquad
 J_{\perp,\min}\le K(1-y),\qquad
 K=\eta c[(1-r)/25+rM],
$$
where $b=r/5$ with all retained tags and $b=\eta r/5$ when no tags survive downstream failure. All y are attainable with equality for equal arcs by the two-lobe construction. The optimal y is $\max(0,(K-b)/(K+\eta(1-r/5)))$. The achieved minimum is strictly increasing in K on both branches, by differentiation or the intersection formula. Thus every positive retention rate distinguishes the two **optimized** experiments. Complete deletion gives identical laws for all codes and receivers. The tags themselves carry no information about the two transverse antipodes.

## FQ11 · NO-GO · Even the visibility distribution and its second moment can coincide

Use d = 25 with diagonal entries $p_i=4/124$ at even i and $6/124$ at odd i. For selected edge indices $n\in\{1,\ldots,24\}$ set $R_{n,n-1}=R_{n-1,n}=\sqrt{24}/124$, leaving all other off-diagonals zero. Consider
$$
 E_A=\{1,3,5,7,9,11,14,16,18,20,22,24\},\qquad
 E_B=\{2,4,6,\ldots,24\}.
$$
These are disjoint-pair matchings in each matrix. Each reference has twelve rank-one blocks with nonzero eigenvalue $10/124$ and one unpaired even level of mass $4/124$. Trace is one. The full spectra, populations, canonical phase laws, every band norm, V and the entire distribution of v under w coincide. In particular $\sum w v^2$ is the same. What differs is which imbalances carry the visibility.

Put $r=1/5$, $h=144/155$, $Q=1-h=11/155$. Every interior weight is $5/124$, with $x=+r$ on odd edges and $-r$ on even ones. End sectors have $|x|=1$. In both cases
$$
 \bar H=h(F_{+r}+F_{-r})/2,\qquad
 \bar U_A=\bar H/2,\qquad \bar U_B=h F_{-r}/2 .
$$
Here $F_x=F_x(u,v)$ from FQ5. Let $D=\eta+(1-\eta)Q$ if labels survive failures, and $D=\eta$ otherwise. The longitudinal coefficient is $D-\eta\bar H$ in either case. At $u=v=0$ it is below the transverse cap $\eta c h/2$ in either convention. The cap and longitudinal terms for A balance at $\bar H=D/[\eta(1+c/2)]$, an attainable value between zero and h. Thus
$$
 \Lambda_A=D\frac{c}{2+c}.
$$

**Exact optimization for B.** At fixed $F_{-r}$ it is advantageous to make $F_{+r}$ as small as possible. For $u,v>0$ put $L_\pm=1-F_{\pm r}$. Holding $L_-$ fixed, increase u to one and decrease v to compensate. Such a v exists because $L_-$ is a strictly increasing continuous function of either positive argument at fixed other argument, by its rational expression in FQ5. The identity
$$
 \frac{1}{L_+}-\frac{1}{L_-}=
 \frac{2r}{1-r^2}\left(\frac1u-\frac1v\right)
$$
then shows that $L_+$ increases. The zero-loss case can use $u=1,v=0$. So an optimal two-pixel readout exists on $u=1$, where $F_{\pm r}=(1-v)/(1\pm rv)$. Balance at the unique interior root
$$
 D-\eta h(F_{+r}+F_{-r})/2=\eta c h F_{-r}/2.
$$
The left side increases strictly and the right decreases strictly. At A's balancing value on that same boundary $F_{-r}>F_{+r}$, so B's transverse cap is strictly larger. Moving v slightly up increases the smaller longitudinal value. This proves $\Lambda_B>\Lambda_A$ for either treatment of misses. See [the outward calculation](experiments/bounds.txt) for the gap. Both cases use the same code **class** and optimize independently. At a common asymmetric code the two transverse caps already differ. At a common symmetric pixel imbalance $u=v$ they agree.

The second example defeats every law using only the separate distributions of x and v, even supplemented with the spectrum and the two reference histograms. The association retained by $\nu$ matters. Neither example excludes the more informative pair of measures in (1), an arbitrary preprocessor before sector conversion, or a comparison with a different risk.
