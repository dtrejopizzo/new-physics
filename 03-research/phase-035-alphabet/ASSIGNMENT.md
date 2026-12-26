# One more message and the normalization of the decoder

## Record check

13 December 2026. See the [design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 034-26](../../05-meta-and-planning/ROUTES-INDEX.md), [prior results](bibliography/PRIORITY.md), [QM1–2](../phase-032-three-packets/MARGINALS.md), [QN1–3](../phase-032-three-packets/NINE.md), [SD1–3](../phase-033-single-shot/DUAL.md), [SVC1–2](../phase-033-single-shot/CERTIFICATE.md) and [ROA1–4](../phase-034-full-record/ORDER.md). Searches included minimal parent, kernel, probability allocation, normalized response, nonnegative factorization, pointwise and mass constraints in the record, context and [sources](bibliography/). The trigger for 034-25 is the alphabet budget. A freely chosen joint measurement, a signed inverse and a choice of table depending on the later request do not qualify. The one-dimensional calculation below specializes known linear feasibility and stochastic comparison. Priority for this comparison is open.

## ALT1 · PROVED · A sharp criterion with one redundant output

In QN1 coordinates let R be the matrix whose rows are the report coefficients. An input column has one trace component and eight real coordinates. Thus $R^t\mathbf1=e_0$. Use ten reports with rank nine. Fix a right inverse $D$ of $R^t$, written with ten rows, and impose $De_0=\mathbf1$. Such an inverse exists by replacing the first column by ones. Let n span the kernel of $R^t$. For a marginal A let $\mu=\mathrm{tr}(A)/3$, the law on the maximally mixed input. Write r for its column of coefficients per unit $\mu$, so $\int r\,d\mu=e_0$. All formulas concern densities almost everywhere. A known target law on the three-packet span has bounded r by finite dimension and positivity.

At reciprocal visibility $t\ge1$, define
$$
 b_i(y)=1+\frac{D_i r(y)-1}{t},\qquad
 g_+(y)=\min_{n_i>0} b_i(y)/|n_i|,\qquad
 g_-(y)=\min_{n_i<0} b_i(y)/|n_i|.
$$
Assume both signs occur. A normalized positive density per report exists **if and only if**
$$
 b_i\ge0\ (n_i=0),\qquad
 \frac{n_i b_j-n_j b_i}{n_i-n_j}\ge0\quad(n_i>0>n_j),\qquad
 \int g_+\,d\mu\ge0,\quad \int g_-\,d\mu\ge0. \tag{1}
$$
All tested reports here have nonzero effects. This ensures absolute continuity of any valid row by taking traces of the output law. The same test constructs a sufficient decoder for a signed approximate matrix R, where we only seek densities satisfying the affine equations. The physically calibrated law is handled separately.

**Proof.** All solutions of the pointwise equations $R^t k=e_0+(r-e_0)/t$ have the form $k=b+n h$. Nonnegativity requires $-g_+\le h\le g_-$ and the zero-coordinate tests. This interval is nonempty exactly under the pair inequalities. Every entry of b has integral one. Thus h must have zero integral, requiring the two integral inequalities. Conversely let $u=\int g_+\,d\mu$, $v=\int g_-\,d\mu$. For $u+v>0$ choose
$$
 h=(u g_- -v g_+)/(u+v).
$$
It lies in the interval and integrates to zero. If both integrals vanish take either endpoint. These functions are measurable, and positive scaling of n changes no feasibility decision. If a zero effect is present its law may be set to $\mu$ after removing it from the problem. Apply the construction separately to the requested marginals and draw independently conditional on the same message. Each incident trial, including rejection, gives outputs. The coupling of the two ideal sharp observables is unspecified.

**Invariant content.** Choosing another section of the same trace changes b by a multiple of n of zero mean. It translates both endpoints equally and leaves all feasibility tests unchanged. Conjugating states and effects, or making an invertible change of Hermitian coordinates with its dual transformation, preserves the test. The pointwise tests describe which target directions fit. The two integrals encode probability budgets that a signed inverse or directional hull alone can miss. For nine independent rows the kernel vanishes and this reduces to SD1.

## ALT2 · NUMERICAL · A deterministic ten-message encoder

Use the unchanged LF4 raw measurement, before any optional downstream replacement. The [table driver](checks/table.py) takes 8625 digits in QN2 order, assigned to bright messages 0 to 8. All remaining incidents go to message 9. The [receipt](experiments/table.txt) gives assignment digest, counts and grouped matrix in units of $10^{-12}$. Keep these rounded first nine rows and complete the tenth by subtraction. Input contractions, integration, end sites, weights and error budgets are those of QN2 and [the raw synthesis](../phase-034-full-record/checks/channel.py). The modeling error in each column is below $10^{-9}$ in half one-norm before rounding. Rounding and completing add at most $4.5\cdot10^{-12}$ per column. We use $1.1\cdot10^{-9}$. The singleton rejection in the apparatus remains a single message. The decoder may not retrieve the cell index from any other source.

