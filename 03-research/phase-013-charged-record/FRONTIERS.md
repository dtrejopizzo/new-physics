# Same radius, different yields

## Record check

12 December 2026. Read [design and later choices](DESIGN.md), [CO1–CO3](ORDER.md), [CF3](INDEPENDENT-FLAG.md), [physical certificate](MIXED.md), [JR17–JR18](../phase-012-joint-register/TRANSFER.md) and [order comparison](bibliography/ORDER-REVIEW.md). The four-word equivalence of 012-19 changes when a forbidden outcome removes a row budget. A comparison of supports alone only addresses existence at some yield. This memo fixes **one** physical eight-word receiver, MIXED. The argument uses the strict enclosures in [mixed.txt](experiments/mixed.txt) and exact symmetries. All seven nonempty words are available. The only constraint on the rate with source off in this memo is the trivial upper bound one.

## CY1 · PROVED · common sharp visibility endpoint

Use effect coordinates $(w,d_x,d_z,d_y)$ throughout, with $e_i$ the row for word i. The primary temporal and spatial targets have normalized directions on the full sphere. Write $X=(1,v a_x,v a_z,v a_y)$. A feasible decoder at $q>0$ has coefficients $k_i(X)\ge0$ multiplying $q\mu$, with
$$
 X=\sum k_i(X)e_i,\qquad q\int k_i\,d\mu\le1 .
$$
These equalities hold almost everywhere. A kernel may depend on the full label. Any displayed construction using X only is sufficient.

The four group rows are $A=e_{111}+e_{110}$, $D=e_{100}$, $E=e_{010}$, $G=e_{001}$. Define coordinates $t_i(X)$ in this basis, in order $i=0,1,2,3$. Thus the first coordinate $t_0$ is one on A and vanishes on D, E and G. Its other values are enclosed by the [certificate](experiments/mixed.txt). On 111, 110, 101, 011 they exceed 0.25, 0.74, 0.30 and 0.30 respectively. Consequently **all** charged decompositions require $t_0(X)\ge0$. Since the essential support covers every direction, writing $\bar t$ for the last three entries of a functional,
$$
 v\le V=\frac{t_0(1,0,0,0)}{\|\bar t_0\|},\qquad
 0.1339010421393850058<V<0.1339010421393850059.
$$
The supporting inequality is exact even where no individual label attains equality. Any strictly larger v makes an open patch negative. The four grouped rows alone would cut off at $0.133900624912338112\ldots$ because of the single-word constraints.

**Attaining V at full temporal yield.** At $v=V$, the minima over directions of $t_1,t_2,t_3$ are all above $-10^{-5}$. Each pairwise sum including pairs with $t_0$ is above $0.01$, by taking constant part minus V times the norm of its vector part. At most one coefficient is negative. Let $f_i=t_i(e_{111})$. Then $0<f_0<1$, $f_1,f_2<-0.01$, $f_3>0.01$ and all absolute values are below one. Use $\delta=0.001$ if either single coefficient is negative, $-0.001$ if $t_3<0$ and zero otherwise. Assign
$$
 k_{111}=t_0+(1-f_0)\delta,\qquad k_{110}=t_0-f_0\delta,\qquad
 (k_{100},k_{010},k_{001})=(t_j-f_j\delta)_{j=1}^3 .
$$
Set the other two to zero. Substitution leaves X unchanged. A negative coefficient gains more than $10^{-5}$, and all other coefficients in such a patch had at least 0.01 slack. Off those patches all rows are nonnegative. Before this correction the four integrated temporal loads lie below 0.998. Each change has absolute integral at most $0.001m\le0.001$. Thus the full-yield decoder exists. Equality is established by the construction, not by a finite net of directions.

## CY2 · PROVED · the scarce word and a second decomposition

For rows 111, 110, 001 the y components vanish. For 101 and 011 the first three entries agree and the last entries are opposite. The same holds for 100 and 010. These are exact identities from [the antiunitary symmetry](MIXED.md). Project away the last coordinate with $\pi$. Define
$$
 B=\pi(e_{101}+e_{011}),\qquad C=\pi(e_{100}+e_{010}),
 \qquad b_y=2(e_{101})_y>0,\quad c_y=2(e_{100})_y>0 .
$$
Use three-coordinate linear forms $(L,B_0,C_0)$ dual to the basis $(\pi G,B,C)$ and $(P,B_1,C_1)$ dual to $(\pi e_{110},B,C)$. Each is obtained by a cross product divided by its scalar triple product. For example $L=(B\times C)/[(B\times C)\cdot\pi G]$. The first form is approximately $(2.307568,-17.005344,-11.456087)$. P is a negative multiple of L. Write $L_0=L(1,0,0)$, and use the suffix “centre” to denote any other form evaluated there.

The forms vanish as prescribed on their bases. Also $L(\pi e_{111}),L(\pi e_{110})<0$. Applying L to any representation shows
$$
 k_{001}\ge [L(\pi X)]_+,\qquad q\int [L(\pi X)]_+\,d\mu\le1 . \tag{1}
$$
This uses the available probability of a single raw word. A pointwise cone test alone misses it.

**Two pyramids.** For $L(\pi X)\ge0$ use the 001 basis with coefficients $L,b=B_0,c=C_0$ evaluated at $\pi X$. On the opposite side use the 110 basis with coefficients $P,b=B_1,c=C_1$. Set 111 and the unused apex to zero. On both sides put
$$
 H=b_y b+c_y c,\qquad
 (k_{101},k_{011})=b(1+X_y/H,1-X_y/H),\qquad
 (k_{100},k_{010})=c(1+X_y/H,1-X_y/H).
