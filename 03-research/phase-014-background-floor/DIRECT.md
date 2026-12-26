# Time and angle checks of the selected receiver

## Record check

12 December 2026. Read the [design](DESIGN.md), [routes through 013-23](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [joint record](../phase-012-joint-register/JOINT-TARGET.md), [preceding time check](../phase-013-charged-record/INDEPENDENT.md), [drive](../phase-013-charged-record/DRIVE.md), [allocation](FIXED.md), [fixed calculation](checks/fixed.py) and the pulse, price and decoder sections of the [new certificate](checks/certificate.py). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for endpoint, temporal modes, principal value, reflection, word probabilities and angular integration. The changed pulse and allocation require both a new test of the raw control and a check of the weighted integral. These are numerical checks of the existing model with no priority claim.

## Protocol

Use the three 21-entry integer rows TABLE and transmission TAU in millionths exactly as specified in the certificate, with $q=1$, $v=0.133$. The independent variable for drive and orbital integration is $s=t/T+1/2$ on $(0,1)$ at $T=100$ ps. Retain the zero-temperature sea, the empty memory, one-pole command at 112 GHz and the original carrier. Recompute the waveform and the decoder from the inputs. Use Gauss–Legendre time orders 192 and 288. Check the eight words for each of six Pauli poles and source off, positivity on the qubit, normalization, the reflected pairs and a separate oblique state. For the charged allocation integrate out the azimuth on each switching interval and use 32 and 64 Gauss nodes per remaining panel, keeping 18 and 24 reflected pairs of rotor blocks respectively. No fitting or search.

The [program](checks/direct.py) adapts the reviewed [temporal.py](../phase-013-charged-record/checks/temporal.py). It uses deterministic binary64 arithmetic in Python 3.9.6 with the standard library only, no local imports or runtime inputs. Run from this directory to reproduce the [output](experiments/direct.txt).

    python3 -I -S -B -W error checks/direct.py

The absolute tolerances are $10^{-13}$ for quadrature mass, $10^{-11}$ for the orbital, symmetry, probability and decoded-total identities, $10^{-10}$ for matrix inverse residuals, and $10^{-8}$ for integrated coupling against its analytic value and for agreement between runs. Require all smallest effect eigenvalues and off probabilities positive, RMS below two, positive allocation margins, central supply above one and loads strictly between zero and one for 001, 010, 100, 110 and 111. Each test uses the unrounded values.

## BD1 · NUMERICAL · Raw probabilities and command

Use [CI1](../phase-013-charged-record/INDEPENDENT.md) with the new integer rows. Expand in $\sqrt2\sin(k\pi s)$ with even coefficients multiplied by $i$, then Gram–Schmidt the sampled complex functions in order, applying the same transformation to their derivatives. For the resulting $x,y,z$ take $(x+i y)/\sqrt2,(x-i y)/\sqrt2,z$ at transmissions $0.8,0.8,0.491479$. The sharp negative-frequency projection uses the time principal value integral in [JD1](../phase-012-joint-register/INDEPENDENT.md), including the derivative on the diagonal. The constant and linear test functions check the sign $\langle 1,P_-s\rangle=1/4-i/(4\pi)$. Compute the signal amplitudes from the two original sinc profiles with their carrier. Form the full complex covariance and use inclusion-exclusion on its occupied principal minors. For source off set just the excess amplitudes to zero.

In ascending binary order 000 through 111, the receipt gives the seven probability vectors and all raw rows. The row coordinates here are $(w,d_x,d_y,d_z)$, with the last two reversed in the certificate. Opposite poles agree at the mixed centre and the reconstructed rows reproduce the probabilities of $(2,1+2i)^t/3$. Exchanging the first two bits preserves $w,d_x,d_z$ and the off probability and reverses $d_y$. The smallest $w-\|\mathbf d\|$ is 0.0001686606 at 111. The smallest off probability is 0.0001447942 at the same word. All rows and off probabilities agree with the [outward calculation](experiments/certificate.txt) to the printed decimal precision.

Integrate $RR^*$ entrywise with the Legendre interpolant antiderivative of CI1. At each node use complex Cholesky on $D=I-E+\int_0^s RR^*$ to obtain $w=R^*D^{-1}R$ and $R'^*D^{-1}R'$. The two runs give
$$
 m_b=\int w=3.8951245913,\qquad
 C=\int(R'^*D^{-1}R'-w^3/4)=504.6738845554,\qquad
 U=\sqrt{m_b+(5/(112\pi))^2C}=1.9992584076 .
$$
These estimates use the actual integrand of CD1. The separate 56-cell upper bound below 1.999633 is the rigorous cost test.

## BD2 · NUMERICAL · Angular integration and off-source rate

Use the basis $F,C,G$ and free rows $A,B$ of [BF1](FIXED.md), now computed from BD1. Project onto $(w,d_x,d_z)$, add reflected rows and recover the dual forms by Gauss–Jordan inversion with pivoting. All eight sufficient positivity margins of BF1 are positive. The smallest is 0.0010197336. Evaluate $r_j$ by directly integrating the two time profiles against the rotor mode and check reality and $r_{-j}=r_j$. For each pair of blocks $j,-1-j$, let $x=r_j$, $y=r_{j+1}$. Given the projected form h set
$$
 L_h=h_0 I+v h_x\sigma_x+v h_z\sigma_z,\qquad
 a=x^tL_hx,\quad b=y^tL_hy,\quad c=2x^tL_hy .
$$
After including the centre measure the quantity to integrate for a block is proportional to
$$
 Z_h(\lambda,\theta)=a(1-\lambda)+b\lambda+
 c\sqrt{\lambda(1-\lambda)}\cos\theta .
$$
The norm in the Bloch direction cancels against the centre density. Interchanging x and y preserves the integral by $\lambda\mapsto1-\lambda$, so the paired weight is $0.8$ times the uniform average in $\lambda$ and angle. Apply this to $[Z_{g/a_g}]_+$ for the A load and to $\min(Z_M,[Z_N]_+)$ for the central B supply. The latter uses only $j=0$ and $-1$.

For fixed $\lambda$, split $[0,\pi]$ at zeros of $Z_{g/a_g}$ or at zeros of $Z_N$ and $Z_M-Z_N$ for the second test. The other half gives the same average. Choose the active branch at each interval midpoint and integrate the affine function of cosine by its sine primitive and the interval length. Split $[0,1]$ wherever a switching form obeys
$$
 [a(1-\lambda)+b\lambda]^2=c^2\lambda(1-\lambda).
$$
On each resulting panel $[u,w]$ integrate with $\lambda=u+(w-u)\sin^2(\pi t/2)$, $0<t<1$, including the Jacobian. This checks the switching integrals independently of the eigenvalue expression in BF1.

The central B supply is 1.0200620156. Scale its density by the reciprocal so both 101 and 011 have unit load. The A integral gives 0.0114633410, including about $5\cdot10^{-10}$ beyond the central pair. Apply $f,c,g$ to the integrated projected target after subtracting B and the A contribution. Angular reflection gives equal loads in each pair. The total decoded row recovers the integrated target with its three contrasts scaled by $0.133$. Both runs give the following values.

| Word | Probability of any report given word |
|---|---:|
| 000 | 0 |
| 001 | 0.3100822748 |
| 010 and 100, each | 0.5438230484 |
| 011 and 101, each | 1 |
| 110 | 0.0114633410 |
| 111 | 0.8737508958 |

The scalar product of these eight loads with the off probabilities gives **0.3695117235** to ten decimal places. The first execution passed. The two orders agree at the displayed precision. Their agreement supplies no rigorous quadrature or tail enclosure. Use the [separate certificate](experiments/certificate.txt) for one-sided comparisons, including the unintegrated rotor tail. This check does not optimize over receivers or calibrate a physical instrument.
