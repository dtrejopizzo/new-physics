# Numerical enclosures and a two-region calibration witness

## Record check

12 December 2026. Based on the [design](DESIGN.md), [original question](../../01-context/RESEARCH-BRIEF.md), [routes and reopening conditions](../../05-meta-and-planning/ROUTES-INDEX.md), [previous interval calculation](../phase-014-background-floor/experiments/certificate.txt), [calibration slack](../phase-014-background-floor/RECEIVER.md), [projected rules](ALLOCATION.md), [decision theorem](SCORES.md) and [electronic test](ELECTRON.md). Searched the record and [supplementary comparison](bibliography/) for calibration error, binary grouping, coarse-graining, positive part and source-off sensitivity. The cap test below was added after the active dual regions were identified. It asks a stronger calibration question than the two-decoder contrast in SE5.

## SC1 · NUMERICAL · Endpoints, slopes and comparisons

[spatial.py](checks/spatial.py) is a standalone standard-library calculation. Run from this phase with Python 3.9.6 using the [instructions](checks/). It takes five distinct word rows from the lower endpoints of the BR2 table in units of $10^{-19}$ and adds one unit to each nonzero upper bound. Exact y zeros, reflected partners and equal off probabilities follow from the gates, as in [BF1](../phase-014-background-floor/FIXED.md). Compute in units of $10^{-120}$ with directed integer division, endpoint products, inversion away from zero and integer square roots with one upper unit of slack. The [printed intervals](experiments/spatial.txt) round out in units of $10^{-16}$. The signed cross products invert the projected basis using its nonzero determinant.

The eleven margins are, in order, the floors of
$$
 f,\quad f-a_f z,\quad c,\quad c-a_c z,\quad c-b_c M,\quad j,\quad
 c_y c+Y,\quad c_y(c-a_c z)+Y,\quad b_y j+c_y k+Y,
$$
then $b_y-b_c c_y$ and $b_c r-a_c$. Here $k=c-a_c h-b_c j$ and the ball floor of a form is the constant minus v times the Euclidean length of its gradient. Reversing Y gives the same floor. All exceed 0.001. The stronger condition $k\ge0$ on the entire sphere fails, with a floor about $-0.09048$. It is needed only on $h\ge0$ where $k=c-b_c M+(b_c r-a_c)h$. Replacing a restricted test by a global one here would reject a working decoder.

The program integrates each proper cut by the polar coordinate, checks every slope and penalty from the raw rows and compares to the projected load arithmetic. The exact breakpoint capacities, the zero F load in T and the adjacent slope equalities are algebraic in [SA1–SA3](ALLOCATION.md) and [SS2](SCORES.md). Interval checks with tolerance $10^{-13}$ on these forced equalities are arithmetic diagnostics. Small negative lower endpoints enclosing zero are not used to prove positivity. At the single-score break and endpoint use the same analytic equalities from SS3.

| Quantity | Enclosure or rounding |
|---|---:|
| $Z=E[z]_+$ | 0.07158822893224 |
| $H=E[h]_+$ | 0.31592781498973 |
| $S_0$ | 1.99045495336007 |
| $W$ | 2.18863121013783 |
| $\Gamma$ | 1.47508419719371 |
| $\Phi$ | 2.59901009424077 |
| First yield break | (0.571133224368705, 0.571133224368706) |
| Second yield break | (0.627997130952341, 0.627997130952342) |
| Maximum q | (0.752525834002168, 0.752525834002169) |
| Off probability there | (0.564125444388470, 0.564125444388471) |

The initialization of the first local run stopped on a function and variable name collision. The inverse function was renamed before obtaining values. [SI1–SI3](INDEPENDENT.md) recompute the primal and dual without the prescribed regimes. The temporal centre enclosure copied from [JT4](../phase-012-joint-register/experiments/target.txt) lies below the first spatial mass break. At this mass the spatial off rate exceeds 0.41557155, against less than 0.36951173 for full temporal reporting. This holds at the same physical pulse and visibility. The entire temporal success effect is not scalar, unlike the spatial one.

## SC2 · PROVED · A direct cap test at q equal to 0.45

Use $t=0.36$ and record whether a delivered direction is in $U=\{h>0\}$ or its complement, retaining failure. The plane cuts a spherical cap. For $e=\vec h/\|\vec h\|$ in the x,z plane and $d=-h_0/(v\|\vec h\|)$ the unnormalized cap effect has coordinates
$$
 x_U=t\big((1-d)/2,\ v(1-d^2)e_x/4,\ v(1-d^2)e_z/4,\ 0\big).
$$
This follows by integrating the uniform axial projection above d. The other success effect is $(t,0,0,0)-x_U$. By SS2 and T the minimum price of simulating **these two** effects is the full price. With the unrounded calibration the gap to a single success event exceeds 0.00397988. A cap witness and an optimal fine decoder certify that statement together.

