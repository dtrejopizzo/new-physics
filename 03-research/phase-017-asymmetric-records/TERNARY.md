# A three-state test that no fixed finite binary menu can replace

## Record check

12 December 2026. Read the [design and amendments](DESIGN.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 016-20](../../05-meta-and-planning/ROUTES-INDEX.md), [original brief](../../01-context/RESEARCH-BRIEF.md), [ID6](../phase-009-information-disturbance/EQUIVALENCE.md), [BG1](../phase-014-background-floor/DUAL.md), [SA1](../phase-015-spatial-scores/ALLOCATION.md), [MT2–MT4](../phase-016-matched-encodings/SIGNATURE.md), [the two-atom case](PAIR.md) and [prior comparisons](bibliography/). Searches included all priors, binary comparisons, directional tests, truncated positive parts, piecewise linear functions and multi-action simulation. The changed symmetry triggers 016-7. The finite comparison problem here is about data measured on the **target** distribution at fixed settings. It is distinct from the number of score vectors used to certify the price in a dual problem. A comparison using all priors and all pairs was already sufficient in ID6.

## AN1 · PROVED · A sharp local cost

Use [AP1](PAIR.md) with $t=1/2$ and its two unit directions $n_1=(-4/5,3/5,0)$ and $n_2=-n_1$ in x,y,z order. Use the BR2 calibration and $X=(1,v n_x,v n_z)$, $Y=v n_y$, $v=0.133$. Use the projected coordinates of SA1. Write $k_+=k_{101}=b+d$, $k_-=k_{011}=b-d$, $C=c(X)-a_c a-b_c b$, and $Y=b_y d+c_y e$ where $C\pm e$ are the two C densities. Let
$$
 \kappa=\frac{b_y}{b_y+c_y b_c},\qquad
 Q=\frac{c_y c(X)-Y}{b_y+c_y b_c},\qquad
 R(n)=\min\{M(X),N(X),Q\}.
$$
Here R is a scalar function, unrelated to the symbol R for the reflected experiment in AP3. A bar denotes $t\int(\cdot)d\nu$ and $E$ denotes unscaled expectation. For **any** feasible law the pointwise inequality
$$
 b-u a-\kappa k_+\le R(n) \tag{1}
$$
holds. Indeed $b\le M-r a$ and $b\le N+ua$. Also $e\le C$ implies
$$
 b-\kappa k_+\le Q-\frac{c_y a_c}{b_y+c_y b_c}a .
$$
Integrating (1) and using $\bar k_+\le1,\ \bar b\le1$ gives
$$
 P_{\rm off}\ \ge\
 \ell(\bar X)+\delta_B+\frac{\delta_A}{u}(1-\kappa-t E R). \tag{2}
$$
For the last step the slope $\delta_B+\delta_A/u$ is strictly negative. Equality requires both individual B words fully used, and equality in (1) almost everywhere.

**Attainment on a family.** Let $\nu_P=(\delta_{n_1}+\delta_{n_2})/2$. There exists $\epsilon_0>0$ independent of the probability measure $\lambda$ on the sphere such that
$$
 \nu=(1-\epsilon)\nu_P+\epsilon\lambda,\qquad 0\le\epsilon<\epsilon_0 \tag{3}
$$
attains (2). The family permits arbitrary added angular support. No open neighborhood in the weak topology is asserted. We describe a decoder, including how to treat an overlap of labels.

