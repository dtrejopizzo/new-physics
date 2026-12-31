# CLOSED · Self-calibration with unflagged storage loss

## Record check

[629-1](../phase-629-signal-bath-frontier/FINAL-MEMO.md) reopens with unknown m and transmission. [Search limits](bibliography/README.md). The connected parameter, threshold over occupancies and nontransferable counterexample were chosen after design. [Rational bisection](checks/learn.py) and [receipt](experiments/learn.txt) use no fitted data.

## SCF1 · PROVED · Efficient information from one record

Keep the same continuum embedding, supplied independent fair tag and qubit of SBF2. Work locally at bath independence h=m², with unknown interior m and unknown connected parameter κ=h−m² allowed to vary on either side. This distinction matters: estimating h itself with unknown m gives a different score. Let X be four times efficient collision-phase Fisher and Y efficient κ Fisher divided by J=1/[m²(1−m)²]. Each target projects out the other target, β, m and unknown common second-read transmission 0<η<1. At κ=0 the full bath κ score is the product of the two centered occupation bits divided by m²(1−m)². It is orthogonal to the mean score by independence. Thus J is both the full unknown-mean benchmark and the known-mean value. The lossless prechosen plane bound X+Y≤1 from SBF2 remains valid: granting nuisance values can only help and postprocessing by parameter-independent loss at a fixed transmission cannot increase those oracle bounds.

Read the first bath occupation Z perfectly. If Z=1 read the second bath mode. If Z=0 count one equatorial signal mode at a recorded uniform angle. Each second count undergoes the same independent unflagged thinning η (no false positives). Include every failure to click. The policy uses no knowledge of m,κ or η. The branch conditional probabilities are

    P(Z=1)=m,   P(click|1)=η t,   t=m+κ/m,
    P(click|0,tag,axis)=η f,   f=(1+cos(β+tag·θ−axis))/2.

In coordinates m, b=ηt, η, β, θ the first three score directions are mutually orthogonal by conditioning and disjoint branches. The phase scores are orthogonal to all three by reflection in the recorded angle. Uniform angular averaging gives, with u=√(1−η),

    I_m=1/[m(1−m)],   I_b=m/[b(1−b)],
    I_η=(1−m)/[η u(1+u)],   X=(1−m)(1−u).

Indeed the η integral is the mean of f/[η(1−ηf)], using mean 1/(1−ηf)=1/u by tangent half-angle substitution. Phase uses THA1 with endpoints 0,η and the fair-tag half subtraction. These observables identify all parameters on the circle: m and b are directly measured, the signal mean is η/2, and the two nonzero first harmonics identify the two phases. No reference source is needed under common thinning.

Since κ=m(b/η−m), its gradient at independence is (−m,m/η,−m²/η). In the orthogonal score coordinates the inverse efficient information is the sum of squared gradient components over the corresponding information entries (equivalently minimize the score norm subject to unit change of κ). Thus

    Y=(1−m)² / [1/η − m² + m² u(1+u)/(η(1−m))].

The last term prices learning η from the signal counts. Without it one would report an oracle gain. These are expected per-attempt Fisher fractions, not finite-confidence precision or a detection of nonzero correlation.

## SCF2 · PROVED · Two different storage thresholds

At m=1/4 and η=0.95, X>0.582 and Y>0.554, hence X+Y>1.136. The lossless limit is (3/4,3/5), compared with (3/4,3/4) at known m. Both fractions increase strictly with η since u falls and the positive denominator of Y decreases. At η approaching zero both vanish. The unique threshold X+Y=1 for this policy and occupancy lies between 0.883717 and 0.883718 by rational bisection in u. This is a comparison against the entire lossless prechosen two-plane region, not a claim of optimality among all adaptive receivers.

For the broader class that first measures one bath mode and chooses a second pure bath count or a uniform equatorial signal count with arbitrary probabilities depending on the first outcome and tag, some interior m permits X+Y>1 exactly when

    η > (√5−1)/2.

For necessity grant m and η. The phase fraction is at most 1−u by THA1 and half subtraction. At independence, even measuring the second bath mode every time gives normalized κ information η(1−m)/(1−ηm)≤η. Indeed the two conditional bath probabilities before thinning are m+κ/m and m−κ/(1−m), and both equal m at independence. Averaging their squared thinned slopes over Z and dividing by ηm(1−ηm) gives this bound after normalization. Removing any such counts cannot improve the oracle value. Thus η>u is necessary. For sufficiency the SCF1 policy approaches (1−u,η) as m decreases to zero. Strict inequality then holds at some positive m by continuity. This is not uniform estimation near a boundary. The expected number of double clicks at independence is Nηm², so very small m may render that limit useless at finite N.

## SCF3 · NO-GO · A distinct transmission can erase identifiability

If the bath and signal second reads have unrelated unknown transmissions η_B,η_S, only η_B(m+κ/m) is seen on the bath branch of SCF1. At any interior point, change κ slightly and rescale η_B inversely, preserving every record probability. Efficient κ information vanishes even with unlimited repetitions. This failure is specific to the policy. Occasionally completing the bath record after Z=0 would provide a separate conditional mean. With both means measured and the same η_B for both bath branches, their m-weighted average equals η_B m, identifying η_B. The price of this change remains open.

## OPEN

Optimize conditional allocation when η_B and η_S differ and the first detector is imperfect. Require a finite-sample test that can separate a true connected moment from a drifting detector without treating rare events as known.
