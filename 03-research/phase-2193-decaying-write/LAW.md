# Charge relaxation as an observable clock
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HW](../phase-2191-heralded-write/LAW.md), [LN](../phase-2192-local-number/LAW.md), [BG](../phase-2187-blind-gates/LAW.md), [RF](../phase-2186-redundant-flags/LAW.md). Internal derivations. Priority unresolved.

## DW2193A · CONDITIONAL · Death process
Use HW2191A's fresh pairs of orbital qubits with equal unknown marginal s on the radius .15 ball and fixed physical T throughout, h=−tr T/3. Independent spectator loads .47≤p≤.53 control z rotations with common offset ≤.2 radians and independent symmetric jitter ≤.2 radians. Take ideal spectator capture first. LN2192G's perturbation is restored in H. Add waiting time w≥0 and active duration D>0 after capture. At each occupied dot an independent exponential clock of rate λ≥0 empties it irreversibly. No refilling or occupancy-dependent change in decay rate from the pointers. The pre-capture collision is complete. One clock acts on all three pointers at that site. Rates are stationary. This is a specified irreversible loss model, not a derivation for a particular material.

As in HW, independent site skips and read outages are each at most .01, successful gates have randomized rail efficiencies ≥.95, and complete signal survival is q²=.9702² independent of all controls. Each pointer has a blank B and two logical rails. The pulse couples B to the current occupation rail with the same real strength. For B–E use a calibrated nonnegative active pulse g of total area π/2. F–H instead allow HW's common fractional gain error ≤.06 and use no estimated decay rate.

## DW2193B · PROVED · Switch record
Write a(t)=∫₀ᵗ g and x(t)=sin² a(t). Given an occupied dot at writing onset and a death at time t during the pulse, the three probabilities at one pointer are

    Pr(1)=sin² a(t),  Pr(0)=cos² a(t) sin²(a(D)−a(t)),
    Pr(B)=cos² a(t) cos²(a(D)−a(t)).

Indeed the first rotation leaves amplitude cos a(t) in B. The second acts only on B and zero. The formulas persist for the actual areas under gain error. Truncate the active lifetime to [0,D], setting t=0 for earlier loss and t=D for survival. The joint rail law is a product conditional on that time and the pulse, generally not a product after averaging. Treating three pointer failures as independent observations of decay would be incorrect.

## DW2193C · PROVED · A clock independent of load
Work at a fixed site with the first two pointers both read, regardless of the third. Conditional on two rail hits, uniform independent rail permutations remove efficiency bias. Let M₁ be the chance the first shows one and M₂ the chance both do. With skip probability β and ideal capture,

    M_j=(1−β)p exp(−λw) ∫₀ᴰ exp(−λt) d[x(t)^j],   j=1,2.

This follows by integrating the survival function against the increasing response, including the endpoint survival mass. Thus

    M₂/M₁ = 2 E_λ x(t),   dμ_λ ∝ exp(−λt) dx(t).

Differentiation on the bounded interval gives derivative −2 Cov_λ(t,x(t)), strictly negative by the independent-copy covariance formula since continuous x traverses [0,1]. The ratio equals one at zero rate. On any fixed compact rate interval the derivative is bounded away from zero by continuity, and M₁ has a positive lower bound. Clipped empirical inversion has O(1/n) mean squared error by bounded indicator variances. The constant depends on the pulse and rate range. This does not identify an unknown gain law simultaneously.

With common known waiting duration and the same rate throughout, even β need not be known. For the first pointer conditional on both reads let M_B denote the blank probability. At calibrated area it equals β+(1−β)p exp(−λw) J, where J is the expectation of x(t)(1−x(t)) for the truncated active lifetime. Thus subtract M₁J divided by the integral for j=1 to obtain β, then solve for p. Estimated gains here mean frequency ratios only. The calibrated pulse is a physical premise.

## DW2193D · PROVED · Continuous inversion and an optimal pulse
A positive logical report certifies a true occupied spectator. Use the first pointer at each site and the conditional signal states C_i,C_12 given positive reports at one or both sites, and unconditional C on signal survival. Since the flags depend only on occupations and independent ancillary variables, BG2187C gives

    ρ_in=[C−p(C₁+C₂)+p² C_12]/(1−p)².

Pauli tomography with constant allocations and C's estimated p has squared marginal risk O(1/n) for a fixed calibrated pulse and bounded rates. The input prior of OO2184G gives the inverse-count floor. This estimator is distinct from the finite cube experiment.

For a fixed allowed window and nominal area π/2 under peak Ω and slew S, start HW2191C's shortest triangle or trapezoid immediately and extend it by zero. This maximizes every positive coincidence probability in C. Indeed until its descending ramp the envelope equals min(St,Ω), so no competitor has greater accumulated area. On its descending ramp the remaining area is g(t)²/(2S). A competitor with greater accumulated area there must have smaller instantaneous height, since stopping a height h needs at least h²/(2S). The positive area difference therefore cannot grow from zero. After the ramp the full area has been reached. This proves pointwise dominance of x and its powers for each lifetime. This criterion does not optimize sensitivity to λ.