* On the added part choose $a=[-N/u]_+$, $b=[R]_+$, $d=-b$ and $e=(Y+b_y b)/c_y$. Then $k_+=0$ and $b-u a=R$ since M and Q are strictly positive throughout the ball. For $N<0$ this is the no-B rule of SA1. Otherwise $a=0$, F and G are nonnegative, and $e\le C$ follows from $b\le Q$. For $e\ge-C$ use $Y+c_y c+(b_y-c_y b_c)b>0$ by SC1. Thus both C densities are nonnegative. All densities are uniformly bounded, for example by reciprocals of the positive raw centre weights.
* On the first original atom take $a_1=0$, $e_1=C_1$, $d_1=(Y_1-c_y C_1)/b_y$. Then $k_{+,1}=(b_1-Q_1)/\kappa$ and $R_1=Q_1$. On the second take $a_2=(b_2-N_2)/u$, $d_2=-b_2$, $e_2=(Y_2+b_y b_2)/c_y$, so $k_{+,2}=0$ and $R_2=N_2$. Both give equality in (1). These strict choices of active plane follow also from [AP2](PAIR.md). In particular $Q_2>N_2$ follows from $b_2>N_2$ and the last bound preceding (2).
* Set $p=t(1-\epsilon)/2$, $b_1=Q_1+\kappa/p$ and $b_2=(1-t\epsilon E_\lambda b)/p-b_1$. This forces $\bar k_+=\bar b=1$, hence $\bar k_-=1$. At $\epsilon=0$ these are precisely the [interior trial](experiments/calibrated.txt) of AP2. The only zero densities on the first atom are 110 and 010. On the second they are 101 and 001. These equalities are structural. All other densities and unused non-B capacities there have strict margins. The perturbations of the remaining inequalities go to zero uniformly because $p$ stays bounded below and the added densities are uniformly bounded. Equivalently the corrections depend continuously on $\epsilon$ and a bounded vector of added means whose closure is compact. Thus a single sufficiently small $\epsilon_0$ works.
* Assign remaining probability to failure after integration. A component of this decomposition by itself need not be a legal decoder. If labels coincide, take the conditional mean of the densities given the retained label. Conversely a target on a larger space with the same direction law is recovered by lifting each direction with its state-independent conditional label kernel.

This proves exact equality in (2) for (3) and explains why a projection onto x,z can miss a cost even at zero mean.

## AN2 · PROVED · One calibrated three-state decision suffices here

Write $L_i(n)=l_{i0}+v\,\boldsymbol l_i\cdot n$ for $M,N,Q$ with ordinary x,y,z coordinates. Take $a_i=50-l_{i0}$, $D=\sum_i a_i$, priors $a_i/D$ and input Bloch vectors $-\boldsymbol l_i/a_i$. The [interval calculation](checks/calibrated.py) checks $a_i>\|\boldsymbol l_i\|$ for all three. These inputs are physical mixed states. On the report branch the largest prior-weighted density relative to $\nu$ is $t(50-R)/D$. On the single null outcome take the largest of the three known weights for the complementary effect. The optimal success is
$$
 B_3=\frac{t(50-E R)+\max_i\{(1-t)a_i+t v\,\boldsymbol l_i\cdot E n\}}{D}. \tag{4}
$$
Thus the total effect and **one three-state discrimination probability** determine the local price. Equations (1)–(2) give a lower bound beyond this family. The [finite reduction](FINITE.md) addresses the broader problem. Neither the physical parent nor the optimization setting is varied when evaluating (4).

## AN3 · PROVED · Finite binary data are insufficient

Fix any finite list of binary tests on the logical input, with arbitrary pairs and priors chosen before the target law. Include every equal-prior binary discrimination probability as well, and fix any finite order of direction moments. There exist centered laws (3) with identical values of these data and the **entire projected x,z distribution** but distinct minimum off prices. The [spatial construction](ZAK.md) can also match both separate modular marginal effects, kinetic form and position second moment.

**Which functions can the data see?** For a fixed pair and prior the optimal single-copy success integrates the maximum of two affine functions on successful labels, plus a function of the known null effect. Thus, once mass and mean are known, it is enough to match a specified finite list of positive parts of affine functions. Equal-prior tests see only the antipodally even measure by MT1. Let J reflect y and let I denote inversion of n. For a real function f write
$$
 Tf(n)= f(n)-f(Jn)-f(In)+f(IJn).
$$
This is also integration against the signed four-point measure with coefficients $+,-,-,+$ in that order. It annihilates all functions of x,z and all even functions. We show $TR$ is outside the span of the transformed finite list and all transformed polynomials up to the stipulated degree, raised to at least one.

**The slope change on a circle.** On the sphere use the proper circle $M=N$, or $h=0$. Its antipodal circle is distinct since $h_0\ne0$. The two other equality planes with Q have a nonzero y coefficient. They and their images cannot contain this circle. A positive part of an affine function is smooth across a generic point of that circle unless its zero plane contains the circle. In the latter case the affine function is a scalar multiple of $M-N$, and the jump of the first derivative in a local coordinate $s=M-N$ is the same along the entire circle. A tangent zero at one point or an intersection with another circle is immaterial. Exclude the finitely many exceptional points. This argument applies also to every transformed positive part, and polynomial terms contribute no jump.