$$
This reproduces both the projected coordinates and y, and uses exactly the lower bound in (1).

Here is a check on every direction for $v\le V$.

* $B_0$ is exactly $t_0$ restricted to the projected space divided by its value on B. Indeed $t_0$ has zero y component by its equal values on D and E. It vanishes on G and C, and its evaluation on B is positive. This proves nonnegativity even at tangency. The remaining $C_0$ is positive throughout the ball.
* $B_1$ is strictly positive there. Although $C_1$ alone can be negative on the ball, $C_1-P/10$ is positive there, sufficient on the side where $P\ge0$.
* In each basis $H\pm X_y$ is strictly positive throughout the ball. Check the same constant-minus-norm expression on the corresponding four-coordinate form. Minimum margins are above 0.0329 and 0.1488 respectively.

The strict comparisons are certified in [mixed.py](checks/mixed.py). The coincidence of the limiting planes uses the exact identity above. Both target measures are invariant under changing $a_y$ to $-a_y$. For the spatial measure this is reflection of the uniform sphere. For the temporal law use $\theta\mapsto-\theta$ at fixed line and weight, since the two projected rotor columns are real in [JT2](../phase-012-joint-register/JOINT-TARGET.md). Hence the integrated pair coefficients equal their respective base integrals. This removes the odd terms without assuming equal probabilities on arbitrary inputs.

## CY3 · PROVED · temporal frontier

For the [adjacent-rotor nonfailure measure](../phase-012-joint-register/JOINT-TARGET.md), put
$$
 x=L_0 m,\quad y=L(0,d_x,d_z),\quad v_t=(x-1)/(-y).
$$
The [enclosures](experiments/mixed.txt) give $x=1.03336227\ldots$, $y=-3.13829250\ldots$, $v_t=0.01063070868\ldots$. The exact yield factor of the fixed detector is
$$
 \boxed{Q_T(v)=
 \begin{cases}
 1/(x+vy),&0\le v<v_t,\\
 1,&v_t\le v\le V,\\
 0,&V<v\le1 .
 \end{cases}}
$$
Indeed $r=L_0/\|(L_x,L_z)\|=0.1125410310\ldots>v_t$. Through $v_t$ only the first pyramid is needed, the 001 load is $x+vy$, and the integrated base coefficients are below one at both ends and hence throughout by affinity. Saturate (1). At $v_t$ and V there are full-yield decoders. Interpolate those two **after** the raw word, including each complementary failure probability. Affinity in v at constant q gives the entire interval. CY1 supplies the remaining converse.

Consequently reducing contrast all the way to zero at fixed full yield is impossible here. At zero visibility the target still requires the same central distribution and charged-only reporting. The best q then drops to about 0.967715. This is an explicit failure of downward monotonicity in v under an empty-word veto. Arbitrarily discarding additional reported labels does give downward monotonicity in q.

## CY4 · PROVED · spatial frontier and loss

In the [continuous Zak task](../phase-012-joint-register/TRANSFER.md), $m=\eta=4/5$, $d=0$, and the conditional central direction is uniform. Define
$$
 e(z)=\begin{cases}0&0\le z\le1,\\ (z-1)^2/(4z)&z>1.\end{cases}
 \qquad
 \boxed{Q_Z(v)=
 \begin{cases}
 [\eta L_0(1+e(v/r))]^{-1},&0\le v\le V,\\
 0,&V<v\le1 .
 \end{cases}}
$$
Indeed $L/L_0$ has law $1+(v/r)U$ with U uniform on $[-1,1]$. Integrating its negative part gives e, so (1) gives the upper bound. The two pyramids achieve it. In detail, the expected 110 coefficient is $-P_{\rm centre}e$. The expected base coefficient for either pair, with forms $F_0,F_1$, is
$$
 (F_0)_{\rm centre}+\big((F_0)_{\rm centre}-(F_1)_{\rm centre}\big)e .
$$
This holds because $F_1-F_0$ vanishes on the plane $L=0$ and is proportional to L. Expectations here use the conditional centre law. Each is less than $L_0$ by the enclosure $0\le e<0.01$ and the coefficient checks, so multiplying by $q\eta$ respects all other row budgets. The 001 load equals one. This improves the grouped construction and replaces the earlier loose spatial upper bound 0.58.

The plateau is $Q_Z=0.5416958993\ldots$. At V the factor is $0.5376265142\ldots$. The actual centre yields are respectively $0.8Q_Z$, compared with $mQ_T$ for the temporal task. The spatial factor at the endpoint is about 53.76 percent of the *reference yield*, corresponding to about 43.01 percent of incident copies. It is not a classification probability.

**Inference consequence.** Replace $\eta$ by $\eta q$ in [JR18](../phase-012-joint-register/TRANSFER.md). For the reported law alone the one-copy squared Bloch minimax loss is $1-\eta qv^2/9$. The best spatial risk on this receiver occurs at $v=V,q=Q_Z(V)$. Indeed $v^2 Q_Z(v)$ increases up to r. Above r it is proportional to $v^3/(v+r)^2$, strictly increasing. The posterior mean and matching uniform pure prior remain valid because the failure probability is state independent for this spatial task. A measured change of basis or sample access to the raw words changes the comparison.

## What transfers?

The shared radius is a property of the allowed effect hull. The **yield** requires the target's distribution of directions and finite row capacities. The two tasks disagree even at equal visibility with the same raw measurement. This is a counterexample to sufficiency of one scalar radius for the full performance region. Neither the exact frontiers nor the fixed-device optimality proof optimize the physical receiver over all triples. The transfer is at the level of qubit experiments with separately specified encodings.
