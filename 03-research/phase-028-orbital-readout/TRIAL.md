# What the finite calibration would cost and what it could reject

## Record check

12 December 2026. Read [design](DESIGN.md), [original handoff](../phase-027-memory-witness/CUT.md), [trial YT1–YT2](../phase-027-memory-witness/TEST.md), [apparatus](COLLISION.md), [length bound](LENGTH.md), [finite range](RANGE.md), [register through 027](../../05-meta-and-planning/ROUTES-INDEX.md) and [context](../../01-context/RESEARCH-BRIEF.md). Reviewed the [source comparisons](bibliography/) for the difference between coherent port effects and noise or gate fidelity. This replaces 027-25's bilateral orbital tolerance by asymmetric bounds. Parameters below were selected after the analytic estimate. No measured error rates or trial outcomes are available.

## GT1 · PROVED · A finite statistical rule under explicit calibration promises

Assume the single-carrier isolation of YD2–YD3, with every other accessible record across the cut assigned to B. The null permits two internal levels, arbitrary correlations with the traveling orbital and B, and arbitrary decoding after handoff. Select one of three equiprobable private messages before handoff. Each incident has one of the following branches, chosen independently **after** handoff.

| Probability | Test | Contribution to Z |
|---:|---|---:|
| 1/2 | Score one guess before releasing the label, replacing any absent report by a uniform guess | +2 if correct |
| 2/5 | Orbital collision with a fresh independent reference | −30 on rejection |
| 1/10 | Test all remaining accessible preparation and receiver records against the prescribed pure reset | −30 on rejection |

The other contributions are zero and a missing test report is a rejection. No selection on coincidence. Independent instances or physical isolation are required because the packets have time tails. Conditional on every recorded history, assume the same input law before selecting the branch and the following probability bounds for the actual tests, with $a=0.0005$. The true mean orbital and external departures for that trial are $e_O$ and $e_B$.
$$
 q_O\ge e_O/4-a,\qquad q_B\ge e_B-a .
$$
GL3 provides the first ideal inequality and commuting reset flags give joint departure at most $e_O+e_B$. The observed conditional correct probability S of a declared guess therefore satisfies
$$
 \mathbb E[Z\mid{\rm past}]=S-12q_O-3q_B
 \le S-3(e_O+e_B)+15a\le\sqrt3-1+15a
$$
by [YD2](../phase-027-memory-witness/CUT.md) at price three. A large orbital rejection is conservative for this null. No certification of efficiency is required on its guessing branch.

**Decision.** Fix four million incidents and reject the joint null if the mean of Z exceeds 0.780. Use the [bounded conditional tail derivation](../phase-027-memory-witness/TEST.md) with range length 32. A one-sided deviation of 0.027 costs probability less than 0.005 since $2n(0.027)^2/32^2>\log200$. The null mean plus that deviation is below the threshold. This statement does not bound the probability that a calibration promise fails.

## GT2 · CONDITIONAL · A third-level control

Use the hypothetical three orthogonal degenerate labels of YT2, with **the same target orbital** and reset B in every case. Assume after each history a retained-report accuracy at least 0.95, independent retention 4/5 on the guess branch and uniform replacement. Assume $q_O\le q_0+a$ and $q_B\le a$ under this alternative. The physical label dimension is not supplied to the orbital comparator. For GL6's sufficient design $q_0<0.000141$. Thus the conditional mean is at least
$$
 62/75-15a-12(0.000141)=0.81747466\ldots .
$$
Even subtracting 0.027 leaves more than 0.780, so the miss probability is below 0.005. These are two conditional frequentist error bounds. A change in assignment of external registers can still simulate the extra label by [YD4](../phase-027-memory-witness/CUT.md). No additional internal electron state is predicted. The 80 percent applies only to independent erasure of a guess. It is unrelated to the occupation loss in either article. In particular losing 20 percent of the calibration pairs would violate the control budget.

