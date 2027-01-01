# Temporal order separates switching from gain uncertainty
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TW](../phase-2194-thermal-write/LAW.md), [HW](../phase-2191-heralded-write/LAW.md), [capture](../phase-2192-local-number/LAW.md). Internal results. Priority open.

## SG2195A · CONDITIONAL · Timing and two experiments
Use TW2194's fresh sites with occupancy probability p in [.47,.53] at writing onset, zero extra wait, Markov entry and escape rates α,β, no feedback from the pointers and faithful current-number control. The two sites in each pair have independent clocks and loads. Initially treat capture as ideal. Each site has one common drive enable of probability c≥.99, one common bypass live probability ≥.99, no false labels and randomized rail efficiencies ≥.95 as in HW. Read the stored pointers at the end. Assume lossless pointer holding and no cross-talk.

An early pulse and a late pulse each have duration lG, l=1/40, separated by an idle gap G. Total duration D=(1+2l)G. Use nonnegative fixed-axis envelopes of nominal area π/2. Two early pointers run in parallel. In B–D all three are full pulses with a common possibly random gain in [.94,1.06] independent of the physical process, fresh across trials. In E–G only one early pointer is full. The other has half its area and all three share a fixed unknown gain g in that interval. The second schedule is an identification experiment with different statistics.

## SG2195B · PROVED · Directional evidence under arbitrary bounded gain
A reported logical label j requires the dot to have visited j during that pointer's pulse. Otherwise the generator annihilates the j rail and cannot populate it from blank. This remains true for any sequence of switches within the pulse. Thus an early zero and a late one certify at least one entry, and the reverse certifies escape. With conflicting early reports accept either witness that matches the late report in the required opposite direction. The time ordering, not the blank count, gives this implication. It detects occupation changes within the model. A driven nonthermal change would also qualify.

A single full-area setting cannot in general recover gain. With zero rates the gains 1±a give identical count laws for every a in (0,.06] because sin²((1±a)π/2) agrees. The sign ambiguity concerns counted rails, without coherent interference with the blank. Gain-only fluctuations cannot explain opposite ordered labels.

## SG2195C · PROVED · Exposure cost
Write h=(α+β)D and r=.99, e=.95. With probability at least .47αG exp(−h) the site starts vacant, makes exactly one entry in the idle gap and has no other switch. This follows by integrating the two exponential holding factors over that gap. Exchange rates for escape. On these paths each active pointer has logical probability ≥r by the .06 gain cap. Conditional on the gain the two early attempts are independent, as is the late read given live masks. Thus the probability of either directional witness at one site is at least

    r² [1−(1−re)²] re × .47 h exp(−h)/(1+2l).

For entry alone replace h outside the exponential by αD. The analogous escape bound uses βD. The gate factors occur once per site. Independent trials and the uniform conditional bound at both sites give miss probability at most (1−lower bound)^(2N). This also holds conditioning on the logged assignment. Reject no switching on the first witness, with zero size under ideal labels.

For small h the separation order for detecting any switching is 1/N. To see necessity couple to the frozen path until a first switch. Per site the chance of a difference is ≤.53h. Thus even collective output variation is bounded by 1−(1−.53h)^(2N). Power minus size .90 requires this to be at least .90. Sufficiency at a sufficiently large constant divided by N follows from the displayed bound. This is a rate statement for testing, not estimation of an unrestricted gain distribution.

## SG2195D · NUMERICAL · Same pair budget, changed clock
At h=.00005, N=100000, [rational replay](checks/control.py) gives switch power ≥.983613 including LN's capture allowance. The same bound applies to a single active direction at that exposure. The first-switch coupling of TW2194G still applies to the three full pulses. On frozen paths the three report distributions are unchanged by timing. Charge every path with any switch exactly as there. Thus the same records retain the source and skip joint power ≥.957849 and unconditional scaled risk ≤3.312161 under their original hypotheses. For simultaneous success on all three alternatives the union guarantee is only .941462. It does not establish .95 for that stronger target.

The gap is forty pulse widths. At fixed D each pulse takes D/42, so compressing the same shape from D multiplies peak by 42 and slew by 1764. At fixed hardware the total time must instead be at least 42 times HW2191C's shortest nominal full pulse. The rate sum has to satisfy the budget over this longer interval. There are still 600000 pointers and 200000 signal electrons. These facts limit extrapolation to a device.

