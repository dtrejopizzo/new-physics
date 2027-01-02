# Recovery from a physical loss port
## Record check
[Design](DESIGN.md), [screen](bibliography/), [captured state](../phase-2963-vacancy-ceiling/LAW.md), [earlier crossover](../phase-2902-loss-crossover/LAW.md). Reopen 2963-7 with an accessible output of the attenuator. All central information values below are directional per attempted pair at zero coherence.

## DA2964A · CONDITIONAL · Location of loss
Keep VC2963A's continuum source and herald. First project onto the common aperture with equal intensity u=c². Its orthogonal complement remains hidden. Then a passive vacuum splitter sends fraction r to the four primary counters. Retain fraction h of the signal arm A's rejected output equally on both rails. No B drain access. Write t=ur, s=u(1−r)h, z=t+s, δ=1−z and C=.99−v+.005(1−t). Use 0<t<1 and 0<v<.99. The single-particle A isometry on each rail has amplitudes √t,√s,√δ in orthogonal outputs after combining hidden ports. Assume rail-independent transfer including phases or calibrated compensation. Compare using an aggregate occupation alarm with retaining both extra modes. Neither record reveals the initial mixture label.

## DA2964B · PROVED · Full drain
A passive rotation on the first two outputs maps (√t,√s) to (√z,0), reducing to A transmission z and B transmission t. As in VC2963B the sufficient quantum sector is one accessible A electron and no B minus occupation. Its mass and Bloch scaling are

    q=zL,   L=v+Cδ,   β=v/L.

Indeed the three branch contributions are vz, (.99−v)zδ and .005zδ(1−t). The remaining flags and fixed conditional states are disk independent. Hence I_full=zv²/L by VC2963C. At the center the state derivative acts only on the rail qubit and is traceless. Scalar weight derivatives and changes of the spatial port vector are orthogonal to it, so this directional calculation does not assume that varying transmissions encode disk coherence.

For a selected direction no port rotation is needed. Measure both A output pairs along the same rail axis and retain the rail sign whenever exactly one A particle is seen and B minus is empty. On the informative sector the port state factors from the rail state by the isometry, so ignoring which counter pair fired preserves the directional information. This uses six occupation counters in total. It does not implement arbitrary joint measurements of noncommuting axes on one copy.

## DA2964C · PROVED · Charge only
Now retain the primary state and one classical bit indicating any captured A drain charge, discarding drain rail identity. If the original A occupation was one, only a primary survivor can carry the disk dependence after the drain is traced. When that survivor exists the drain is empty. For two original A electrons, obtaining a single primary survivor and no drain click requires the other electron to be hidden. Its probability is 2tδ and the survivor is maximally mixed. These alternatives have no coherence between different original charges. Requiring B minus empty yields the sole informative block of mass tL with the same β. Thus

    I_alarm=t v²/L=(t/z) I_full.

An ideal charge monitor requires access to the two drain modes even if it reports only their logical OR. At fixed t and v tending to zero both laws are of linear order exactly when δ=O(v). For u=1,h=1, I_alarm=tv and I_full=v. These endpoints are ideal limits. For a fixed bounded window and nonzero compact-band input, u<1 since a band-limited function vanishing on an exterior interval vanishes identically by analyticity. Thus even perfect downstream monitoring leaves quadratic asymptotic order for fixed aperture. Scaling the aperture or accessing its complement is an additional resource.

## DA2964D · PROVED · Which classical loss records suffice
In the original primary informative sector let P be the law of a rail-blind classical marker for no A loss and Q its law when the second A electron was lost. Assume the marker is generated from lost charge alone with no other input, fixed as v varies, and leaves the primary rail state unchanged within each branch. Write p,q for densities relative to P+Q. The signal contribution has measure tvP and maximally mixed contamination tC(1−t)Q. Differentiating their common-axis binary probabilities gives

    I_marker=t v² ∫ p²/[vp+C(1−t)q] d(P+Q).

These commuting blocks also bound arbitrary directional measurements at zero. For the alarm, P is silent and Q clicks with probability s/(1−t), giving C's formula. With fixed t, dominated convergence using vp²/(vp+C(1−t)q)≤p gives

    lim I_marker/(tv)=P{q=0}.

Thus a fixed marker restores a linear fraction exactly when its clean law has mass on a set impossible under contamination. If P is absolutely continuous relative to Q and ∫(dP/dQ)²dQ is finite, dominated convergence instead gives a quadratic law with coefficient t times this integral divided by (.99+.005(1−t))(1−t).

There are intermediate orders. On [0,1] take Lebesgue densities 1 and 3y² respectively. With b=3C(1−t), integration gives t v^(3/2) arctan(√(b/v))/√b, of order v^(3/2). This is a statistical marker example only. It requires access to actual lost charge. Fixed finite binning makes every nonempty positive-probability bin overlap and restores quadratic order.

## DA2964E · PROVED · Paying for nuisance
For either physical design let a=z or t respectively, so the informative flag probability is aL and gain g=av. Use n fresh attempts on the unknown disk |x|≤R and n on a known unit +X input under identical stationary conditions. On target attempts use a fair X/Y choice and twice the coordinate signed outcome on the informative block, zero elsewhere. Its empirical vector M has mean gx and mean square fluctuation ≤4aL/n. The empirical X score on standards with fixed X axis has mean g and variance ≤aL/n. Fit the disk by minimizing ‖M−ĝx‖, defaulting to zero when ĝ=0. As in VC2963E, risk is ≤min(4R²,8(4+R²)L/(nav²)). Count 2n attempts, including all blanks. No numerical transmission or vacancy estimate is required.

For opposite x=(±b,0), b=min(R,1/(2√(nI))), I=av²/L, the informative blocks commute and the other blocks agree. Their per-attempt affinity is ≥1−Ib² by VC2963D. Even joint access to all copies and standards gives worst risk ≥(1−1/√2)b². This matches the reconstruction order at fixed total cost up to constants. It is not a detector-rank test.

## DA2964F · NUMERICAL · Check
[Rational replay](checks/control.py), [output](experiments/control.txt) verify 24 parameter combinations, including the ideal endpoint. At v=1/64, u=1 and r=1/2, the primary-only information is 25/103232. A perfect alarm gives 1/128 and the retained drain gives 1/64. Gains here refer to the direction at zero and an idealized port, not measured hardware.

## DA2964G · NO-GO · Fixed missed fraction
At fixed t and s<1−t, even full access to both retained drain rails leaves I_full/v tending to zero. No postprocessing or collective estimator can restore linear-order disk risk scaling by E. The upper ceiling uses this three-branch bath and vacuum attenuation. In particular it says nothing about a coherent marker of the initial bath, or a changing marker law as the bandwidth increases.