An ideal independent comparison state and ideal apparatus give the exact inequalities. A sufficient physical budget is the sum of the reference trace distance from the aligned pure packet and the joint effect error in operator norm, at most a. For a pure timing mismatch this distance is at most $2\pi\sigma|\Delta t|/T$ from [WM3](../phase-027-memory-witness/MOTION.md), using $\sigma^2=1/3-2/\pi^2$. At 10 fs and 100 ps this costs less than 0.000228. This leaves 0.000272 for routing, extra interactions, lead phase, counting, dispersion and all other errors combined. For example a unitary error of operator norm b on the full prepared path instance changes a projection probability by at most b by the pure-state trace-distance bound, extended to mixtures. This gives a sufficient theoretical budget. Finite probes do not establish a continuum norm bound. Check the other reset independently.

## GT3 · NUMERICAL · Scale of a sufficient circuit and of shorter trials

Use [the exact input conventions and constants](RANGE.md) with nominal curvature mass $0.067m_e$ and $T=100$ ps. For lattice spacing l match only the curvature at zero, $l=\hbar/\sqrt{2mJE_0}$. The wave and all estimates use the full cosine dispersion. The [calculation](checks/finite.py) and [output](experiments/finite.txt) give l about 82.916 nm, hopping 0.0827134 meV and site coupling 82.7134 meV for $U=2000$. The $240001$ paired sites of GL6 span about 19.90 mm. Even the incident free transit across that region at the smallest target group speed $lE_0\sqrt{.05(8-.05)}/\hbar$ is about 6.06 microseconds. This is a scale for the incoming band only. Scattering can create slower outgoing modes. The asymptotic operator gives no uniform last arrival time. Neither T, free transit nor alignment is a measured detector response.

A coupling one thousand times the hopping requires a check of the single-band description, occupation of higher modes, screening, residual density couplings between unlike sites, coherence length, matched return paths, trigger isolation and routing. No semiconductor is claimed to satisfy this hierarchy. A continuum quadratic guide with a smooth repulsion in [GM3](RANGE.md) is a separate model.

**Exploration after the bound.** Directly solving the finite equations for much shorter regions gives the following false rejection probabilities for the *target*.

| M | Paired sites | U in units of h/T | Estimated $q_0$ |
|---:|---:|---:|---:|
| 0 | 1 | 200 | 0.4545492980 |
| 2 | 5 | 200 | 0.1998235269 |
| 6 | 13 | 200 | 0.0127514033 |
| 12 | 25 | 200 | 0.0010445318 |
| 24 | 49 | 200 | 0.0004240663 |
| 40 | 81 | 200 | 0.0003682499 |
| 40 | 81 | 2000 | 0.0000182305 |

For the centered target the K parity permits cosine coordinates. Integrate the open part using $\sin(K/2)=\sqrt{1-(1-E/8)^2}\sin t$ and the closed part using $\cos(K/2)=(1-E/8)\sin t$ on $0<t<\pi/2$. In both, the square-root singularity cancels. The source term has finite K support ending at $p(u_{\rm hi})-p(E-u_{\rm hi})$ with $u_{\rm hi}=\min(2.05,E-.05)$ and $p(u)=\arccos(1-u/4)$. Use Gauss–Legendre orders 36 and 54 on each side of $E=2.1$, triple those orders inside. Check mass, linear-system residuals, and the identity of GL5. These are finite quadrature checks, without an interval bound on truncation or conditioning. The 81-site value cannot replace GL6 in the certified trial on this evidence.

**Falsifiable controls.** Randomize a full-period delay on held-out signals and check that rejection rises from the target level to at least $1/4-a$. Randomize both spin preparations on every setting. At equal orbital input any dependence on a spectator contradicts the assumed coupling or routing. With U off the prediction is 1/2 on all inputs. Vary the number of active paired sites before attempting a new label test. Misalignment, ordinary alternatives and source leakage must be evaluated on the same energy and timing budget. A finite implementation needs a bound on uncollected late outputs or a decision rule that charges them.
