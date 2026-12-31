# CLOSED · Longer records versus independent waveform choices

## Record check

[732-1](../phase-732-disturbed-reference-order/FINAL-MEMO.md) constructs equal pair laws for outcome-dependent flips. [630](../phase-630-self-calibrated-frontier/FINAL-MEMO.md) treats a different self-calibration problem. Searches included gate set tomography, hidden Markov models and similarity gauges. [Priority limits](bibliography/README.md). Treat realization by similarity as a background technique. Pulse selection and conditioning comparisons followed inspection of the first four-command determinant. [Exact rank check](checks/rank.py), [receipt](experiments/rank.txt). No priority claim.

## SEQ1 · PROVED · Two ordered tables determine all word probabilities

Keep the two imperfect reference preparations and click endpoints l,h of DRO4. Use the same stationary two-state instrument at every read. Conditional on the current occupation k, it reports y with probability e_k(y), where e₀(1)=l and e₁(1)=h. It then changes occupation according to a stochastic row T_{k,y} depending on both k and y. The flip probabilities lie in [0,0.1]. There is no further memory or intervention between reads. Define two matrices M_y with rows e_k(y)T_{k,y}. Any such law has a diagonal quantum realization by the Kraus construction of DRO1 with the transition conditional on y. It need not describe a coherent sensor.

Let R have rows (1−r_j,r_j) for the two preparations. Let E have columns M₀1,M₁1, with 1 the column of ones. Both matrices are invertible since r₁−r₀≥0.98 and h−l≥0.9. The first-read table P=RE and ordered pair slices Q_y=R M_y E are observable, with rows indexed by preparation and columns by final bit. P follows by summing the final bit for each first bit. Set

    K_y=Q_y P⁻¹=R M_y R⁻¹.

The vector of probabilities of any word y₁…y_n on the two preparations equals K_{y₁}⋯K_{y_n} 1 since R1=1. A signal preparation with first-bit distribution row p has mixture row p P⁻¹ in this representation, hence its word probability is p P⁻¹ K_{y₁}⋯K_{y_n} 1. This includes a first occupation obtained from the dot signal law. Equality of the two reference pair tables and all available signal first-read laws is necessary and sufficient for equality at every finite length. Decisions to stop or to choose fresh preparations based on past bits preserve equality by conditioning. This concerns exact laws. Additional samples can still improve precision.

Conversely, given the tables, choose candidate endpoints l,h. They fix E and R=P E⁻¹, then M_y=R⁻¹ Q_y E⁻¹. The row sums are E's corresponding column by marginal consistency. Keep exactly the candidates satisfying the probability and flip boxes. At strict interior points all entries and report probabilities are positive, and small changes of both endpoints remain feasible by continuity. This describes a two-parameter ambiguity before signal constraints. No number of idle repeats fixes it.

## SEQ2 · PROVED · Exact rank test for the signal disk

Let each pulse have known physical occupation c_i+b_iᵀz for the two real disk coordinates z, reflected in the mirror case. The observed first mean is

    (1,c_i,b_iᵀ) θ,    θ=(l,h−l,(h−l)z).

The row span has dimension four if and only if all interior full parameter tuples are identifiable from these signal means and the two reference tables. Sufficiency follows by inversion and SEQ1. At rank below four take a nonzero null vector (a,b,v). Small displacements preserve interior constraints and the reference tables via the preceding reconstruction. They move z unless v=b z. This exceptional equality cannot hold for every interior z, as then b=v=0 and the first constant column forces a=0. Thus some distinct targets remain indistinguishable at all horizons, yielding worst squared loss at least one quarter of their squared separation by averaging the two losses. This applies even with unlimited reference repeats and signal rereads. It does not cover trusted transitions inserted between reads.

In particular three distinct signal first-bit settings cannot identify the whole disk uniformly in this model. Four independent settings recover the target from their first means alone. To recover transition rows one also needs the reference pair tables and nonzero report probabilities on both hidden states. At a forbidden event its transition row is unobservable.

## SEQ3 · PROVED · Two explicit four-command realizations

Use the rested [720](../phase-720-low-carrier-disk/FINAL-MEMO.md) source and filter. Write H(a,b) for the unit command rising for 1/4 from time a, flat until b, falling for 1/4 and zero elsewhere. Put U=H(0,3/8), V=H(1/4,3/4). Compare

- U, (2U+V)/3, (U+2V)/3, V.
- U, V, H(0,3/4), H(1/2,3/4).

All respect the same amplitude and slope caps. At either detuning 0 or 10 the four-by-four signal matrix has full rank. In the stated unscaled coordinates the first menu has inverse infinity norm above 1500000 and the second has inverse infinity norm below 4805. This is a worst-direction sensitivity to errors in means, not a ratio of statistical risks.

**Enclosure.** The check reuses the [724](../phase-724-adaptive-resonance-bound/FINAL-MEMO.md) midpoint and degree 42/44 spectral integration with 20000 cells. Corners are aligned. The six magnitude kernels meet the derivative bounds of LCD2. Each complex overlap error is below 2·10⁻⁸ by (1+138/24)/20000² and the same 48-digit arithmetic bound. The squared-load error is below 2·10⁻⁹ by the second derivative bound 12 for the coupling square. The mirror mass removed is between the degree 42 and 44 sums before quadrature correction. Their reported internal difference before division by 2π is below 10⁻¹⁰. The moment propagation bound of MIR2 is below 10⁻⁹ and the frequency integral midpoint correction is below 6·10⁻⁸ by ARB2. Use 7·10⁻⁸ for the total spectral error.

All computed overlap magnitudes are below 0.25. Thus the center occupation error is bounded by 7·10⁻⁸+10⁻⁹+2(0.25+10⁻⁸)·2·10⁻⁸ before rounding. Each cross coefficient error is below 1.1·10⁻⁸ by the product rule. The first column is exact. Including 12-decimal rounding gives matrix infinity error below ε=1.5·10⁻⁷. Both menus use fixed rested transfer, not unknown inter-shot tails. With n the computed inverse norm from exact rational cofactors, nε<1. The Neumann series and the reverse perturbation inequality put the true inverse norm between n/(1+nε) and n/(1−nε). The [receipt](experiments/rank.txt) lists the interpolated menu first, then the varied durations, each in detuning order 0,10. The verifier compares exact fractions before formatting.

**Statistical scope.** For the second menu at least floor(N/4) fresh shots per setting give mean-square error of the first-mean vector bounded by 1/floor(N/4) by Bernoulli variance. Invert the known true matrix, clip the gain estimate to [0.9,1] and project the resulting ratio onto the disk. The Euclidean error is bounded by (√2+1) times the inverse infinity norm times the Euclidean mean error divided by 0.9. This gives uniform O(1/N) squared loss without trusted reference occupations or a transition model for later reads. The bound is vacuous at 100000 trials. It assumes known transfer and stationary readout. The arithmetic enclosure certifies rank, not an exact numerical inverse at arbitrary statistical precision.

## Next dependency

Price the conditioning of signal-only calibration in the adaptive design norm. Test whether a known internal calibration pulse can replace trusted empty and occupied preparations without consuming the mirror gain. The finite risk and experimental gates remain open.
