# A causal three-level pulse certificate

## Record check

12 December 2026. [Original constraints and amendments](DESIGN.md), [CD1–CD8](DRIVE.md), [independent flag](INDEPENDENT-FLAG.md), [ID14](../phase-009-information-disturbance/SECTORS.md), [two-counter bound](../phase-012-joint-register/ALL-PLANES.md), [temporal target](../phase-012-joint-register/JOINT-TARGET.md), [order review](bibliography/ORDER-REVIEW.md) and [physical precedents](bibliography/PHYSICAL-REVIEW.md). The added level here couples to both the sea and the signal. Removing the independence assumption changes 012-8. The comparison keeps the total drive budget and charges a third storage level, electrode command and resolved bit separately.

## CM1 · PROVED · the readout and its symmetry

On the unit aperture $0<s<1$ take three columns x,y,z by Gram–Schmidt in that order on the rows named MIXED in [mixed.py](checks/mixed.py). Each integer divided by $10^6$ multiplies $\sqrt{2}\sin(j\pi s)$, with one-based j and an additional i for even j. These real coefficient arrays in the phased basis give exact orthonormal gates in $H^1_0$. Set
$$
 g_1=(x+i y)/\sqrt2,\qquad g_2=(x-i y)/\sqrt2,\qquad g_3=z,\qquad
 E=\operatorname{diag}(0.8,0.8,0.497556).
$$
The pre-rotation columns are fixed by reflection followed by conjugation. So are the two incident profiles of JT1 in the centered clock. The occupied projection commutes with that antiunitary. In pre-rotation coordinates the compressed background K and the signal matrix T are real, with $K_{ij}=\sqrt{\eta_i\eta_j}\langle x_i,P_-x_j\rangle$, $T_{ij}=\sqrt{\eta_i}\langle x_i,\psi_j\rangle$. For a unit input spinor c, use $M=K+(Tc)(Tc)^*$. For the source off omit the latter term. For mixed qubit inputs average probabilities after the pure calculation.

The gate rotation is constant within the equal transmission pair. Simultaneously rotating the capture column leaves cost unchanged by CD1. To spell out the sign, put $P=M_{12},Q=M_{13},S=M_{23}$ and $(X,Y,Z)$ the diagonal before rotation. The two click marginals become $F=(X+Y)/2-\operatorname{Im}P$ and $G=(X+Y)/2+\operatorname{Im}P$. The three two-fold inclusion probabilities are
$$
 XY-|P|^2,\qquad FZ-|Q-iS|^2/2,\qquad GZ-|Q+iS|^2/2 .
$$
The triple probability is $\det M$. By the quasifree inclusion rule in ID14, subtract triples from the two-fold inclusions, then the appropriate pairs and triple from each marginal, and obtain the empty probability by normalization. Equivalently use the signed determinant with the hole indicator. Every word is affine in the logical density by the rank-one determinant expansion. Conjugating c interchanges the first two physical charge bits. This proves the exact pair symmetry of CY1–CY2, including a zero y coordinate on words invariant under exchange.

## CM2 · NUMERICAL · discovery, errors and exclusions

[Screen](checks/screen.py), [log](experiments/screen.txt), [extension](checks/extend.py) and [extension log](experiments/extend.txt). These are deterministic binary64 searches on 9, 15 and 21 sine coefficients per column. Seed the first two modes from the [preliminary 012 screen](../phase-012-joint-register/experiments/) and the third from four coordinate differences. In each of nine groupings, masks 1, 2, 3 mean include the third bit one, zero, or both, respectively, for the fixed first word 11 and then for each of 10, 01. Always retain 001. Unused words go to failure. Optimize projected inverse feasibility by signed coordinate changes, then smooth the maximum constraint violation at three scales and update an inverse Hessian by finite differences. Physical output probabilities are computed before inversion. The early objective considered upper row bounds only when the relevant slope was positive. A row with negative slope may require a **minimum** v. The subsequent optimization recomputes every load. Screens never certify feasibility.

Under the coarser cost, the best 9-coordinate trial suggested 0.11454. The refined bound and smoother objective suggested 0.13112 for masks (3,2). Retain that grouping and increase dimension. The first 15- and 21-sine results were below the earlier outer cutoff. A side test of [JR11](../phase-012-joint-register/ALL-PLANES.md) with only the aperture singular-value ceilings tightened to 0.7782 and 0.1176 left 0.1322 undecided. It supplied no improved converse. The selected arrays are independent of the validity of any exploratory optimum.

| Rounded table | Third transmission | Test v | Full-load check | Price decision |
|---|---:|---:|---|---|
| REFLECTED | 0.491346 | 0.1328 | Pass | RMS below 1.999898 by reflection |
| PULSES | 0.504819 | 0.134 | Pass in direct diagnostic | Rejected, 16-cell bound 2.002792 and two diagnostic RMS estimates 2.001641 |
| MIXED | 0.497556 | 0.133 | Pass | RMS below 1.998744 by 16 cells |

