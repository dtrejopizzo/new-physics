# Which paths the environment records changes the coherence threshold

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#coherence-before-the-pair-is-disclosed), [screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-449](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-447 and 039-448 with imperfect storage of the [crossed translations](SHIFT-GAMES.md). Unlike [GNK](PLANE-PRICE.md), these are raw delayed binary decisions with general final POVMs. No encoding can depend on the pair. This is a separate test from learning an unknown receiver.

## GOA1 · PROVED · A universal bound for a specified noise class

For an arbitrary finite ensemble with a subsequent question, let E be optimal success when part of the question is disclosed before reading and C optimal success when all information arrives after reading. Each trial gives one classical record. Fix a rank-one orthonormal path basis and its diagonal projection P. Before any disclosure apply
$$
 T_v(X)=vX+(1-v)P(X),\qquad 0\le v\le1.
$$
A classical blank is untouched. This multiplies each off-diagonal by v. One implementation maps path j to itself tensored with $\sqrt v\,|*\rangle+\sqrt{1-v}\,|j\rangle$ for mutually orthogonal tags including the star, then discards the tags. Thus v is a common amplitude overlap measurable by pairwise interference. It is not an electron survival probability. The channel is fixed and no extra storage bypasses it.

Each fixed policy scores affinely in v. Consequently both optimal values are convex, continuous by compact finite decision effects, and nondecreasing since $T_v T_w=T_{vw}$ permits deliberate extra damping. At zero the common reader can measure the paths and later simulate every early policy by sampling from its diagonal probabilities. Hence $E(0)=C(0)\le C(1)$ and
$$
 E(v)-C(1)\le v[E(1)-C(1)]-(1-v)[C(1)-E(0)].
$$
For a strictly positive clean advantage retaining at least half above the ideal common benchmark therefore requires $v\ge1/2$ in every basis. With known $E(0)$ the necessary visibility is at least $1-[E(1)-C(1)]/[2(E(1)-E(0))]$. This inequality does not replace C(1) by C(v). Against any target strictly between E(0) and E(1) there is a unique crossing because a positive secant from zero forces positive subsequent slopes by convexity.

## GOA2 · NUMERICAL · Two isospectral noise channels on the same pulse

Use the GNZ crossed magnitudes (.008,.065,2,.25), equal signs and axes, the same one-pole response, all blanks optimally guessed. Let U be the saved rounded eight-column matrix of GNZ, $W=U(U^\dagger U)^{-1/2}$ and H the exact bright Gram. Choose path coordinates $W\sqrt H$ for the true columns. This choice determines the coupling to the environment. Direct storage records the eight coordinate paths. Mixed storage records the normalized sum and difference of paths zero and one and the other six unchanged. Equivalently apply a balanced real mixer before direct storage and its inverse afterward. These are physically different relative orientations. Simultaneously rotating both signal and path basis leaves both optima unchanged.

| Storage | Critical v to beat C(1) | Critical v to reach halfway from C(1) to E(1) |
|---|---:|---:|
| Direct | (.8811, .8815) | (.9405, .9409) |
| Mixed | (.7733, .7743) | (.8887, .8893) |

The thresholds are for full temporal access with the fixed storage channel. The same eight input probabilities, pole, storage visibility and ideal decision resources yield different answers. Conjugation by the mixer preserves the channel superoperator spectrum and every overlap between distinct path tags.

| At v = .92 | E(v) | C(v) | E(v) minus C(v) |
|---|---:|---:|---:|
| Direct | .628780970–.628789004 | .613857503–.613865634 | .014915336–.014931500 |
| Mixed | .633842385–.633850419 | .618095394–.618103525 | .015738860–.015755024 |

The halfway benchmark lies between .631614199 and .631622282 from GNZ. At .92 both beat the clean common optimum and only mixed storage keeps half the original advantage. This is not an optimization over all path orientations.

### Verification

Run `python3 -I -S -B -W error 02-foundations/path-noise.py` from the project root. The [checker](path-noise.py) replays [GNZ](shift-games.py) including integration. The [prices and readers](path-noise.json) use its complex integer pairs at scale $10^{14}$. Entries are basis index, visibility times 10000 and games in energy–delay then momentum–position order, with a common game where needed. The final two entries contain only a common game each. The [receipt](path-noise.txt) scales probabilities by $10^9$.

Replace each GNZ string price R by $vR+(1-v)P(R)$. On the first two by two block the mixed P is $(R+XRX)/2$ with X swapping the two paths. All cross blocks vanish and the other six paths keep only their diagonal. Apply this separately to real and imaginary parts. The exact positive matrix tests and rounding protections are the GNZ ones. The $4\cdot10^{-6}$ allowance still applies by pulling effects back through the channel. No path-dependent noise is applied to the classical blank. For the mathematical extension at 1.01 below, the signed sum has absolute coefficient sum 1.02. The checker enlarges the error to $4.1\cdot10^{-6}$ and only uses the upper price there.

