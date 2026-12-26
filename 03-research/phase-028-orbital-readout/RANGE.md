# Finite relative range and finite interaction length

## Record check

12 December 2026. Read [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 027-27](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [design](DESIGN.md), [last decision](../phase-027-memory-witness/FINAL-MEMO.md), [WM1–WM4](../phase-027-memory-witness/MOTION.md) and [YT1](../phase-027-memory-witness/TEST.md). Project and inherited-context searches covered guides, electron scattering, finite range, relative motion, barrier, phase shifts, orbital exchange and packet comparison. The added Hamiltonian and momentum restrictions reopen 027-15, 027-17 and 027-18. The square and smooth envelopes, tolerances, numerical parameters and long-delay test were selected after inspecting the scattering equations. These are theoretical choices.

**CITED.** Same-date arXiv, journal and Nature searches grouped one-dimensional potential scattering, finite barriers, even and odd phase shifts, variable phase, Riccati bounds, scattering completeness, collision gates and electron interactions in guides. See the [sources and locators](../../00-references/collision-range/README.md). [Yafaev, §1.1](../../00-references/collision-range/2205.13204v1.pdf) gives existence and completeness under short-range decay. Compare [Marinov and Segev, §4.3](../../00-references/collision-range/quant-ph-9602015v1.pdf) on finite barriers and [Ouerdane et al., §II](../../00-references/collision-range/physics-0509155v1.pdf) on variable phase and tail correction for the radial equation. [Spin-independent scattering gates](https://arxiv.org/abs/1106.2329) use a different labeling by momenta (abstract). [Mesoscopic collision experiments](https://www.nature.com/articles/s41565-023-01370-x) address Coulomb repulsion and partitioning at a splitter (search excerpt). A Google Patents screen on Coulomb gates, parallel quantum wires and flying qubits gave no verified implementation of the assumptions below. Device, citation-chain and patent priority remain unresolved. See also the [phase review](bibliography/).

## GM1 · PROVED · Two phase errors in the same port

Use two separate, parallel, depleted guides, one electron in each and no tunneling or holes. Each lead has an unrestricted internal space with independent free evolution and identical orbital dispersion for every label. Sector ordering by guide identifies their fermionic sector with the tensor product of the two one-particle spaces, by creating the electron in guide one first in a fixed ordering. A density interaction preserving the two guide occupations acts as a potential in these coordinates. Reflection in relative position exchanges asymptotic momenta **while leaving the labels in their own guides**. There is no antisymmetry constraint on these two ordered orbital coordinates. Antisymmetry below refers only to the orbital swap S.

The signal path controls two balanced arms with identical free evolution. Assume independent paths with the interaction present in one arm and absent in the other, and coherent recombination on the path alone. Include all asymptotic momenta in the output. With equal mass m, $X=(x_1+x_2)/2$ and $x=x_1-x_2$, the active Hamiltonian is
$$
 H=-\frac{\hbar^2}{4m}\partial_X^2-\frac{\hbar^2}{m}\partial_x^2+V(x)
$$
on $H^2(\mathbb R^2)$, with a bounded real even nonnegative potential of compact support or Gaussian decay. The free Hamiltonian omits V. Independent internal terms use spectral sums on maximal domains. Apply short-range scattering in relative position and tensor the center motion. Total energy and momentum are conserved. No bath, transverse transitions or arm-dependent internal action is allowed.

Use the [WM1 packet](../phase-027-memory-witness/MOTION.md) in energy coordinates $u=ET/h_{\rm P}\in[1/20,41/20]$, one fresh independent reference copy, $T=100$ ps, inner product linear on the right. In each guide the incoming right-moving wave number is
$$
 k_i=k_0\sqrt{u_i},\quad k_0=\sqrt{2mh_{\rm P}/T}/\hbar,\quad
 k=|k_1-k_2|/2\le K=\tfrac12 k_0(\sqrt{41/20}-\sqrt{1/20}).
$$
The orbital map from $du$ to $dk_i$ multiplies by $\sqrt{2k_i/k_0^2}$, using spatial waves $e^{ik_i x_i}$ and evolution $e^{-iEt/\hbar}$. Zero of energy is the guide bottom. The shared conversion intertwines S. The spectral amplitudes in energy agree with WM1, while quadratic dispersion and a vacant guide are different platform assumptions from a linear chiral channel over a sea. Both arms and both comparison inputs use this same conversion.

Set $s=|x|/a$, $b=ak$, $W(s)=ma^2 V(as)/\hbar^2$ for a length a. On the half-line solve $Y''=(W-b^2)Y$ with even initial data $(1,0)$ or odd $(0,1)$. Use **sine** phases for both solutions, $Y(s)\sim C\sin(bs+\delta_j)$ at infinity for $j=e,o$. The even free solution is a cosine. Comparing outgoing to incoming coefficients with the free ratios gives the scattering operator
$$
 U_{\rm sc}=-e^{2i\delta_e}\Pi_e+e^{2i\delta_o}\Pi_o,\qquad
 \Pi_{e,o}=(I\pm S)/2 .
$$
The phases depend on b and commute with S. The zero relative wave number is a null set. The estimates below hold down to its limit without a positive relative speed cutoff.

With residual active arm phase $\theta$ the plus port has amplitude operator $(I+e^{i\theta}U_{\rm sc})/2$. The minus port uses the other sign and their effects sum to identity. Thus the **rejection** effect is
$$
 F_+=\sin^2(\delta_e+\theta/2)\Pi_e+
     \cos^2(\delta_o+\theta/2)\Pi_o,\qquad
 \|F_+-\Pi_o\|\le(\max_j\|\delta_j\|_\infty+|\theta|/2)^2 . \tag{1}
$$
The norm is on the two incoming bands. A symmetric scalar phase field obeys the same bound with its supremum. More general path errors need separate control. A delay that shifts only one guide usually depends on the ordering of momenta. It cannot just be inserted as a common function of b. For an additional unitary D multiplying the active scattering operator on either side, the change of the effect is at most $\|D-I\|/2$ by taking the real part. Thus matched free paths and independently bounded phase errors are substantive requirements.

## GM2 · PROVED · Tuning a finite square barrier

For constant height $V_0$ on $|x|\le a$ and zero elsewhere write $\alpha=a\sqrt{mV_0}/\hbar$ and $z=\sqrt{\alpha^2-b^2}>0$. At $s=1$ the ratios $Y/Y'$ of the hyperbolic solutions give
$$
 \delta_e=\arctan(b\coth z/z)-b,\qquad
 \delta_o=\arctan(b\tanh z/z)-b . \tag{2}
$$
The slopes at zero are $\coth\alpha/\alpha-1$ and $\tanh\alpha/\alpha-1$. Both decrease with $\alpha$ by differentiation, and the second is negative. The least possible larger absolute slope occurs when they have opposite signs and the same magnitude, at the unique positive solution $\alpha=\coth(2\alpha)$. This motivates tuning the **height** at a fixed width, with no delay compensator. Taking height to infinity at fixed a leaves both errors approaching $-b$.

A finite band check suffices. For $1.02\le\alpha\le1.05$ and $0<b\le.052$, $1.018<z\le1.05$. Both ratios lie between .74 and 1.29 by monotonicity. Since $x-x^3/3\le\arctan x\le x$ for $x\ge0$, both phases obey $|\delta_j|\le .29 b$. The [certificate](checks/range.py) checks the endpoint inequalities.

**Limit of phase compensation.** No bounded short-range barrier in GM1 yields the exact nominal compressed effect on this entire band, even with an arbitrary common phase field symmetric under orbital exchange. For positive k the transmission amplitude $t=(U_e+U_o)/2$ cannot vanish, where $U_e,U_o$ are the two eigenvalues in GM1. For compact support a scattering solution with zero incoming wave on the right and zero transmission would vanish there and hence everywhere by uniqueness. With a Gaussian tail, a solution with both asymptotic coefficients zero on the right obeys the homogeneous integral equation from infinity with kernel bounded by $1/b$ times W, by variation of constants. Its bounded supremum on a far enough tail is bounded by itself times $\int_{\rm tail}W/b<1$, again forcing zero.

Exact calibration requires zero rejection on the two identical packets. Their product is nonzero almost everywhere on the band square, so positivity forces $e^{i\theta}U_e=-1$ there. Then the odd rejection probability is $|U_e-U_o|^2/4=1-|t|^2<1$ almost everywhere. For any orthogonal unit signal and this reference the odd weight is $1/2$. Its rejection therefore lies strictly below $1/2$. This proves the obstruction to exact equality for this readout. Small uniform errors remain possible.

## GM3 · PROVED · Smooth profiles and a controlled tail

Consider a family with $D=2.4$, $0<b\le .042$ and
$$
 .96e^{-s^2}\le W(s)\le1.02e^{-s^2}\quad(0\le s\le D),\qquad
 0\le W(s)\le1.02e^{-s^2}\quad(s>D).
$$
The Gaussian is a convenient envelope. A central Gaussian with an arbitrary smooth cutoff from D to 3 obeys it as well, so even a strictly finite relative range suffices. The result uses the envelopes on the **whole** indicated regions. An unscreened Coulomb potential or a soft tail inferred only from a peak value need not satisfy them.

In the core $c=W-b^2$ is strictly positive. Both fundamental solutions are positive with positive derivatives for $s>0$. For each parity $\ell=Y/Y'$ solves $\ell'=1-c\ell^2$, starting at zero for odd and positive infinity for even. Larger c lowers the ratio, as follows by scalar comparison, using $1/\ell$ with derivative $c-(1/\ell)^2$ at the even initial endpoint. This works for bounded measurable c by integrating the difference equation. For constant c over length d the transfer is exactly
$$
 \ell\mapsto\frac{\ell+T_c}{1+cT_c\ell},\qquad
 T_c=\tanh(\sqrt c\,d)/\sqrt c .
$$
It is increasing in the initial ratio, with limit $1/(cT_c)$ at infinity. Also $d(1-cd^2/3)\le T_c\le d$ by integrating $1-\tanh^2 x$ and using $\tanh x\le x$.

For a lower bound propagate from zero with the largest c on each cell, and for an upper bound from infinity with the smallest. Use 96 equal cells $d=D/96$ and bracket c on cell j from zero-based left endpoint $jd$ by
$$
 .96e^{-(j+1)^2d^2}-.042^2\ \le\ c\ \le\ 1.02e^{-j^2d^2}.
$$
Bound the numerator and denominator in opposite directions using the inequalities on $T_c$. Denote the resulting lower and upper bounds at D by l and r. The [receipt](experiments/range.txt) gives $2.06224<l\le r<2.75619$.

To include the tail let $\beta$ be the continuous angle of $(Y',bY)$, initially at D in $(0,\pi/2)$. Direct differentiation gives
$$
 \beta'=b-(W/b)\sin^2\beta,\qquad
 \beta(D)=\arctan(b\ell(D)).
$$
It stays nonnegative by comparison at zero and $\beta(D+z)\le b(r+z)$ for $z\ge0$. The phase $\beta(s)-bs$ decreases to a limit. Its remaining change in magnitude is at most b times
$$
 C=1.02e^{-D^2}\int_0^\infty e^{-2Dz}(r+z)^2dz
 =1.02e^{-D^2}\left(\frac{r^2}{2D}+\frac{2r}{(2D)^2}+\frac{2}{(2D)^3}\right).
$$
This follows from $|\sin\beta|\le\beta$ and includes all material outside the core. Hence
$$
 -\left(D-l+.042^2 l^3/3+C\right)
 \ \le\ \delta_j/b\ \le\ r-D .
$$
Both magnitudes are below .357 by the certified arithmetic. There is no sampling of energies or assumption that the potential is constant within a cell. The proof simultaneously covers a range of profiles.

## GM4 · NUMERICAL · Energy, phase and calibration budgets

Use the [NIST 2022 CODATA listing](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), rows electron mass, Planck constant, reduced Planck constant and elementary charge. The electron mass is $9.1093837139(28)\,10^{-31}$ kg. Use its central value in the illustrative fixed mass $m=0.067m_e$. The defining SI values are $h_{\rm P}=6.62607015\,10^{-34}$ J s, $\hbar=h_{\rm P}/(2\pi)$ and $e=1.602176634\,10^{-19}$ C. No material parameters have been measured. The energy unit $h_{\rm P}/T$ is about $41.36$ microelectronvolts. The maximal relative wave number is in $[.0051516780,.0051516781]$ inverse nm. The [script](checks/range.py) and [output](experiments/range.txt) check two frozen examples.

| Potential | a | Height at center | Maximum b below | Port error at most | Including relative timing |
|---|---:|---:|---:|---:|---:|
| Square, full width 20 nm | 10 nm | 12.2 meV | .052 | .0002427364 | .0004698812 |
| Gaussian core with permitted cutoff | 8 nm | 17.6 meV | .042 | .0002400641 | .0004672088 |

In the second row take $V(as)=17.6e^{-s^2}$ meV before cutoff. Both rows include a common scalar arm phase uncertainty $|\theta|\le .001$ radians. Propagation delays between arms require separate matching. The final column adds a **reference-to-signal** alignment error of at most 20 fs. To see why, compress (1) on the actual independent reference. Compression cannot increase the operator error. The corresponding ideal effect is $(I-P_{\rm actual})/2$ by WM1, so replacing the reference by the desired one costs at most $\pi\sqrt{1/3-2/\pi^2}\,|\Delta t|/T$ by [WM3](../phase-027-memory-witness/MOTION.md). A relative shift leaves the reference in band. Thus the table bounds probabilities uniformly even after tensoring the effect with identity on an arbitrary spectator and testing correlated states.

**CONDITIONAL · Use in YT1.** Each row leaves at least .00002 in the .0005 allowance for *all* other systematic errors together, conditional on the earlier history. In the stated ideal scattering model, even spending that remainder gives target rejection below .0005 and orthogonal rejection above .4995. Test the common packet and the identical energy histogram delayed by T, orthogonal by [WM4](../phase-027-memory-witness/MOTION.md). Change internal labels independently. An observed change beyond errors would challenge isolation, identical dispersion or the label-independent interaction. Turning off the potential should put both inputs entirely in the plus port with matched paths. Count every run. For use beyond the specified band first perform the trusted energy-band split and use the outside fair coin of WM1. Other carrier sectors need detection or a certified absence. Missing calibration readings count as rejections under [YT1](../phase-027-memory-witness/TEST.md). Their impact on a two-sided claim must fit the budget.

The program uses rational operations, directed rounding to $10^{-24}$ for propagated bounds, integer square roots and a Machin interval for $\pi$. For positive exponent $x\le6$ the polynomial through degree 40 has a remainder at most its last term times $x/(41-x)$ by a geometric series. Reciprocal bounds give the negative exponent. Run from this phase directory with

    python3 -I -S -B -W error checks/range.py

The necessary core interactions are much larger than the signal kinetic energies. Whether such an effective interaction is possible while avoiding other transverse channels, mode conversion, environmental records and interaction in the nominally free arm is unresolved. Equality of guide masses, a common energy origin, the complete profile, independent reference supply, coherent path routing and matched dispersion all require independent evidence. No finite scattering time or minimum relative speed follows from the certificate.

## GM5 · NO-GO · Cutting the interaction off along the guides

Finite range in the **relative** position in GM2–GM3 still allows collision anywhere along the guides. Now replace V by a bounded real potential $V_L(x_1,x_2)$ confined to a finite center interval and finite relative range. The proof also covers the Gaussian tail above times a bounded compactly supported center envelope. In either case it obeys short-range decay in two dimensions and
$$
 |V_L(x_1,x_2)|\le C_L w(x_1)w(x_2)
$$
for some nonnegative $w\in L^2\cap L^\infty$, by enclosing a compact set in a square or using Gaussian decay at bounded center. Keep the same free comparator, matched routing, plus-port readout and asymptotic scattering convention. Allow deflected or reflected outputs and count the full port. The obstruction does not presume separate momentum conservation in this modified model.

Let $\varphi_t$ denote the freely evolving target in a single guide with normalized wave-number amplitude $f(k)$ supported in the positive band. Then $A(t)=\|w\varphi_t\|_2$ is in $L^2(dt)$. In fact for each position, Plancherel in time and the strictly increasing frequency $\hbar k^2/(2m)$ give
$$
 \int_{\mathbb R}|\varphi_t(x)|^2dt
 =\int\frac{|f(k)|^2}{\hbar k/m}\,dk\le1/v_{\min},
$$
where $v_{\min}>0$ is the smallest **individual** group speed and the spatial Fourier normalization is $1/\sqrt{2\pi}$. Integration against $w^2$ proves the assertion.

For $\Psi_n=\varphi_{-nT}\otimes\varphi_0$ the scattering operator $S_L=W_+^*W_-$ obeys
$$
 \|(S_L-I)\Psi_n\|
 \le\|(W_--W_+)\Psi_n\|
 \le\frac{C_L}{\hbar}\int_{\mathbb R} A(t-nT)A(t)\,dt
 \longrightarrow0 .
$$
The first inequality uses the isometry of the outgoing wave operator. The second integrates the derivative of $e^{iHt/\hbar}e^{-iH_0t/\hbar}$ between the two limits, using the potential bound and the freely evolved product. These inputs are in the free Hamiltonian domain. The translated correlation tends to zero by approximating A by compactly supported functions in $L^2$.

Consequently at every fixed finite length the raw plus probability on these orthogonal alternatives tends to one, or $\cos^2(\theta/2)$ with a constant residual phase. At zero phase the compressed effect therefore differs in norm by at least $1/2$ from the nominal orbital test. No length gives the uniform bilateral calibration in GM4 on all band inputs for this readout. Long delays can defeat that calibration even with arbitrarily accurate short-delay calibration. A one-sided lower bound on rejection, a restricted delay family, different readout or active recapture would require separate analysis. This result concerns bounded local potentials and does not treat a singular contact by the displayed norm estimate.