**Choices after inspection.** See [search record](checks/SEARCH.md). An unrestricted density at every direction looked much better until its mass was checked. The retained selection optimized both parts of (1). The label counts, coefficients, arithmetic choices and test levels all depend on this search. The proof below uses only the fixed table.

## ALT3 · NUMERICAL · Pointwise verification and response cap

Run the [assignment check](checks/assignment.py) and [direction check](checks/spectra.py) and compare the [assignment receipt](experiments/assignment.txt) and [direction receipt](experiments/spectra.txt). Take
$$
                 t=11.12 .
$$
The check computes $X=R(R^tR)^{-1}$, $n$ proportional to the negative of the first column of $I-XR^t$, normalized to unit positive sum. For the nominal rational Gram matrix $\widehat G$ with the printed overlaps, let o be the QN1 coordinate column of the maximally mixed state. Use $D_i=X_i+(1-X_{i0})o^t$. Direct rational checks give $R^tD=R^tX=I$. The positive indices are 1, 2, 4, 6 and 7. All other indices are negative and $\min|n_i|>.022$.

Use the **true** Gram matrix G and $P=G^{-1}$. For an input coefficient vector $x=(z,b,d,e,c,p,q,r,s)$ write $B(x)$ for its Hermitian lower-entry array as in SD3,
$$
 (z-b-c-2\Re(G_{02}(p+iq)+G_{12}(r+is)), b,c,d,e,p,q,r,s).
$$
Thus $\operatorname{tr}(G B(x))=z$. For the spectral, incident temporal and position amplitude rows w, put $B_i=B(D_i)$ and
$$
 b_i=\frac{w[3 B_i+(t-1)P]w^\dagger}{t\,wPw^\dagger},\qquad
 B_{ij}=\frac{n_i B_j-n_j B_i}{n_i-n_j}.
$$
Shared nonzero envelope and Jacobian factors cancel. The true coefficients correspond to state coordinates defined using G. We use the printed Gram only to choose a section and to perform the finite tests.

**Transfer.** Each complex overlap error is below $3\cdot10^{-12}$ by QN2 and rounding. Both Gram matrices lie between .995 and 1.005 times I, hence the inverse changes by less than $10^{-11}$. The driver checks squared coefficient Hilbert–Schmidt norms below 150 for the printed X and D matrices (also visible from the exact ceilings), and below 70 for each pair. Only the first diagonal changes under the trace convention, by below $3\cdot10^{-10}$ for these arrays. Each of the 25 paired arrays at the printed Gram agrees with the independent table in [ACS1–3](SPECTRA.md) within $10^{-8}$ entrywise. Changing to the true arrays changes the projected cost by less than $10^{-6}$ since $wPw^\dagger>.99\|w\|^2$. Thus the certified cost below 11.05 with the overlap allowance implies all pair tests at 11.12. The simultaneous test includes the exterior tails on both lines.

**Upper bound on the responses.** For either sign and any opposite j, every nonnegative solution of (1) satisfies
$$
 k_i \le (1+|n_i/n_j|)\frac{w[3 B_{ij}+(t-1)P]w^\dagger}{t\,wPw^\dagger}.
$$
Indeed the right side is $k_i+|n_i/n_j|k_j$. For each i take the convex average of two such bounds in the program. The printed tenths are strict upper tests using all three leading principal minors against the printed P. For example for index 4 mix partners 0 and 3 with weights .4 and .6. The maximum of the ten tests is 6.8. Allow .01 for transfer. This safely covers both numerator and denominator changes by the preceding bounds, $1+|n_i/n_j|<15$ and the Gram spectral floor. In particular
$$
                       0\le k_i\le6.81. \tag{2}
$$
This argument applies to the full decoder once the integral tests have been checked.

## ALT4 · NUMERICAL · Integrated interval tests

Set $H_i=(3 B_i+(t-1)P)/(3t|n_i|)$. Restore the envelope on the spectral band. Restore $1/\sqrt{2\pi}$ in the two conjugate amplitudes. The true integrands of the two mass tests are simply
$$
       \min_{\pm n_i>0} w H_i w^\dagger .
$$
There is no division by a small density. The change in any H from using printed overlaps is below $10^{-8}$ in norm by ALT3. The printed upper bounds on their norms from the Hilbert–Schmidt norm are 10, 6, 10, 7, 5, 11, 11, 5, 9, 26. We use 27 as a common bound and 110 for their sum. Each component of w has squared integral one by the Fourier isometry, so the integrated cost of using printed overlaps is below $3\cdot10^{-8}$.

The receipt gives composite trapezoid sums for the two minima and total intensity. In increasing order of target, the smaller sum exceeds .2264 on the band, .2130 on the time window and .2127 on the position window. The latter windows are $[-80,80]$ in the respective dimensionless variables. The calculation uses $2/65536$ in u and $1/64$ on the Fourier lines.

