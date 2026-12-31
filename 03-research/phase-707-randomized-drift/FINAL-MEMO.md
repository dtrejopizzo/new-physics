# CLOSED · Randomized differential tracking with a changing common phase

## Record check

[706-1](../phase-706-imperfect-routing/FINAL-MEMO.md) permits interleaved drift. [Search](bibliography/README.md). The trajectory box, mismatch budget, step constant and tracking examples were chosen during analysis. [Exact checker](checks/drift.py) adapts 706 with [receipt](experiments/drift.txt). No claim of priority for differential measurement or randomized assignment.

## RDT1 · CONDITIONAL · Center the two possible experiments before each draw

Retain [706](../phase-706-imperfect-routing/FINAL-MEMO.md) including its imperfect routing, sign independence and fresh conditional input promises. The two possible effective vectors in slot n are d_n+β_n and d_n, where d_n is instrumental and β_n is the physical difference in coordinates (intercept, L times angular-frequency shift). Require both vectors and β_n separately in [−1/4,1/4]² after coarse localization. The realized input must still obey the positive-band promise. A slope drift here means an additive shift at the model input, not arbitrary downstream distortion. A rail-global phase at readout can equivalently enter the intercept.

Given the past, fix the two potential input laws and detector responses before choosing a fresh fair sign A. Use signal for A=+1 and reference otherwise. There is one emission per draw, no forced alternation or exact quota. For current differential estimate z in the same box synthesize the 697 analyzer with target A z/2 using the existing ten settings and fresh independent draws. Update with 2A times the 706 vector score including interpolation weights. Clip the estimate to the box. The effective d_n may depend on the past and change arbitrarily between slots. The sign A is distinct from the later private mixer sign of 706.

At each t let x=(1,t/L) and y_s=(1,1.4s) in bin s. For the two assignments let w_± be the unconditional ideal arrival densities and g_{s,±} the predictable scalar restoring gains of 706. Write h_±=w_± g_{s,±} on the two bins. Require

    ∫_bins |h_+−h_−| dt ≤ m.

This permits distinct packet phases and bounded intensity or response differences. A shared envelope with unchanged gain gives m=0. We do not claim that independent sources automatically match. The separate drift path of phase 704 did not require this matching.

## RDT2 · PROVED · Drift changes curvature and need not bias the lock

Suppress n and write e=β−z and M=(d+β/2)·x. The two ideal conditional sine means before the differential sign are sin(M±e·x/2). The randomized score therefore integrates y_s times

    [(h_++h_−)/2] cos M sinc(e·x/2) (e·x)
      + (h_+−h_−) sin M cos(e·x/2).

This identity is exact before the bounded implementation errors. Since d+β/2 is the midpoint of two box points, |M|≤1/2. Likewise |e·x/2|≤1/2. Consequently cos M sinc(e·x/2)≥(7/8)(23/24)>5/6 and is at most one. The first term uses the mean density (w_++w_−)/2 with bin masses ≥.30 and a weighted mean gain in [.947,1] wherever the density is positive. Thus all 48 curvature vertices of 706 apply and give μ=.330. The second term has vector norm ≤sqrt(1+1.4²)m. In particular no drift increment enters the matched bound. Cancellation is an expectation over possible assignments in the same slot, not subtraction of measurements at two different times.

Let b₀=3/32768+(40/31)ε with ε from IPR3 and let V be its second moment bound. The implemented differential score G satisfies

    e·E(G | past) ≥ μ||e||² − B||e||,
    E(||G||² | past) ≤ 4V,     B=1.721(2b₀+m).

Each conditional stream contributes at most its own bias after averaging the factor two. Both target analyzers lie inside the interpolation domain. The carrier, loading, sea, phase cycling and reset bounds apply separately, so shared noise across hypothetical assignments need not be modeled.

## RDT3 · PROVED · Endpoint risk with trajectory variation

Let r_n be the root mean square Euclidean error after slot n for β_n. Use the step 1/[μ(n+1)] starting at zero. Allow deterministic bounds v_n on the L² norm of β_n−β_{n−1} for n≥2, including deterministic trajectories. Set β₀=β₁ and v₁=0. Assume β_n predictable in the conditioning of RDT1. With a=.30, nonexpansive projection, Minkowski and 2B||e||≤aμ||e||²+B²/(aμ) give

    r_n² ≤ c_n (r_{n−1}+v_n)² + B²/[a μ²(n+1)] + 4V/[μ²(n+1)²],
    c_n = 1−(2−a)/(n+1).

Define K=4V/[(1−a)μ²] and D=B²/[a(2−a)μ²]. The square root of the right-hand map on a nonnegative input is sqrt(c_n)-Lipschitz by the reverse triangle inequality in two dimensions. For zero movement the barrier sqrt(K/(n+1)+D) follows by substitution, since (1−a)K/[n(n+1)]≥4V/[μ²(n+1)²] and the initial error squared is at most 1/8. Induction therefore gives

    r_N ≤ sqrt(K/(N+1)+D) + sum_{j=2}^N v_j product_{i=j}^N sqrt(c_i).

A deterministic sufficient bound is total variation ≤.020 for a fixed trajectory. For random paths the stated sum of L² increments suffices. This is not a claim about the L² norm of total variation alone. The factors suppress early changes. Restarting on any terminal window gives the same formula with local indices and costs only the observations in that window.

At N=100000 including all references, the first term is below .074 for m=0 and .079 for m≤.001. With movement contribution ≤.020 the endpoint energy RMS is below .094 ℏ/L or .099 ℏ/L respectively. These are endpoint bounds, not simultaneous bands for all slots or tests detecting every small change. For a per-slot bound v, a window of length n gives squared risk at most 2K/(n+1)+2D+2n²v². Balancing the variable terms by n near (K/v²)^(1/3) gives a tracking upper bound of order K^(2/3)v^(2/3) plus the implementation floor when that window fits. No matching lower constant is implied.

## RDT4 · NO-GO · Allocation confounding

For a known deterministic alternation let two worlds have constant physical intercepts ±a, with 0<a<1/4. In each world set the instrumental intercept to the opposite value exactly on signal slots and to zero on reference slots. This nuisance is predetermined. Use identical envelopes and hardware in both worlds. Every actual input is identical even under subsequent adaptive processing. The worst intercept squared risk is at least a² by averaging losses. The same construction works for randomized allocation if the instrument can respond to the current assignment before applying the offset. An analogous frequency ambiguity holds if the nuisance is a physical spectral translation at the input and the band has sufficient margin. The no-go does not cover a restricted smooth nuisance with known increment smaller than a.

## OPEN

The estimator uses a matched reference, prior localization, active controlled ramps and a prescribed family. It does not establish a passive information advantage over all matched benchmarks. Compare the same experiment against its strongest constrained rival before tightening more device tolerances.