Pilot values used NumPy 2.0.2 with the GNZ barrier schedule on U. Storing rotated prices against unrotated signals initially failed the positivity check. Transforming the mixed witnesses back by the same balanced mixer corrected that mismatch before the independent rational tests. Threshold brackets are pilot-selected and checked against both ends of each clean benchmark enclosure.

## GOA3 · NUMERICAL · A bound over the entire visibility interval

For these two orientations the gap $G(v)=E(v)-C(v)$ is strictly smaller than G(1) for every $v<1$. This does not assert that the gap increases on every subinterval.

For $0\le v\le.92$ bound G by .016, below the GNZ lower .016273367. On each segment join the upper prices for E by a chord. At zero use the optimal path guesses by summing the larger signed intensity in each path for each axis plus the blank. Subtract the affine score of a single feasible common reader. Endpoint bounds thus suffice for the entire segment. For direct storage use the .92 reader throughout. For mixed storage use the .5 reader on [0,.5] and the .92 reader on [.5,.92]. The value at .5 of the latter reader is bounded below by interpolating its certified values at zero and .92. The clean reader alone gave an insufficient endpoint upper bound near .01886 in the mixed basis. Even the .92 reader left .01676 at zero, prompting the extra certificate.

For $.92\le v<1$ extend the affine objective for each common policy to 1.01 and call its supremum there $C^+$. This is an auxiliary Hermitian optimization, with no physical channel asserted outside [0,1]. Convexity of the supremum and the chord for E give
$$
 G(v)\le G(1)-(1-v)\left[\frac{E(1)-E(.92)}{.08}
                       -\frac{C^+-C(1)}{.01}\right].
$$
The checked bracket exceeds .004 in both bases. The common price upper bounds at 1.01 are .624684521 and .624166166 respectively. Retaining the exact G(1) in this inequality avoids an uncontrolled interval next to perfect visibility.

## GOA4 · NO-GO · A general noise monotonicity conjecture fails

Consider two equiprobable questions with a fair binary sign in three dimensions. For a question specified by a unit vector x use states $P_x=xx^\dagger$ and $(I-P_x)/2$. Take $x=(1,2,0)/\sqrt5$ and $y=(2,-1,1)/\sqrt6$. They are orthogonal, so the basis resolving both gives perfect common and early success before noise. At zero visibility both accessible states for each question are diagonal and the gap also vanishes.

At half visibility in the displayed coordinates, the signed density difference is proportional to $3T_{1/2}(P_x)-I$ or its y version. The first has leading block $[[-.4,.6],[.6,1.4]]$ and third entry −1. Its unique positive direction is $(r,1,0)$ where $r^2+3r-1=0$, $.30<r<.31$. The second has rows $(1,-.5,.5),(-.5,-.5,-.25),(.5,-.25,-.5)$. Its positive direction is $(1,-t,t)$ where $t^2+1.25t-.5=0$, $.31<t<.32$. The orthogonal complement has negative eigenvalues by the eigenvalue −.75 on $(0,1,1)$ and the negative determinant on its perpendicular plane. Both matrices are invertible. Maximizing a binary trace against an effect forces the positive projector by diagonalization and positivity of the effect and complement. The two projectors overlap without coinciding. They cannot both be marginals of a common reader because every refined effect under a projection is supported in its range, forcing the other marginal to commute with it. Compactness now gives a strict gap. Thus partial dephasing can create a disclosure advantage even as absolute performance falls. This example concerns ternary mode space, not the translated electron pulse.

## GOA5 · CONDITIONAL · A falsifiable comparison

Calibrate the path coordinates, pulse, visibility and phase, then freeze the apparatus. Keep the GNZ3 gate and fixed disclosure timing. Model missed collection as a blank and implement the path channel on the compressed bright span, routing its orthogonal complement to blank. The same correct-effect contraction bounds the early gate penalty by .000512. Grant full access for the direct upper bound. Require at most .0001 additional TV per input including visibility error and any extra mixer imperfections. Conceal input and axis until the specified deadlines. Compare early readers at .92 with equal budgets and one million independent incident trials per storage basis. Mixed storage has a feasible mean above .633230, and any direct reader is below .628890. At cut .6313 each margin exceeds .0019, so each wrong crossing probability is below $\exp(-2\cdot10^6\cdot.0019^2)<.001$. This test compares the two orientations, while the halfway statement uses the separate clean benchmark. Calibration and mode implementation are extra. No observations or independent priority finding are claimed.
