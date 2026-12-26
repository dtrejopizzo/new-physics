# Independent aperture check for the 160-sine receivers

12 December 2026 · [Phase](README.md) · [Design](DESIGN.md)

## Record check

Reviewed the [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [state](../../05-meta-and-planning/02-STATUS.md), [goal](../../05-meta-and-planning/05-GOAL.md), the [research brief](../../01-context/RESEARCH-BRIEF.md), the [mathematical screen](bibliography/MATH-REVIEW.md), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) (20)–(23) and Appendix A, [interval program](checks/wide.py) and its [retained integer inputs and reported outcomes](experiments/wide.txt). Checked the project and context for principal values, sine integrals and independent quadrature. This is a post-selection check on prescribed gates. It proposes no further optimizer or hardware.

## Pre-run specification

The input outcomes are already public within this record. Before running the independent calculation, fix the following tests.

- Replay all three rounded 160-sine pairs in the order of the original targets, highlighting $\lambda=10^{-6}$. Embed the integer coefficients directly. Work in binary64 with deterministic Python standard-library functions. No seed, optimizer, external data, imported project code or cached matrix.
- At 320 and 384 Gauss–Legendre nodes on $(0,1)$, synthesize each raw pair and its derivatives pointwise. Gram–Schmidt in the sampled inner product. Evaluate the derivative cost by quadrature, the signal by its exact sinc form and the filled sea by double quadrature of the antisymmetrized principal value, including its continuous diagonal limit. Check the sign and normalization independently on the functions $1,s$. Compare the three compressed sea entries across grids.
- Compute all eight word probabilities and the best success from all four word maxima without a fixed decoder. Require each word and score to agree with the recorded values within $2\times10^{-10}$ absolute and $B$ within $2\times10^{-6}$ absolute on each grid. Apply the same tolerances to inter-grid differences, including $2\times10^{-10}$ for sea entries. Require Gram, sum and sign-control errors below $10^{-11}$, valid probabilities, the same winning labels, and crossing of the corresponding targets. As a sensitivity test reverse the sea sign alone on the primary pair and require a change above $10^{-4}$ in at least one word.
- The check is numerical. Agreement does not independently certify the quoted interval widths or settle physical drive costs, achievable hardware response or global optimality.

### Change after the first run

All three physical pairs passed the first order, 320. The deliberately reversed sea caused the program to stop with an arithmetic error on the validity test for probabilities. The same positive-band orbital would then be added inside the filled band. The resulting covariance need not be a contraction. Before replaying, separate computation of the formal word expressions for this deliberately inconsistent control from validity testing for the actual physical pairs. Print the minimum formal weight, require at least one invalid value and retain the original change threshold. Do not assign a decision probability to that control. Preserve all acceptance tests on the physical runs.

## Analytic checks

**PROVED — scaling of the profiles.** Put $s=t/T+1/2$, $y=2s-1$ and use $\mathrm ds=\mathrm dy/2$. Since $\mathrm d\nu=\mathrm dq/T$, the inverse Fourier transform of $\sqrt{T}\,A_j(q)$ multiplied by $\sqrt{T}$ gives

$$
 b_j(y)= e^{-i\pi(21/20)y}
   [\operatorname{sinc}(y-j/2)+\operatorname{sinc}(y+j/2)],
 \qquad \operatorname{sinc}(z)=\frac{\sin(\pi z)}{\pi z}.
$$

The value at zero is one. This follows by splitting the cosine into two exponentials and integrating each over $[-1,1]$. The added orbital restricted to the aperture has dimensionless amplitude $(b_1\pm i b_3)/\sqrt2$. No normalization after restriction is allowed. The common carrier is measured from the Fermi edge and the plus label has negative covariance by Paper 02 (21). This identifies the labels even when a simultaneous change of conventions would leave success invariant.

**PROVED — sign of the compression.** With Paper 02's positive sign in the forward Fourier transform, the occupied half-line contributes the integral of $e^{2\pi i v(s-t)}$ over positive dimensionless $v$. Inserting $e^{-\epsilon v}$ gives $1/(\epsilon-2\pi i(s-t))$. Its real part converges to half a unit point mass and its imaginary part to $(2\pi)^{-1}\operatorname{pv}(s-t)^{-1}$. Indeed the real part integrates to $1/2$ on the line and tends uniformly to zero away from the origin. In the imaginary part, exchanging $s,t$ cancels the constant on the diagonal and leaves a bounded quotient for the smooth inputs here. Thus for $\langle f,g\rangle=\int_0^1\overline f g$ one gets