For R the jump is $-1$ on an arc where $Q>M=N$ and zero where $Q<M=N$, using increasing s and the right derivative minus the left one. For $R\circ J$ interchange the y signs. The two inverted terms are smooth at generic points. Opposite jumps for TR occur on two open arcs. Indeed choose
$$
 (n_x,n_z)=\frac{-h_0(h_x,h_z)}{v(h_x^2+h_z^2)},\qquad
 n_y=\pm\sqrt{1-n_x^2-n_z^2}.
$$
The two values of $Q-M$ are below $-1.92$ and above $1.39$ by the [enclosures](experiments/calibrated.txt). The strict inequalities persist on nearby arcs even after deleting any finite set. A constant jump cannot equal these two jumps. This proves the asserted independence. The obstruction is geometric and uses a cut limited by a third plane. The [literature comparison](bibliography/) discusses prior results on whole-plane slope changes.

**Positive witnesses.** On the space of finite formal sums of point masses, a linear functional vanishing on the kernel of a finite list factors through their joint image. Thus independence yields a finite linear combination of the signed four-point measures which kills all the required tests and moments but has nonzero integral of R. Equivalently, select evaluation points spanning the image of the list augmented by TR and solve a finite linear system. Denote the resulting signed measure by $\Delta$. Both mass and first moment vanish. It is odd under inversion and under J, so $|\Delta|$ is even. For $0<\alpha<1$ use
$$
 \lambda_\pm=\frac{|\Delta|\pm\alpha\Delta}{\|\Delta\|_{\rm TV}},
 \qquad \|\Delta\|_{\rm TV}=\int d|\Delta|.
$$
They are centered probabilities of common finite support with all stipulated matches. If a common centered auxiliary law is needed, mix it into both with the same weight below one. Substitute these laws in (3) with the same sufficiently small positive $\epsilon$. The prices differ by (2) because $\delta_A>0$ and the ternary integrals differ. Matching moments through order $k+2$ also matches Fisher derivatives through order k by MT4. Further common mixing with a centered spanning direction frame inside the added law ensures informational completeness if desired.

**Quantifiers.** The number of atoms may depend on the finite binary list. There is no uniform gap asserted as the list grows. This does not rule out a test chosen after inspecting a known support, a protocol using the whole prior field, or a branch-specific test on a smaller family. With finite support given in advance, individual polar caps can isolate the atoms. A classical choice between binary events with separate recalibration is different from evaluating the multiclass decision on the complete target record.

## AN4 · PROVED · No atoms are needed in the abstract comparison

This variant was added after the finite construction. In AN1 replace the two original atoms by equally weighted smooth probability densities on small opposite patches about their directions. Take one to be the antipodal image of the other. The same active planes Q and N hold strictly on the respective patches. On the first let $b_1(n)=Q(n)+\kappa/p$, retaining the first-atom choices of $a,e,d$ pointwise. On the second take the constant $b_2=(1-t\epsilon E_\lambda b)/p-E_1b_1$, where $E_1$ averages over the first patch alone. Retain the second-atom choices with $N,Y$ now evaluated pointwise. Both saturated B budgets and every structural zero remain exact. By the strict margins at the centers and uniform bounds on the added part, sufficiently small patches and sufficiently small positive $\epsilon$ suffice. Equality in (2) therefore persists.

Let $\omega$ be normalized sphere area and W the span of the transformed binary and moment functions of AN3. Put $\rho=TR-\operatorname{proj}_W TR$ in $L^2(\omega)$. This continuous function is nonzero by the jump proof and full support. It changes sign under either involution, so has zero mean, and $T\rho=4\rho$. Since T is self-adjoint, $\int R\rho\,d\omega=\|\rho\|_2^2/4>0$. The same identity with any matched function in place of R gives zero, including all first moments. Take the added parts with densities $1\pm\alpha\rho$ for $0<\alpha<1/\|\rho\|_\infty$. The laws have continuous strictly positive densities, are centered, match the stipulated summaries and differ in price. This is a result about direction laws. [AZ3](ZAK.md) uses a separate realization for the spatial resource constraints.
