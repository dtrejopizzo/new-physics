# One shared field mode per slot and the price of a noisy flag

## Record check

[Design](DESIGN.md), routes 265–267, [JD–JF](FLAG-PRICE.md), [IZ–JA](BATH-SIMULATION.md), [HH](SWITCHED-COUNTS.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). Reopen JF by controlling the number of independent field directions instead of bounding their strength. The fixed line partition and transmission examples were chosen after analysis. Priority OPEN.

## AP1827JG · PROVED · Adaptive reduction by local parity

Use fresh even source registers and local even instruments with classical feedback only. Allow any parameter-independent shared fermionic state across disjoint windows. For each history suppose that all dependence of the retained rows on this shared input factors through one normalized annihilator in the current window. Its shape, rail composition and strength may depend on the history. Other local ancillary systems may have any fixed even state independent of the shared input and of other slots.

For any outcome, pulling its effect back and averaging over the fresh inputs leaves an even operator on that single mode. It is a linear combination of the empty and occupied projections with coefficients equal to the outcome probabilities for the two occupation eigenstates. This reduction also propagates future correlations: testing against any future even effect gives the expectation of the product with the pulled-back effect, because no other system from the current instrument persists. Induction reproduces the whole tree by measuring the selected bath occupation first and then drawing the local record with the corresponding input bit. No occupation is recorded by the original receiver.

Grant an augmented record of these bits. Given its past, the next bit has a parameter-independent conditional law: earlier local likelihood factors cancel from the normalized field update once the earlier bits are specified. This holds for adaptive settings, with the actual controls depending only on their original records. The argument does not assert simultaneous occupations for all counterfactual choices. Thus the bits add zero conditional score. If the independent collection planes obey HH and the common mandatory loss acts after passive collection, the conditional slot experiment given the bit is a parameter-independent channel of the attenuated local signal planes by IK's vacuum commutation. HH bounds its joint coordinate trace. Conditional scores are martingale differences. Forgetting the bits cannot increase information.

The rank-one condition concerns the range of the map from shared field to retained rows, not the number of rails in the chosen vector. Even two field modes can carry a noncommutative one-particle block. [IN](SEA-PAIR.md) supplies an entangled example respecting local parity. This invalidates a universal extension of the bit simulation, without showing an estimation advantage from two modes.

## AP1827JH · CONDITIONAL · Dense arbitrary access at period 12

Take the modified II source below on eight bare sharp lines with P=12 and 50000 pairs. Split lines once into independent groups U and W, possibly after a fixed rotation common to all slots (identical sea multipliers). For every history require

* rank at most one for the map L_U from U into all retained rows in a slot,
* squared operator norm at most 10⁻¹⁴ for L_W before mandatory loss.

Keep all other independent comparison rules, including arbitrary joint even measurements and at most five retained modes. There is no bound on L_U beyond passivity and no probability floor. These hypotheses concern the premeasurement coefficients after the source contact. In particular an entire chosen flag rail can have arbitrary temporal readout in every slot, with matched rows on the other lines. They do not allow arbitrary drift of the partition between slots.

Use IZ with D equal to identity on U and a₀=1/5000000 on W. Only L_W enters the feasibility inequality. Replace the attenuated W windows by their independent marginals and leave U unchanged.

A failed route was to apply IF's quadratic deletion cost on W alone. Even local effects can contain a product of odd U and odd W terms, for example hopping between two modes. Reversing W alone does not preserve that product. Instead use [ID](SHARED-SEA.md) before measurement with the linear trace norm estimate, tensoring the untouched U state. The cut estimate in IF gives total variation at most

    δ=n(16/33)a₀².

After replacement W is fresh, so JG applies. Equivalently the original unattenuated apparatus with independent W windows gives the same simulated law by IZ. The independent scaled minimax bound is therefore 10125/2546−4nδ>3.97. This is a period-12 result with a different source budget from JA. The original period-500 comparison is unchanged.

### Revised causal cost

Change the survival d of the source dot from 10⁻⁷ to 10⁻¹⁴ and the normalized taper to C sin¹²(πt) on the unit interval, with the same carrier 256 and matched .8 capture. All parties use this same input. The [II proof](CAUSAL-DRAIN.md) applies with endpoint order 12 and C<3. The column mass outside [128,384] is ≤(12π/128)^24<10⁻⁹. For the rotating numerator y and survival denominator √H in II, bound orders zero through two divided by √H by 23, 5520 and 23·53000. On the first half use √H≥1/√2. For remaining time z≤.05 use 3(12π)^j .16^(12−j)·10⁷. In the middle H≥zy²/25 by concavity and the logarithmic first and ordinary second derivative ratios are bounded by 12/z and 132/z²+12π². The detector uses the reversed estimate. Differentiation as in II gives pole command below 140 and slew below 130000 in the same rotating units. The source coupling action is 14 log 10. These are model budgets, not demonstrated device settings. IJ's upper bound remains below 3.94 because the matched transmission stays in the HZ interval and its residual probability majorant decreases.

## AP1827JI · CONDITIONAL · Joint flag transmission and incompatibility

In JH further specialize to the 2+3 allocation of JE. Fix the flag rail g in the group U and take the private modes and the two-row member from W. Use one flag output with pre-loss squared signal coefficient t, mixing only g and a normalized U bath mode. The other four outputs can be matched. In the independent W comparison grant the exact attenuated private modes and two-row plane, simulating their parameter-independent channel afterwards. Reveal the U bit before its mandatory loss. Given its value m in {0,1}, an input flag occupation is retained with coefficient t after moving uniform loss upfront, and the other input has mean ηm. The output flag is classical because the source was diagonal in its flag and the other input is diagonal. Its mean conditional on a private electron is

    q=t p+(1−t)ηm,   p=η/2.

In 1819's notation the private Bloch vectors for the original flag bits are B and −pB/(1−p), with transverse slope v and constant axial component of magnitude √(1−v²) for B. Averaging gives zero. Conditional on the output flag they become tp B/q and −tp B/(1−q), by the classical binary transition. Omit zero-mass branches. The probability η of a private electron is constant, as are the flag weights and the empty-private law.

Apply HH's single-record qubit trace bound to each branch and reveal the independent two-row commuting label. The three-row trace contribution at radius r is at most

    η v² t² p² / [q(1−q)(1−r²)]
       ≤ b v² C(t)/(1−r²),   C(t)=t(1−p)/(1−tp),   b=η²/(2−η).

Indeed q lies between tp and η−tp≤1−tp. At t=0 the contribution vanishes directly. This uses a single joint record, so there is no extra factor of two. The conditional expression is tight at the center for the granted private qubit by measuring an equatorial axis. The upper envelope uses the less noisy endpoint m=0. No claim of simultaneous attainment by the unaugmented receiver follows.

Integrate as in HH for a uniform upper cap on t, replacing the rank-three contribution by C(t) times its previous bound, then subtract 4nδ. The [check](checks/single_bath.py) and [receipt](experiments/single_bath.txt) give scaled lower bounds above 4 at cap .99 and above 4.3 at cap .9. These are caps on flag transmission, not minimum efficiencies.

OPEN. The high-transmission comparison is restricted to one shared field direction after replacement and costly suppression on the complementary lines. Bound the additional information of a second coherent field direction, including mixed parity terms, without treating it as a second classical bit.
