# Timed capture with missed counts
## Record check
[Design](DESIGN.md), [screen](bibliography/), [filter](../phase-2949-causal-spill/LAW.md), [tail](../phase-2948-filtered-spill/LAW.md), [alarms](../phase-2947-diverted-spill/LAW.md). Reopen 2948-6 and 2949-6 for the monitor. Constants selected analytically before data.

## CC2950A · CONDITIONAL · Resources
Keep CS2949 at gain one. On diversion route each cell of length L=T/M to a separate initially empty capture level, M=256. Use one chiral line with sequential nonoverlapping coupling windows, zero propagation delays in the model. Retain the levels privately until occupation readout, lock the response before disclosing the alarm and finish before the next trial. The DS2947 router must have a committed emission before selection. If commitment requires buffering an entire pulse, provide a trusted delay T and include it in the deadline for the forwarded path. This is an additional timing assumption. Parallel readout duration t_r and parallel swap reset π/(2J) can be budgeted after the later of capture completion and response lock. Reserve M fresh thermal modes per attempt at relative energy 35 k_B Θ in addition to CS2949 supplies. This adds at most NM exp(−35) to transcript TV. Assume lossless holding and no feedback.

## CC2950B · PROVED · Capture inverse
In cell time u∈[0,1] use CS2949B with one port and real coupling l. The final level coefficient on the incident field is f(u)=l(u) exp(−∫_u^1 l²/2), with the half multiplying the whole integral. Therefore W=exp(−∫_u^1 l²) satisfies W'=f² and W(1)=1. For any normalized real pulse φ and capture probability p<1, exact f=√p φ requires and is attained by

    W(u)=1−p+p∫₀ᵘ φ²,    l=√p φ/√W.

The physical coupling is l/√L and its rate l²/L. Each cell has a fresh independent level and past cells have disconnected, so these orthogonal input modes undergo independent vacuum loss channels even for correlated inputs.

## CC2950C · PROVED · Taper and speed
Take p=.70, δ=.001 and h=min(u/δ,1,(1−u)/δ). Then φ=h/√d with d=1−4δ/3 by integrating two linear ramps. Both ends vanish. The peak rate times T is at most Mp/[d(1−p)]<599 and at least its value Mp/[d(1−p)+pδ/3]>596 at the first plateau point. Differentiation gives |l'|≤2/δ+|l|³/2≤2004 almost everywhere since |l|<2. The zero extension is Lipschitz with physical slew ≤2004/L^(3/2), allowing corners. This covers the monitor coupling only.

## CC2950D · PROVED · Blind tail
For P projecting onto the M scaled pulses, compute the squared Hilbert–Schmidt residual of V by projecting each step at input position s. In a full later cell, lost fraction is 1−(1−δ)²/d≤2δ/3 since d=1−4δ/3. The area of all such pairs is (M−1)/(2M). In the cell containing s at relative position v, the retained squared projection in cell units is (∫ᵥ¹ h)²/d≥max(1−v−δ,0)². Its integral is at least (1−δ)³/3≥1/3−δ. The original mean step energy in that cell is 1/2. Summing gives τ≤1/(6M)+δ/3+δ/M. FS2948B thus controls arbitrary fermionic occupations without a one-particle promise.

## CC2950E · PROVED · Imperfect readout
Assume diagonal readout with probability ≥.95 of at least one click given any nonempty captured pattern. With n occupied monitored input modes the probability of nonempty capture is 1−(1−p)^n by the independent loss dilation. Pullback of the nonempty event is diagonal since the output event is invariant under independent mode phases and loss is covariant. Hence the aggregate click effect dominates .665 times monitored presence, including with blind spectators. For honest comparison assume conditional probability of nonempty capture on diversion ≤9·10⁻⁶ and each empty-level dark probability ≤10⁻⁸ given empty capture. The union bound times diversion probability .85 gives ≤10⁻⁵ per attempt. This stringent input condition needs calibration. Count up to 256 internal readings per attempt even though only their OR is released.

## CC2950F · NUMERICAL · Transfer
[Rational replay](checks/control.py), [output](experiments/control.txt). Substitute η=.665 and D's tail in FS2948D–E with increased TV. For 72500 attempts, size <.010009 and miss <.017563. Immediate priced risk >.000710 versus stored <.000665 under DS2947D product and alarm costs. No hardware purchase or switching cost is priced.

## CC2950G · NO-GO · Speed floor
With rate cap Γ in the single-level model, p=1−exp(−∫₀¹ l²)≤1−exp(−ΓL). Thus ΓT≥M log(1/(1−p)) even if the pulse changes. Equality requires constant rate almost everywhere, incompatible with continuous zero endpoints for positive p. A flat nonzero capture pulse also requires a boundary jump by B. The 596 bound is specific to C. No architecture-independent optimum follows.