A price upper bound above two alone cannot establish excess cost. The PULSES diagnostic led to rejection for lack of a feasibility certificate. A separate fixed-PULSES screen decreasing transmission through 0.488 to 0.501 failed full reference yield at its respective cone radii. At 0.501 its largest load was about 1.00131. The final array reoptimizes all three columns. A first tolerance of $10^{-18}$ on an integrated event residual failed because the aperture coordinates had only 16 decimal places of certified input. The retained code checks that the interval contains zero and lies within $10^{-14}$, keeping the analytic inverse identity. The cell routine initially multiplied an interval by a complex value in an unsupported operand order. Reversing that multiplication fixed the type error. The first pyramid extension reused the event-array name for a radius and stopped before evaluating the event. It now uses a separate switch radius. The logarithm tail assertion was tightened to $|z|<0.34$, covering the actual calls. Increasing from 400 to 600 terms in an independent check left the displayed intervals unchanged.

## CM3 · NUMERICAL · certification of the complete pulse and word law

[Interval program](checks/mixed.py), [receipt](experiments/mixed.txt) and [independent temporal calculation](INDEPENDENT.md). The integer arithmetic carries endpoints on the scale $10^{-340}$ and displays enclosing multiples of $10^{-19}$. Reuse the sine-integral kernel, parity and Taylor error bounds of [JR12](../phase-012-joint-register/ALL-PLANES.md) and [DR9](../phase-005-detector-response/PULSES.md). There is no periodic replacement of the sea. The 21-sine columns specify the actual finite gates. No omitted pulse components are set to zero in the two-counter upper bound. The Gram and event input intervals are the [JT4 receipts](../phase-012-joint-register/experiments/target.txt).

For the active price evaluate CD8 at 4, 8 and 16 cells. Reduce sine arguments to $[0,\pi/2]$ by exact integer symmetries. The 35 terms through degree 69 have error at most $2^{71}/71!<10^{-65}$ by Taylor through degree 70. Invert the three-by-three Hermitian matrices by cofactors with positive enclosed determinant. The 400 atanh terms for each logarithm have residual below $3(0.34)^{801}/801<10^{-340}$. Check the accumulated log ratio against the exact m. For MIXED the 4-cell and 8-cell bounds are insufficient. The 16-cell bound gives $C<434.949$ and $U<1.998744$. The CD2 peak bounds are 6.421 on b and 10.997 on the command. At 100 ps these multiply $10^5\,\mathrm{s}^{-1/2}$. No voltage calibration, saturation limit or finite reset bandwidth is assumed. The independent time grids estimate the actual RMS at about 1.99763014.

For verification the effect table is shown rounded. The receipt encloses the values before rounding. The y entry uses the sign preparation convention of [JT2](../phase-012-joint-register/JOINT-TARGET.md).

| Word | w | x | z | y | Source off |
|---|---:|---:|---:|---:|---:|
| 111 | .028200 | −.008572 | .026794 | 0 | .000062 |
| 110 | .099692 | −.018996 | .080482 | 0 | .015723 |
| 101 | .070914 | −.008608 | .027062 | .012057 | .038752 |
| 100 | .213241 | .034911 | −.008869 | .056849 | .214359 |
| 011 | .070914 | −.008608 | .027062 | −.012057 | .038752 |
| 010 | .213241 | .034911 | −.008869 | −.056849 | .214359 |
| 001 | .090691 | −.023590 | −.034005 | 0 | .115042 |
| 000 | .213106 | −.001446 | −.109659 | 0 | .362950 |

Invert the grouped matrix as in [CY1](FRONTIERS.md). For the two equal single-only rows use their sum in the projected basis, then divide the antisymmetric equation by the difference of y components. All sixteen entries of the product with the inverse agree with the identity to within $10^{-21}$. The analytic inverse uses the exact inputs. The four facet distances all exceed 0.1339006. At 0.133 the integrated loads are about 0.821075, 0.591617, 0.591617 and 0.997798, hence q equal to one is feasible. The minimum density relative to the centre measure is above 0.0076. Unused words and residual lottery mass remain failed trials. The [endpoint proof](FRONTIERS.md) removes the grouping restriction and shows why equality requires more care than an inward check.

## CM4 · PROVED · strict separation at matched total drive

Under the two-counter rules of [JR11–JR13](../phase-012-joint-register/ALL-PLANES.md), no fixed two-gate parent at transmissions 4/5 can reach 0.1325 on this primary code and target. That upper bound even permits empty-word labels and unlimited derivatives. The [three-gate certificate](experiments/mixed.txt) reaches 0.133 with a mandatory empty-word veto at full reference yield. Thus the third level gives a strict improvement even over that larger two-counter readout convention. For the two-level receiver with the same veto the ceiling at positive yield is zero by CO2.

The comparison fixes the input, pole, aperture, prior for the auxiliary binary score, original transmissions and total command ceiling. It **adds** a third memory level with its own command and readout. It does not hold channel count or total transmission fixed. The raw binary sign success on this design is about 56.891 percent. The target of Paper 02 is a different loss. No claim of optimality over all three-level gates follows from the strict separation.