$$
 \langle f,Ag\rangle=\tfrac12\langle f,g\rangle+
 \frac{i}{4\pi}\int_0^1\!\!\int_0^1
 \frac{\overline{f(s)}g(t)-\overline{f(t)}g(s)}{s-t}\,\mathrm dt\,\mathrm ds .
$$

On the diagonal the quotient is $\overline{f'}g-\overline f g'$. Counting off-diagonal pairs once and half-weighting the diagonal gives the $i/(2\pi)$ multiplier in the program. Substitution of $f=1,g=s$ gives $1/4-i/(4\pi)$.

**PROVED — sine matrix for this convention.** For $e_n(s)=\sqrt2\sin(n\pi s)$ the principal part vanishes at equal parity by reflecting both variables about the midpoint. At opposite parity let $a=n\pi$, $b=m\pi$. On the lower triangle set $u=s-t>0$. Integrating the antisymmetric numerator in $t$ gives

$$
\begin{aligned}
 \int_0^{1-u} [e_n(t+u)e_m(t)-e_n(t)e_m(t+u)]\,\mathrm dt
 &= -\frac{2[\sin(bu)+\sin(au)]}{a-b}
    -\frac{2[\sin(bu)-\sin(au)]}{a+b}\\
 &= -4\,\frac{a\sin(bu)+b\sin(au)}{a^2-b^2}.
\end{aligned}
$$

The first equality uses $2\sin v\sin w=\cos(v-w)-\cos(v+w)$ and $\cos(a\pm b)=-1$. Divide by $u$ and integrate from zero to one. For opposite parity this yields

$$
 \langle e_n,Ae_m\rangle=-\frac{2 i}{\pi^2}
 \frac{n\operatorname{Si}(m\pi)+m\operatorname{Si}(n\pi)}{n^2-m^2},
 \quad \operatorname{Si}(x)=\int_0^x\frac{\sin v}{v}\,\mathrm dv .
$$

The equal-parity entries are $\delta_{nm}/2$. This independently checks the analytic expression used in the interval program. The numerical replay uses the double integral directly.

## Replay and results

From this phase directory run

~~~sh
python3 -I -S -B checks/independent5.py
~~~

The [program](checks/independent5.py) uses only the standard math module. The gate expansion is in $e_n$ for $1\le n\le160$, integer coefficient components in units of $10^{-9}$. Check the [saved output](experiments/independent5.txt) against [the interval record](experiments/wide.txt). All 1,920 embedded integer components were compared to those input lists. A second run with only the script copied to an empty temporary directory reproduced the saved output byte for byte under CPython 3.9.6.

**NUMERICAL — prescribed pairs.** Both orders pass all physical tests. At transmission $4/5$ the occupied output covariance uses a single factor $4/5$ on both sea and signal. In both grids and all three pairs only word 10 favors the plus preparation. The last column compares with the original target assigned to that pair.

| Penalty used to select the pair | $B$ | Equal-prior success | Margin over target |
|---:|---:|---:|---:|
| $2\times10^{-5}$ | 541.3217915 | 0.66491806398 | 0.00004920230 |
| $4\times10^{-6}$ | 988.9400425 | 0.66694282878 | 0.00014129176 |
| $10^{-6}$ | 1642.0816094 | 0.66762300186 | 0.00012300186 |

For the last pair the ordered probabilities are

| Preparation | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| $+$ | 0.04579075224 | 0.53061243625 | 0.03965597114 | 0.38394084037 |
| $-$ | 0.09102209414 | 0.19536643252 | 0.23889023439 | 0.47472123894 |

For a more detailed diagnostic, compare the values returned by the program's evaluate function before formatting. For each case the first ten components are success, $B$ and the eight words, in the order of the embedded lower endpoints converted to binary64. The last three are the independent entries of the compressed sea. Across the two runs the largest observed absolute difference from the rounded references was below $2.3\times10^{-16}$ for words and success and $5.5\times10^{-11}$ for $B$. The largest inter-grid difference in a sea entry was below $1.7\times10^{-16}$. These are observed discrepancies on this machine, with no implication of an error enclosure at that scale.

**NUMERICAL — inconsistent sign control.** Replacing the sea alone by its complement in the last pair gives a minimum formal weight of $-0.0662051202$. This test detects a Fourier-sign mismatch. A consistent change of the Fourier convention would also transform the input band and the profiles. The deliberately mismatched case is inadmissible.

**OPEN — scope.** This replay checks the selected gates against the aperture law in Paper 02. It does not test stationarity, optimality within the 160-sine space, the interval arithmetic implementation as a whole, or feasibility at any specified drive pole. Those need independent arguments.
