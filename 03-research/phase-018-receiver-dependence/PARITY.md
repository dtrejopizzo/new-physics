# A controlled comparison and its electronic implementation

## Record check

12 December 2026. Reviewed the [design and amendments](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [original measurement question](../../01-context/RESEARCH-BRIEF.md), [AT1 and AT6](../phase-017-asymmetric-records/TEMPORAL.md), [AZ1–AZ4](../phase-017-asymmetric-records/ZAK.md), [four-way price](FOUR.md), [independent control](INDEPENDENT.md) and [priority review](bibliography/). Searches covered coarse labels, minimum-error decisions, blind modular marginals, finite perturbations and the paired off-word statistic. This is a post-inspection test of the predicted price. It does not substitute for the universal quantifiers in HF3.

## HP1 · PROVED · A finite pair and an exact gap

Use all notation from [HF1–HF2](FOUR.md), including joint raw probabilities ordered x,z,y and $J=(4,3,1,0)$. Take $\delta=0.0048$. For a four-bit string b assign the label effect at
$$
 \bar b=\sum_j a_j b_j,\qquad
 \lambda_j(p(b))=a_j\left[1+\frac{\delta}{D}(\bar b-b_j)\right].
$$
These barycentric weights on the base tetrahedron are strictly positive since $\delta<D$ and sum to one. The vector $p(b)$ is their weighted average of the base points. In each parity class of b put probability $1/8$ on every string in the class. These eight labels are classical names. They do not require a fourth charge counter. Keep repeated directions as distinct labels. Mix this probability law with the common residual of HF2, with respective fractions $\alpha,1-\alpha$.

The two parity laws have identical distributions of any three bits since the missing bit is fixed by the parity. Both means of p are o before the residual, hence m after it. For each plane
$$
 L_j(p(b))=C(p(b))-D-\delta\bar b+\delta b_j.
$$
The common part is affine in b. For any nonempty proper subset of the four planes the expected maximum is identical on the two laws. By HR2 use input weights $8+L_j(0)$ and Bloch vectors $\nabla L_j/(8+L_j(0))$ normalized to priors on that subset. These states are physical by the [interval check](checks/receiver.py). The common residual and the optimal null contribution agree. Thus all the corresponding proper-subset successes agree, with fixed relative priors on each chosen subset.

Only the even arm has the all-zero label. Hence the expected maximum of **all four** planes is greater on the odd part by $\delta/8$. At baseline $\tau=t$ the four-state success gap is $t\alpha\delta/(8Q)$ with $Q=\sum_j(8+L_j(0))$. For the minimum off probability the odd-minus-even increment is exactly
$$
 \Delta_{\rm off}=t\alpha\delta/8.
$$
For this conclusion use the explicit allocations of HF2. On label b the shares are
$$
 r_{J_j}=\frac{\delta}{D}a_j(\max_k b_k-b_j),\qquad
 r_2=1-\frac{\delta}{D}(\max_k b_k-\bar b).
$$
Set all others to zero. With word i assign probability $t\alpha r_i/(8w_i)$ to that label and $t(1-\alpha)r_i(q)/w_i$ to the residual. All unused probability fails, with 000 always failed. These policies are independent of input and whether the source is on. The separate loads pass the certificate below. Both arms reproduce each required effect, so the difference is between two sharp optima. The [binary control HC4](INDEPENDENT.md) distinguishes these particular arms using a different test. The quantified lower bound uses witnesses depending on the proposed list.

## HP2 · NUMERICAL · Two platforms at common settings within each comparison

The [outward certificate](experiments/receiver.txt) checks the sixteen directions, four supporting planes, both residuals, capacities and 24-bit roundings. The [separate time-domain check](experiments/independent.txt) builds the physical effects again and solves the primal allocations. Each row of this table compares the same t, mean and parent across the two target laws.

| Class | Center yield | Minimum off, even | Minimum off, odd | Extra off reports per million | Largest word load, either law |
|---|---:|---:|---:|---:|---:|
| Spatial | 0.110 | 0.10740551488 | 0.10741211488 | 6.6 | 0.918841 or less |
| Temporal | 0.065 | 0.05513748564 | 0.05516868564 | 31.2 | 0.882891 or less |

These are absolute probabilities per separate source-off trial. An increment is a penalty for realizing a particular law. It is not a gain in the accuracy of the binary identification task of either paper.

## HP3 · PROVED · Realizations with matched resources

**Temporal.** As in AT1 write $G=J_T^*J_T$ for the positive definite aperture Gram, $V_T=J_T G^{-1/2}$ for its isometry and $m_T=0.4\,\operatorname{tr}G$ for the full center mass. Before dilution take successful measure $E=m_T(I+(p/v)\cdot\sigma)\,d\nu$ where $v=0.133$. Its integral is $0.8 G$ by the stipulated temporal mean. On the transmitted subspace use effects $V_TG^{-1/2}E G^{-1/2}V_T^*/0.8$. They are positive and sum to the identity there. Assign its orthogonal complement a residual effect. The logical input dilution $\rho\mapsto v\rho+(1-v)I/2$ before this compression and independent retention with probability $t/m_T$ give the required logical law, including its state-dependent null. Each effect can also be spectrally split and the component labels forgotten. This construction covers the local witnesses of HF3 and the parity laws. It specifies alternate temporal analyzers. It does not assert that they are the original rotor measurement or that their direct hardware implementation has the cost of the simulator.

**Spatial.** One fixed line encoding even suffices for the entire local family and the finite parity comparison. Use a length L and the Zak convention of AZ1. In the logical three-space put
$$
 Z=o/|o|,\quad X=\frac{Z\times(0,0,1)}{|Z\times(0,0,1)|},\quad Y=Z\times X .
$$
These three axes name effect coordinates only. Use the eight vertices of the box with these axes and half lengths
$$
 0.017,\quad 0.007,\quad \sqrt{0.133^2-0.017^2-0.007^2}.
$$
The radius of each vertex is 0.133. The certificate checks strict coordinate inequalities for o and all sixteen $p(b)$. Take the local ball of HF3 small enough to lie inside. Every desired local vector has a measurable convex representation in the vertices, for instance by independent sign probabilities from its three normalized box coordinates.

Use two equal position slots and eight equal angular bins over the full Zak cell. Use one normalized first Dirichlet sine in each slot and bin, under $ds$ and $d\phi/(2\pi)$. Assign each of the eight vertex directions divided by v once to the first slot and its negative in the corresponding bin of the second. On each rectangle take the product of its two normalized sines times the row $u^*/\sqrt{8}$ for the corresponding pure spinor u. The effect integrates to $(I+n\cdot\sigma)/16$ per rectangle. Each slot and each bin has zero direction sum. This is an isometry with scalar separate modular effects. Both traces vanish on slot boundaries and angular seams. The kinetic form is $4\pi^2 I$ in units $\hbar^2/(2m_e L^2)$ and the second position form is at most $17L^2 I$, since the angular sine contributes $16I$ and the slot coordinate is at most one, with zero real cross term. This uses the AZ1 quadratic-form domains, without assuming a second derivative.

Pool rectangles with the same direction. Each of the eight directions now has center weight $1/8$. If $d_j(p)$ are the convex weights of p on the box vertices, assign from vertex j the variable label kernel $8\alpha d_j(p)\,\zeta(dp)$, with an ordinary label lift when directions repeat. This uses at most $8\alpha=0.8$ of its probability. Put everything left on the single residual label. Centering forces precisely the spatial q of HF2. Dilute at visibility v by replacing the original vertex label with a uniform one with probability $1-v$ before this grouping. Independent thinning to t and keeping the null give the target. Thus *the same* spatial encoding with the same position and momentum modular observables gives all these pooled records. Changes of grouping can move successful effects inside the sphere. The raw parent in HF1 has not been pooled. The BR2 comparison in phase 017 is a different calibrated parent.

## HP4 · CONDITIONAL · An electronic rejection test

Assume the calibrated receiver of HF1, blinded interleaving, independent stationary trials and the systematic limits below. First verify its seven charged words and 000 separately on the six logical poles and source off using the [word table](experiments/receiver.txt). Apply the two policies to the same stored words. As a gross control, at one million trials per preparation, a tolerance 0.003 on each raw frequency has family sampling error at most $112e^{-18}<0.000002$ by the [Bernoulli bound](../phase-011-temporal-aperture/ELECTRON-TEST.md). Require independently bounded calibration error at most 0.0003 per probability, reject discrepancies over 0.0033 or any 000 report. This check alone cannot resolve the small price gaps.

For the precise contrast use $2^{24}$ equally spaced integers starting at zero. The report thresholds are the nearest integers to $2^{24}$ times each total word load. In word order 111, 110, 101, 011, 100, 010, 001 use the following values. On 000 use zero.

| Law | 111 | 110 | 101 | 011 | 100 | 010 | 001 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spatial even | 100238 | 1447683 | 2857780 | 3610965 | 2623646 | 0 | 15415585 |
| Spatial odd | 133651 | 1449449 | 2768929 | 3655973 | 2632590 | 0 | 15415585 |
| Temporal even | 473854 | 225622 | 14812444 | 1873492 | 327430 | 0 | 0 |
| Temporal odd | 631806 | 233970 | 14392423 | 2086260 | 369711 | 0 | 0 |

For each off word compute its conditional probability difference by subtracting even from odd and dividing by $2^{24}$. Average this value directly to avoid coin noise. This tests the total reporting rate. Full label tests additionally require the conditional label kernels above. The ranges of the two difference functions are below 0.008 and 0.038. With $10^8$ independent off trials the probabilities of sampling error greater than 0.0000025 and 0.000012 respectively are bounded by $2\exp(-2N\epsilon^2/R^2)$, less than $10^{-8}$ each. If an independent calibration bounds total variation error of the off law by 0.00005, add $0.00005 R$ and at most $2^{-24}$ for both roundings together. Reject absolute disagreement with HP1 above 0.000003 for the spatial gap or 0.000014 for the temporal one. Each ideal gap exceeds twice its allowance. Also require positive separation above that allowance. The total variation assumption is a separate demanding control. The coarse frequency screen does not establish it. No laboratory run, apparatus precision or repetition time is claimed.
