# CLOSED · Thermal contact and calibrated continuous recovery
## Record check
[Search](bibliography/). DERIVED. Extend 1533-1 by changing the loss to estimation with a continuous prior. Defer its fixed-exposure gap. Angular averaging and constants are post-design.

Use [1533](../phase-1533-thermal-clock/FINAL-MEMO.md) at minimum action with m≥1 and independent thermal contacts. Denote survival by u, λ=1−u, q'=q+u(1/2−q), a=λ^m e_m(q), b=e_m(q'). Let R be infimum over private product passive schedules and terminal measurements including collective ones, supremum over allowed hidden devices and disk points, of expected squared Euclidean error on the [1471](../phase-1471-joint-disk/FINAL-MEMO.md) complex harmonic. Use the collection and private sector averages of [1526 D](../phase-1526-memory-reuse/FINAL-MEMO.md). No input purification or feedback. Allow the device sufficient gates for 1533 C. All N trials include calibration.

## TR1534A · PROVED · A common commuting experiment
Fix the 1533 randomized majority device. At unit radius write x=(cos θ,sin θ). For every fixed private setting either spectator value has probability 1/2. Conditional on it the small word probability w has harmonic amplitude at most 1/4. Indeed the density entry is exp(iθ)/4 up to conjugation, so after conditioning the amplitude is the product of the two complementary determinant overlap moduli, at most 1/4 by [1528 A](../phase-1528-disk-memory/FINAL-MEMO.md). Consequently the uniform angular average of w'² is at most 1/32.

After the device, conditional small probability p=(1−b)/2+bw/2 lies between 1/4 and 1/2. The internal words are uniform and the coin-averaged memory is decorrelated at each fresh contact. Thus the full emitted state is a classical product in sector labels with parameter-independent conditional states, given the schedule. Collection and every collective POVM are parameter-independent kernels from these labels. Even granting the labels and schedule, the angular mean Fisher information J is at most

    N (b²/4)(1/32)(16/3) = N b²/24.

Indeed p(1−p)≥3/16 and conditional scores have zero mean, eliminating cross terms. Private schedules may be correlated across trials but independent of θ.

## TR1534B · PROVED · Periodic minimax obstruction
Grant those labels. Project estimates h into the closed disk. Under the uniform angular prior let S be the joint likelihood score. Integrating the derivative of the likelihood times h·x' around the circle gives E[h·x]=E[S h·x']. Differentiation is legitimate by finite products with uniformly positive probabilities and bounded derivatives, also after mixing schedules. Since x and x' are orthonormal,

    E[(h−x)·(S x'−x)] = 1,
    R ≥ 1/(1+J) ≥ 1/(1+N b²/24).

The first inequality follows from Cauchy–Schwarz and worst risk dominating this Bayes risk. This continuous subfamily lower bounds full disk risk even when the particular device is disclosed.

## TR1534C · PROVED · Matching consistency boundary
Against any allowed device the conditional slope is at least a/2 by 1533 A. In 1526 D take g0=a/2 and B=0 since the average slope never falls below this floor. The three equiprobable private settings are signed real, signed imaginary and split calibration. The same fresh choice estimates both slope and signal, so past-dependent slopes do not induce an extra nuisance bias. Including the zero estimator gives

    R ≤ min(1, 4(√429+√1287)²/(N a²)),

using one at a=0. For fixed q and bounded m u with m growing, a and b are comparable to e_m(q) by 1533 B. Hence R is of order 1/(1+N e_m(q)²). Consistency holds exactly when N e_m(q)² diverges. Risk tends to one when that product vanishes. Equivalently for consistency log N − m log(1/[4q(1−q)]) − log m must tend to positive infinity by the same tail estimate. No sharp intermediate constant is claimed.

## TR1534D · NUMERICAL · Device stress test
At the [1533 E budget](experiments/local.txt) the lower bound exceeds 0.999979 on a scale where ignoring data gives one. This is a worst-device guarantee for the specified aperture model. The device actively expends resources to hide the harmonic. It does not bound a trusted laboratory detector with independently certified dynamics.

## Decision
The full disk connects an algebra restriction to a thermal resource through a commuting adversarial channel. Next determine which independently measured constraints on the device exclude this channel and certify useful recovery at 100000 total shots. The fixed-contact gap, realistic continuum implementation, universal synthesis and priority remain OPEN.