**Lower enclosure.** On each mesh interval the minimum of the linear interpolants is at least the interpolant of the endpoint minima, by concavity of minimum. Each quadratic function differs from its interpolant by at most $h^2\sup|f''|/8$ at mesh h. An integrated bound for a family on a line is $h^2\sum_i\int|f_i''|/8$. Indeed the absolute linear-interpolation Green kernel integrated in the evaluation variable is $(s-a)(b-s)/2\le h^2/8$ at a source point s in an interval $[a,b]$. Sum the errors to dominate their maximum. For the trace no minimum is taken and the same estimate works both ways.

- On the band, each amplitude and its first two derivatives have moduli at most 1, 74 and 6200 by differentiating the cosine and phases on $u\ge .05$. The bound for a quadratic is $6\cdot27(74^2+6200)$ on the second derivative. Apply the common pointwise error before taking the minimum. The integrated cost is below .00045.
- On either Fourier line remove the same midpoint phase as in SVC1. The absolute centered frequency is at most one. Thus $\|w\|_{L^2}^2=3$ and the squared norms of the first and second derivatives are at most three by Plancherel. Cauchy–Schwarz on the differentiated quadratic gives $\int|f_i''|\le12\|H_i\|$. The integrated interpolation cost is below .041 for either envelope and .000367 for the trace. Both printed traces exceed 2.99994. The missing true intensity on either line is below .00044, so omission of both ends together costs less than $27(.00044)$ on either test.

**Arithmetic.** The [driver](checks/assignment.py) reuses the 33 coefficients of the [SVC1 block rule](../phase-033-single-shot/CERTIFICATE.md), with fewer advances than its longest window. Within each block it evaluates the three polynomials by Horner division with $|t_{\rm local}|\le1$. Each step costs at most one unit of $10^{-32}$ per real part. The Taylor remainder $\sqrt2\,4^{33}/33!$, 33 coefficient integration errors below $10^{-12}$ each including fixed-point arithmetic, and these divisions give component errors below $5\cdot10^{-11}$. On the band the roots and phasors use the same arithmetic without quadrature, well within this allowance. With row norm below 2.5 before Fourier normalization and matrix norm below 27, per-node quadratic error is below $2\cdot10^{-8}$, including coefficient truncations. The trapezoid sum error is below .000004 even over width 160. Taking a minimum does not increase the uniform error. Rounding the printed sums down at $10^{-9}$ is conservative.

All six true integrals therefore exceed .15. In particular the decoder may interpolate the endpoints with a constant probability depending only on the target. This completes the two separate requirements of (1).

## ALT5 · PROVED · Transfer through a calibrated response

Let $\Delta=R_{\rm actual}-R$ include synthesis, rounding and calibration. Define $A=X\Delta^t$, so $R^t(I+A)=R_{\rm actual}^t$. Suppose $A\mathbf1=0$ and each row has half one-norm at most $\eta<1/2$. Let k be a normalized nominal sampler with $0\le k_i\le B$ at cost t. For a higher cost T define
$$
      k_{\rm actual}=(1-t/T)\mathbf1+(t/T)(I+A)^{-1} k.
$$
Multiplying by the actual measurement gives the required marginal with visibility $1/T$. The rows integrate to one because $A\mathbf1=0$. On bounded column functions, $\|Ak\|_\infty\le\eta B$ by the row cancellation. The Neumann series therefore bounds the change before mixing by $\eta B/(1-2\eta)$. Positivity follows for
$$
 T\ \ge\ t\left(1+\frac{\eta B}{1-2\eta}\right). \tag{3}
$$
This argument does not require the nominal inverse to have trace-one rows, or the signed approximate matrix to be a physical apparatus.

## ALT6 · CONDITIONAL · Uniform guarantee in the declared model

The zero row sum condition holds by completion. For each row $x=X_i$ the nominal numerical error costs less than $24(1.1\cdot10^{-9})$ by the checked coordinate one-norm and ALT2. The represented Hermitian operator $S B(x) S^\dagger$ has trace norm below 21.4 by $\sqrt3(1.005)(\sqrt{150}+3\cdot10^{-10})<21.4$. A raw TV error at most .0005 on **every** input therefore costs at most $.0005(21.4)$ on this row after grouping, by positive and negative parts. Take $\eta=.01075$, $B=6.81$. Equation (3) needs a cost below 11.96. Hence **visibility 1/12 is achievable**, and .08 follows by extra independent replacement with the mixed-state marginal. At nominal calibration alone one can use $\eta=3\cdot10^{-8}$. The table is fixed, and the exact decoder uses the known actual linear response. With unknown drift one instead keeps the nominal physical decoder and incurs at most .0005 TV on its output by contraction.

The visibility is an incident-law contrast. No claim is made about a sharp event pair, a physical arrival clock without the QM1 interface, the probability of correctly guessing a message or a universal measurement of arbitrary qutrit POVMs. The cost of any continuous-law sampler includes computing the required densities and integrals. A finite implementation control is given in the [trial](TRIAL.md).