Under T the cap loads in order F,A,B,C,G are $0,h(x_U),j(x_U),k(x_U),0$, dropping the y argument. Outside U the active means are $M,c-b_c M,g-b_g M$ for B,C,G. The symmetry removes the integrated odd terms. In firmware use a uniform integer in $[0,2^{20})$ with the following nearest strict upper thresholds for cap and total respectively.

| Word | Cap | Total |
|---|---:|---:|
| 111 | 0 | 0 |
| 110 | 119259 | 119259 |
| 101 or 011 | 255435 | 826181 |
| 100 or 010 | 198645 | 459293 |
| 001 | 0 | 556826 |
| 000 | 0 | 0 |

**NUMERICAL SC2a.** The unrounded cap probability is approximately $0.1255987931+0.0073645250\,\rho_x+0.0080040554\,\rho_z$ on a logical preparation and 0.1079507694 on off trials. The total on probability is 0.36. The cap and total shift by at most $2^{-21}$ each after rounding. The [interval check](experiments/spatial.txt) substitutes the two effects in the dual and verifies every threshold. This control ignores the y information. The different event of [SE4](ELECTRON.md) tests a paired-label contrast.

## SC3 · CONDITIONAL · Resolving the price gap under calibration uncertainty

Suppose the hardware and state model are separately enforced. Allow the true stationary raw effects and off probabilities to differ from the nominal ones by at most $\epsilon=0.00008$ in each of the four Pauli coordinates and the off entry, for every charged word. Keep 000 vetoed. Consider **exact retuning** to the true receiver in the two finite comparisons. A probe estimate alone does not implement that retuning.

The following bounds use the one-norms and nominal loads in [SC1](experiments/spatial.txt).

1. The price of the prescribed cap and total together is at least $0.33407976-7(1+2.33)\epsilon>0.33221$. Indeed $L_0,L_1$ have one-norm below 2.33, and the penalty is a sum of positive parts of maxima. The target term is fixed.
2. The cap pair remains feasible. Use four scalar loads in each region. Inside take A, one common coefficient for the B sum and the two individual C words. Outside use G instead of A. The inverse rows inside are $h,j,k\pm Y/c_y$, and outside are $g-b_g M,M,c-b_c M\pm Y/c_y$. All have absolute row sum below 40. The two nominal right-hand sides are fixed. The effect matrix perturbation in maximum row-sum norm is at most $5\epsilon$ because the B sum contains two words. Each load correction is at most $40\cdot5\epsilon/(1-40\cdot5\epsilon)<0.01627$ by the Neumann series and nominal load norm below one. Each active load before perturbation exceeds 0.10 and the greatest total is below 0.79. Even both corrections together preserve capacities.
3. For a cheaper total-only rule, set $\bar a=0,\bar b=0.94$ with equal B loads. Use the F,G and two C columns to supply the remaining effect. The nominal F load lies in $(0.021,0.022)$, the C and G loads in $(0.39,0.44)$ and the off cost is below 0.330597. The inverse rows $f,g,c\pm Y/c_y$ have one-norm below 35. The total correction per adjusted load is at most $35\cdot 7\epsilon/(1-35\cdot4\epsilon)<0.01983$. The loads stay feasible with sum below four. To bound the price, $\ell$ is tight at the four adjusted columns. Changes of the nominal off objective therefore equal $\ell$ applied to the change of the nominal total effect, which is minus the perturbation matrix applied to the **corrected** loads. With $\|\ell\|_1<2.18$ the true cost is below $0.330597+4(1+2.18)\epsilon<0.33162$.

Thus the two-event price exceeds the total-only price by over 0.00059 throughout this neighborhood. In particular a single score is inadequate even allowing the optimum for it to be recalibrated. This comparison is about feasibility and strict separation of the two finite problems. It does not assert that the cap remains exactly sharp for the entire law after arbitrary perturbations.

**A sufficient sampling scale.** Use each of the six calibrated logical poles and the off control. Under independent stationary trials per arm collect $6\cdot10^9$ windows per input. Compare all seven charged word frequencies on all seven inputs against nominal raw predictions. With probability of exception at most $98\exp(-14.7)<0.000041$ the 49 sampling errors are simultaneously at most 0.000035 by Hoeffding. If every observed frequency is within 0.00004 of nominal and separate systematic biases are bounded by 0.000005 per entry, the true probabilities lie within 0.00008 except on that exceptional event. Taking means and half-differences at opposite poles preserves this tolerance under the trusted affine model. Failure of the acceptance test leaves this particular certification unavailable. It does not disprove the mathematical comparison. This deliberately conservative sufficient budget greatly exceeds the contrast test. No conversion into seconds follows without reset and repetition data.
