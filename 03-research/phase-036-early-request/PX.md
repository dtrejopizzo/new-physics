# Eight bright messages plus rejection for position and positive momentum

## Record check

13 December 2026. [Question](DESIGN.md), [prior art](bibliography/PRIORITY.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 035-35, [context](../../01-context/), [QM1–2](../phase-032-three-packets/MARGINALS.md), [QN1–3](../phase-032-three-packets/NINE.md), [SD1–3](../phase-033-single-shot/DUAL.md), [ALN1–2](../phase-035-alphabet/NINE.md), [ACS1–3](../phase-035-alphabet/SPECTRA.md), [ALT5](../phase-035-alphabet/ASSIGNMENT.md). Searches included pair-specific tables, signs, deterministic rounding, Fourier windows, integral budgets and request timing. Unlike 035-23 only PX must work. All table and control choices followed inspection. See [the search log](checks/SEARCH.md).

## EX1 · NUMERICAL · A fixed table over the entire PX domain

The [driver](checks/px.py) stores 8625 digits in QN1 order. Group accepted labels deterministically to 0 through 7 and keep rejection as 8. No shared coin or side label. The [receipt](experiments/px.txt) gives the table digest, group sizes and response matrix A. It uses the hashed [raw generator](../phase-035-alphabet/checks/table.py) with the original Gram and controls. Round the first eight rows to units of $10^{-12}$ and complete rejection by subtraction. As in ALT2, grouping contracts the raw column errors and this rounding adds at most eight units in column one-norm including completion. The half one-norm allowance $1.1\cdot10^{-9}$ per column suffices.

Invert A by exact rational elimination and multiply back all nine columns. In QN1 coordinates the dual columns $y_j$ have trace one and coordinate one-norm below 23. For each use the Hermitian matrix $B_j$ in the packet synthesis representation with the printed overlaps. The largest squared Frobenius norm is below 130. Leading principal minors verify
$$
             -9.2\,\widehat G^{-1}< B_j <9.2\,\widehat G^{-1}.
$$
All these tests include the rejected message. Test the nine matrices
$$
 .9\,[3B_j+11.05\,\widehat G^{-1}]
$$
on every requested direction by the hashed [ACS implementation](../phase-035-alphabet/checks/spectra.py). Their squared norms after integer conversion are below 1298, within the ACS limit of 1600. The positive factor leaves the sign unchanged. The spectral samples cover positive momentum through its invertible map to energy including the Jacobian in the underlying probability law. In the density ratio this Jacobian cancels.

| Whole-domain test | Polynomial leaves | Deepest subdivision |
|---|---:|---:|
| Spectral band | 577 | 5 |
| Position, finite window | 2010 | 5 |
| Position, both tails | 25 | 2 |

The compact polynomial bounds, phase elimination beyond absolute spatial frequency 250 and absolute rounding controls are exactly ACS1–3. These are interval checks, including gaps between centers. The resulting unscaled cost is at most 12.05 at the printed overlaps. The Gram and trace corrections are below $10^{-6}$ in cost as in ALN1, using the smaller norm bounds above. In particular with the physical Gram and the rounded A, the unique marginal scores at $t=12.06$ are nonnegative and normalized. Each is bounded above by $(11.06+3\cdot9.21)/12.06$, by the same overlap transfer applied to the matrix inequalities.

## EX2 · CONDITIONAL · Nine messages suffice after calibration

For every linear raw perturbation in the specified .0005 statewise TV ball the physically represented dual has trace norm bounded by $\sqrt{3}\,1.005(\sqrt{130}+3\cdot10^{-10})<19.9$. This norm concerns the inverse of the rounded matrix evaluated with actual overlaps. Hence the half row norm of the ALT5 perturbation is below
$$
 .0005\cdot19.9+23\cdot1.1\cdot10^{-9}<.0100=\eta .
$$
The perturbation rows sum to zero by trace completion. The inverse correction and mixing of ALT5 therefore suffice at cost
$$
 12.06+\frac{\eta(11.06+3\cdot9.21)}{1-2\eta}
 <12.454796<12.46 .
$$
The normalized nonnegative kernels for the two marginals can be drawn independently conditional on the same message, including failure. This gives visibility at least $1/12.46>.08$. [QM2](../phase-032-three-packets/MARGINALS.md) requires informational completeness already on PX alone for positive visibility, so nine messages including rejection are minimal. A direct local lookup costs $8625\cdot3=25875$ bits for the bright table, with a separate branch for rejection. The transmitted label needs four fixed-width bits. Classical computation, the requested setting and local sampler randomness carry no further data about the incident state. The model does not bound their runtime.

## EX3 · NO-GO · The same table fails for time

Check the fourth dual of this particular reader on $s_T=2\pi t/T=-69/8$. Integrate the three time amplitudes by the ACS1 rule on 256 panels of degree 32, using the negative Fourier sign with the common factor $1/\sqrt{2\pi}$ omitted. The endpoints vanish. Write w for the resulting row. For the rounded reader the mixed mass density in these units and the required conditional density at .08 are
$$
 \mu=w\widehat G^{-1}w^\dagger/3\simeq .009624847,
 \qquad .92\mu+.08wB_3w^\dagger\simeq-.001584528 .
$$
Here the index starts at zero. This direct frequency has smaller modulus than the compact ACS time frequencies and satisfies the same quadrature bound. Even allowing $10^{-10}$ per amplitude and $10^{-9}$ in overlap-dependent matrix entries moves the signed value by less than $10^{-6}$ by expansion with $\|w\|<.2$ and $\|B_3\|<12$. For nominal physical synthesis use only the row error $23\cdot1.1\cdot10^{-9}$ in ALT5. On this single direction the absolute values of all nine signed densities before correction are below one by the same norm bounds, so the inverse difference is below $10^{-6}$. The negative sign persists on a nonempty interval by continuity. This rules out ET for this table even without drift. It gives no obstruction for alternative groupings. [ER4](ET.md) uses a different argument for that purpose.

## EX4 · CONDITIONAL · A finite electronic comparison

Use the spectral event $\cos(2\pi u)\ge0$ and the position event $-17\le x/\ell_0<-12$ of [SEV1–2](../phase-033-single-shot/TRIAL.md). For a frozen nominal implementation round each event probability to the nearest multiple of $2^{-20}$ and compare two independent private twenty-bit uniforms to the [printed thresholds](experiments/px.txt). Conditional sampling costs 40 random bits and the two nine-entry threshold tables cost 360 bits. Signed evaluation on the seventh dual of the **old** grouping gives approximately .509333418 and −.121083687. The probability rounding, printed integrals and physical synthesis allowances of [ALF1](../phase-035-alphabet/TRIAL.md) remain below .000002 per event, using the lower coordinate norm and the same raw column budget. A fixed but unknown .0005 perturbation adds at most .0005. This discrete comparison does not presume an exact analog sampler.

Use the fifteen physically preparable probes and weights of [RTE2–3](../phase-034-full-record/TRIAL.md) for the position score. Randomize the probe schedule independently, count all trials and preselect the comparison. On the old nine reports the nominal score is nonnegative for every downstream position event. With absolute weight sum below 25 and numerical allowance .0001 the old score stays above −.013 and the new one below −.108. Use a cutoff of −.06. At 500000 independent launches per probe, the probability of either wrong decision is at most $2\exp(-2\cdot500000\cdot.045^2/140)<.0000011$ by the squared-weight bound and Hoeffding. Both readers can be tested on the same 7.5 million raw incidents, routing each through only its own table and downstream rules. The trial assumes the prescribed probes, controls and calibration stability. It compares two specified receivers of equal message count. No counts have been collected.