## SG2195E · PROVED · Inverting the reference law with frozen pulse intervals
Use the half-area setting in A. Let u=αG, v=βG, 0≤u,v≤L=.002. Condition on all three pointer rail hits including blanks. Fair independent permutations remove efficiency bias. Record probabilities E₀,E₁ for the early full label, H for any logical half label, and C₀₁,C₁₀ for ordered opposite full labels. For a reference law Φ₀ suppress switches only during the two pulse intervals. Write q=sin²(gπ/2), b=sin²(gπ/4), φ(s)=∫₀¹ exp(−st)dt. Then

    E₀=c(1−p)q, E₁=cpq, H=cb,
    C₀₁=E₀ q u φ(u+v), C₁₀=E₁ q v φ(u+v).

The transition factors solve the two-state forward equation across the gap. On the gain interval q≥.99, |q'|≤.30, b≤.55. The ratio H/(E₀+E₁)=1/(4 cos²(gπ/4)) has derivative π sin(gπ/2)/(16 cos⁴(gπ/4))>.6. For two moment vectors at sup distance m, the ratio difference is ≤(1+.56)m/.98 using E₀+E₁>.98 and the ratio bound .56. Hence gain difference is ≤3m, and c difference ≤(2+.30×3)m/.99<3m. Load difference is at most 2m/.98 by dividing E₁ by the sum and expanding the numerator as a weighted difference of the two components.

Each E_j>.46. Dividing the corresponding C by E_j q gives transition differences at most [(1+L)/(.46×.99)+L×.30×3/.99]m<3m. For rate-vector distance M, multiplication by φ changes the identity-map difference by at most 2LM since 1−φ≤L and |φ'|≤1/2. Therefore M≤3m/(1−2L)<4m for m>0. Overall the reference inverse has Lipschitz constant at most four. This argument also covers zero rates.

## SG2195F · PROVED · Switches during the pulses do not break injectivity
Let Φ include all switches. Couple its Poisson construction TW2194B to Φ₀ using the same rate L in gap units, ignoring the edge marks in Φ₀. The difference is zero with no edge mark. Write δ for sup distance in (p,c,g,u,v) between two candidate parameters and P for the probability of at least one edge mark, P≤2lL. For identical dot paths and enable bits the probability of any of the five events changes by at most 4δ due to gain alone. Indeed the unitary difference on the pointers used in that event is bounded by integrated generator difference via Duhamel, at most πδ for two full pointers. Binary event probability difference is at most pure state vector distance. The unused pointer traces out conditional on the path.

For fixed marks couple initial bits and enables at cost ≤2δ. Couple each transition using a common uniform draw with row variation ≤δ/L until disagreement. On the edge event each of Φ and Φ₀ pays at most Pδ for gap transitions by independence of gap marks. Only Φ pays for edge transitions, at most 2lδ by expected count. Adding both gain and initial costs gives

    ||(Φ−Φ₀)(θ)−(Φ−Φ₀)(θ')||∞ ≤ [2l+2(2+1+4)P]δ ≤ .0514δ.

Consequently the exact moment map has inverse Lipschitz constant at most 1/(.25−.0514)<6. The argument allows multiple jumps and arbitrary nonnegative shapes of known total areas for the bound. Computing the exact forward map for fitting requires the shapes to be known.

## SG2195G · PROVED · Recovering the continuous input
Fit the exact moment law by minimum sup distance over the compact parameter box. Complete hits occur with uniformly positive probability, so frequency squared errors are O(1/n) and F gives that order for all five parameter errors. For conditional signal tomography use early label one versus its complement after the same hit selection. In the reference law the difference in probability between initially occupied and vacant is cq≥.9801. In the exact law it is ≥.9801−2lL by coupling during the early pulse. Invert these two independent binary channels on subnormalized Pauli tomography blocks as in TW2194E, then divide the true double-vacant block by (1−p)². Transition probabilities are Lipschitz by the same coupling, with denominators bounded away from zero. This gives the inverse-count squared marginal risk order including calibration, with the lower bound inherited from OO2184G. It assumes ideal capture and a stationary common gain. The finite guarantee of D is not applied to this schedule.

## SG2195H · NUMERICAL · Limits of the check
[Output](experiments/control.txt). The replay uses an upward-rounded power bound at scale 10¹⁸ and rational trigonometric envelopes. The thermal law, path coupling and inverse proof are analytic. No finite fit precision, independent novelty or feasibility at a specified clock is asserted. A logical misrouting event could imitate a jump. The next issue is whether unknown wrong-rail errors can be separated from weak switching.