## DW2193E · NO-GO · Unobserved storage losses
If the waiting stage has its own unknown survival and no zero-wait arm, the active clock does not resolve the initial load. In BG2187F use p=.53, c=√.97 and waiting loss .47(1−c)/(1.06c). This is an exponential waiting stage at any fixed positive w by choosing the rate accordingly. The lower-load model has no waiting loss and contracts both input transverse planes by c. Their surviving labels and signal outputs coincide, with h=.70 versus .686. The subsequent active clock and all pointers are common channels, so even collective observation cannot distinguish them.

A randomized zero-wait arm changes the model. With stable active dynamics the ratio of first positive probabilities at w and zero gives waiting survival exactly, including for nonexponential waiting laws, provided routing is independent and the same pulse and skip law apply. C recovers the original load on the zero-wait arm. An unknown common dead interval before both arms is still hidden.

## DW2193F · PROVED · Robust finite decisions
Use N=100000 pairs and HW's schedule. Require per-site probability of loss given initial occupation at most L=1/20000 over waiting plus writing. It suffices that λ(w+D)≤L. For each site accept any logical hit and prefer one when labels conflict. Under no loss the HW reporting probability is at least .979. The probability of any jump per pair is ≤1.06L by the load bound. Hence pair availability is at least

    ρ=[.99²(1−.0595³)]²−1.06L.

For a decoded vacancy the chance of true occupation is at most .53L/(.47×.979) by retaining true vacancies in the denominator. By site independence double decoded vacancies have contamination below .000116. This bound holds for every detector order. Their singlet mean is therefore at most .764528 under h≤.686 and at least .774910 at h=.70. Both blocks route these pairs to the same cube measurement. Use the first 19000 complete such pairs, abstaining on shortage. True vacancies alone give mean availability at least Nρq² .47². The exponential shortfall bound is below 1/140000. Reject above 14623 singlets and randomize at equality to conditional size .049 at the upper null as in HW.

For the first 1500 pairs, retain HW's two triple-blank events threshold on one prespecified bank. Under no skips the triple-blank chance is ≤.01³+.53L by charging every jump. At skip rate ≥.0068 the same lower bound .0068×.99×.95³ applies. Joint decisions use union bounds.

## DW2193G · PROVED · Perturbed estimation
Couple the records to HW's no-decay experiment until the first jump within each pair. The conditional total variation after pair reporting is at most 1.06L/ρ<.000056: the common mass loses at most the discrepancy from the larger acceptance probability. This bound concerns the classical routing and hidden physical variables, including jitter, with signal measurements obtained by common kernels. Retain iid assignments and HW's first 1500 calibration pairs and 98500 main pairs. The initial two-bit average has mean within .000056 of p and variance ≤.126 by bounding changes of its first and second moments. Thus for its mean x₀, ℓ=1.6x₀−.07 has modulus ≤.779 and RF's slope discrepancy stays below .0009.

Couple the .17 pilot coin before discordance. Actual conditional data and discordance probabilities exceed .914 and .498. Conditional pilot mean changes by ≤2×.000056/.498<.00023 and data transverse multiplier by ≤2×.000056/.914<.000123. The signed exchange second moment stays ≤.85 since z is unchanged and its mean magnitude stays below .146. The cube moment allowance is .00017 by multiplying the latter multiplier-error bound by 4/3. The modulus remains ≥.984 by half-angle projection. The angular allowance is

    .079(.1/.995−.1)+(.079×.1/.995)³/3+arcsin(.000123/.984)<.00018.

Insert these bounds into RF2186G with HW's inverse-count factor (1+3/(jρq²r))/(jρq²r), bias coefficient 4500 and radius .15 projection. The complete count means exceed 1350. Conditional samples within branches remain independent given counts by independent trials. The prior comparator remains the same restricted unconditional menu with rotations and flags granted, since jump times carry no marginal score given the occupations.

## DW2193H · NUMERICAL · Duration and scope
[Replay](checks/control.py), [output](experiments/control.txt). Including LN's full-record capture allowance 2.2×10⁻⁹ gives family size ≤.049851, joint power ≥.957849 and unconditional scaled risk ≤3.312161 against 3.326019. The preliminary stronger check on declaration-conditioned risk did not pass. Even before capture the upper bound given both declarations is 3.348923. This leaves the conditional comparison unresolved. The unconditional criterion was fixed in the design.

At the shortest nominal pulse duration of HW2191C, the sufficient lifetime is 20000 times waiting plus pulse duration, i.e. 20000(w+D). This is conservative, not necessary. It excludes loss during capture itself and thermal reloading. Resource counts remain HW's 200000 incident signal electrons and 600000 pointers plus spectator preparation. No experimental or priority verdict.
