# Detailed balance on the local permutation router
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LE](../phase-2413-local-equalization/LAW.md), [GC](../phase-2412-grouped-capture/LAW.md). Schedule breakpoints, heat bounds and reset time are design choices after fixing the comparison. Heat here means net energy in the specified jump ledger.

## TH2414A · CONDITIONAL · Reservoir contract
On every disjoint directed source-destination edge of LE add the reverse jump. Use the same total rate r(t) as LE (unit ramps to three with twelve-unit plateau), exposure u=∫r dt from zero to 39, and dimensionless gap A=(E_source−E_destination)/(k_B Θ)≥0 at bath temperature Θ>0. Split the rate into r h and r(1−h), h=1/(1+exp(−A)). The corresponding flux ratio of rate constants is exp(A). Count +A for forward jumps and −A for reverse jumps in units of k_B Θ. This is local detailed balance for the layer label; no claim of a global thermal generator for the motional continuum. Common layer energies and matched spatial modes ensure diagonal evolution closes for uniform coupling. Keep LE's independent seeds and downstream flag kernel. No trajectories are read out.

## TH2414B · PROVED · Exact edge accounting
Starting on the source, destination probability x solves x'=h−x in exposure time, x(0)=0, by summing the two population fluxes. All edges have identical rates, so the result holds for superposed inputs on the source layer as well. Conditional on ending on the destination, the intended permutation has acted on the population law because a reverse jump returns to the same source. With y=1−x,
    y(u)=exp(−u)+∫₀ᵘ exp(v−u)/(1+exp(A(v))) dv,
    Q=∫₀³⁹ A x' du.
Q is the expected signed heat. Reverse events are not failures unless they leave the final layer wrong. Starting instead with destination population x₀ adds x₀ exp(−u) to x and subtracts x₀∫A exp(−u)du from Q, hence the source-start upper bound remains valid after previous routing faults. For a trajectory with nondecreasing A, net edge heat is A_end times the final destination indicator minus the integral of that indicator against dA (initial gap zero). Its magnitude is at most the peak gap. Returning to zero gap with jumps disconnected costs time but no jump heat. In the ideal two-level sector with source energy A, destination zero and degenerate endpoints, mean cycle work on that label equals Q by integration by parts. This excludes the controls and resets of all other hardware.

## TH2414C · PROVED · One finite schedule
Choose A=.4u through u=9, then A=3.6+2(u−9), capped at 34. The exposure integral gives
    y(39) ≤ exp(−39)[1+(exp(5.4)−1)/.6+exp(5.4)] + exp(−34) < 10⁻¹⁴.
Here the second ramp contribution is bounded by integrating the decreasing exponential to infinity. Gap slew is at most six in physical model time. Disconnect after 14 units and ramp the gap to zero over nine more; the per-step time is 23. The total rate remains bounded by three, but each split rate may have slope up to 3+9·2/4=7.5, a separate control assumption.

For monotone A, y decreases. Write Q=∫ A dh + ∫ A d(x−h). The first term is at most ln 2 by integrating A exp(A)/(1+exp(A))² from zero to infinity. Since x−h=−x', the endpoint term from integration by parts is nonpositive. Thus
    Q ≤ ln 2 + ∫ x' dA ≤ ln 2 + .4 + 1.6 y(9)
      ≤ ln 2 + .4 + 1.6[exp(−9)+exp(−3.6)/.6] < 1.17.
The bound charges the net flux, not a peak energy for every attempted jump.

## TH2414D · PROVED · Lower bounds at the same edge target
Let ε=10⁻¹⁴. Constant A requires A>32 since y(39)≥1/(1+exp(A)). Hence Q>32(1−ε)>31.99. For any nonnegative gap schedule with the same exposure and source start, x cannot fall below 1/2 after reaching it and moves upward below 1/2. On x≥1/2, A=logit(h), and the derivative of logit is at least four. Therefore A x'≥logit(x)x'+4(x')² even on descending segments. The integrated first term is at least ln 2−H(ε), with H the binary entropy in nats, by its primitive −H. Before reaching .5 and after first reaching .9, the required exposures are at least ln 2 and ln(.1/ε), respectively, since x'≤1−x. Cauchy on the intervening segment adds at least
    4(.9−.5)²/[39−ln 2−ln(.1/ε)].
Together these exceed .768. This is a lower bound for the specified Markov edge, not a universal cost of transporting information. A reversible unitary swap does not obey the logistic equation.

## TH2414E · PROVED · Trial and aperture budget
Over 4098 station-steps the ideal uniform first-failure union bound becomes 4098ε. Expected jump heat per trial is at most 4098·1.17 in thermal units. Extend LE's downstream plateau to [T−20,T+47131+20] with unit shoulders, support length 47173; T=28802. The last pointer write ends at 75933, and nearest-neighbor logic ends at 77981 before seed distribution and reset. Mean displacement from the flight clock is below five and variance below 1.01 up to the last write, so LE's outside norm bound a₀=2exp(−55) still holds. The rate sum remains r. Applying LE's trace residual separately to both directions gives the same trial variation bound against uniform physical transport
    v=a₀[6·2049·39+2(3T+π)].
The sign of the gap changes only between disconnected stages. Under the assumed layer energies no additional longitudinal force is introduced. At any time the trace norm difference is at most 2v by the integrated comparison. The signed heat-rate observable for one station has norm ≤34r; replacing its mask square by identity on the ideal state costs at most 34r a₀. Thus the compact jump heat upper bound adds at most 4098·39·34(2v+a₀), giving less than 4795 thermal units per trial overall. No motional heat, seed erasure, reservoir preparation, spatial switching or pointer reset cost is included.

The full N=15000 trial squared disk risk is bounded by .019824+4N(v+4098ε)<.020. This uses the same five-bit registers, 30000 injected electrons and spatial-mean efficiency floor as LE. It does not establish a throughput or total power advantage.

## TH2414F · NO-GO · Dwell time alone
If the gap never exceeds 32, B implies y(u)≥1/(1+exp(32))>ε even for unlimited exposure. The peak requirement survives arbitrary waiting within this two-state model. The edge target is sufficient for the risk proof; its necessity for the underlying estimation task is open.

## TH2414G · NUMERICAL · Scope
[Controls](checks/control.py) verify exponential enclosures, lower bounds, physical clock and risk margins. No independent priority or hardware certification.
