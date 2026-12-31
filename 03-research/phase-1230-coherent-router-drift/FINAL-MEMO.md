# CLOSED · Two endpoint sign layers and a drifting passive router

## Record check

[Design](DESIGN.md), [screen](bibliography/), [stationary protocol](../phase-1229-paid-private-router/FINAL-MEMO.md), [ideal adversarial detector](../phase-1228-untrusted-memory-readout/FINAL-MEMO.md). Same trusted ten-port experiment, affine report, no advance information. Replace the intermediate sign layers by a bound on coherent scattering across the whole path. This is a passive number-preserving router model with no inaccessible ports, no interactions in the router and no release of private commands to the final detector. Source and detector may still share memory.

## CR1230A · PROVED · Dimension-independent random occupation certificate

Let U be the actual one-particle unitary after relabeling by the inverse desired permutation in any finite dimension. Place independent perfect sign dephasing before and after the router. On an input occupied subset C the failure probability of the intended string is

    f(C)=1−|det U[C,C]|².

Indeed the amplitude is the exterior minor. Put L(C)=Σ_{j in C,i outside C}|U_ij|². With λ the eigenvalues of the leakage block U[Cᶜ,C]* U[Cᶜ,C] we have 0≤λ≤1, Σλ=L and f=1−Π(1−λ). Hence

    1−exp(−L(C)) ≤ f(C) ≤ min(1,L(C)).

Write W for the sum of all off-diagonal squared entries. Unitarity gives L(C)=L(Cᶜ) by subtracting the internal squared mass from |C| using columns and rows. Thus M=max L≤W/2. Independent fair input occupations have E L=W/4≥M/2. For M>0 concavity on [0,M] gives E f≥(1−exp(−M))/2. Since min(1,M)/(1−exp(−M)) is maximized at one,

    max_C f(C) ≤ [2/(1−exp(−1))] E f < (16/5) E f

when E f>0, with zero error when M=0. This ratio bound covers highly correlated coherent errors and makes no perturbative expansion. Average the non-strict inequality over commanded permutations and any independent router noise. For arbitrary input entangled with a detector memory, the first sign average produces a classical string with conditional memory operators. The last average leaves the stochastic exterior-minor channel. Coupling the unchanged strings to the ideal commanded path bounds total variation after every final measurement by the same worst-string failure. This remains valid with the private command retained by the trusted scorer. A random occupation pilot uses no coherence and a reference occupation readout, so endpoint diagonal phases cannot change its failure probability.

## CR1230B · PROVED · Random trial types and a paid finite test

Use ten mixing layers as in PR1229A with only initial and final sign layers. The ideal sequence has 12 slots of length L under that phase's amplitude and slew assumptions, with 20 phase commands. At the same L this reduces router time from 21L to 12L. Use the symmetric polarity error model with |δ|≤0.01, independent of the router conditional on command and prior history. Endpoint sign residual mass is at most 20(0.01)²/4. Include the finite gate mean error 1/2000. The resulting additive reward allowance is c=0.0015 before the path mismatch term.

For each of N=100000 launches, conditional on previous history, the router's command-dependent noise law must apply identically to test and pilot inputs, independently of their states and any detector side information. It may change arbitrarily with previous history. Draw the trial type privately with pilot probability 1/10. Use the same fresh independent uniform command law on both types. A pilot uses independent fair occupations with a trusted comparison counter. A test uses the ordinary experiment, with its potentially adversarial final POVM. Let f_i be the predictable pilot failure probability averaged over commands. Let B_i indicate a pilot failure, zero on tests. Let R_i be the test reward, zero on pilots. This spends exactly N total launches with random allocation of mean 10000 pilots. Do not stop or replace trials.

Declare certification only if Σ B_i≤14 and Σ R_i/N>0.22. For the conditional local Gaussian null,

    E_{i−1} R_i ≤ 0.9 (0.2+c+6.4 f_i).

For the ideal target under honest deletion with predictable ideal triple survival q_i,

    E_{i−1} R_i ≥ 0.9 (0.3 q_i−c−6.4 f_i).

These follow from CR1230A and the reward range two. The null permits arbitrary final POVMs as in UM1228C. The alternative assumes undistorted coherent target preparation and ordinary response for the ideal route. Require predictable averages of q_i at least 0.88 and f_i at most 0.0005 almost surely for power only. Common independent efficiency 0.96 suffices for the survival floor.

If the realized predictable average of f_i is at most 0.0035 then the null average drift is at most 0.20151. Under the alternative the lower drift is 0.23337. In either case the relevant event forces a martingale deviation greater than 0.012. Its probability is below exp(−N·0.012²/2) by the bounded range proof of PL1220B. This bounds the intersection with the drift condition directly; no conditioning on a future event is needed.

For pilots, E_{i−1}B_i=f_i/10. For any real t the exponential of tΣ B_i−(exp(t)−1)Σ f_i/10 has expectation at most one by iteration and 1+x≤exp(x). At t=−log 2 the chance of passing with predictable average above 0.0035 is bounded by exp(14 log 2−35/2). At t=1 the chance of failing under the power floor is bounded by exp(5(exp(1)−1)−15). Each of the three tail bounds is below exp(−6)<1/300. Thus each directional error is below 1/150 by addition. See the [rational check](checks/drift.py) and [receipt](experiments/drift.txt).

## CR1230C · PROVED · Control scale and a boundary

For a sufficient power example implement the intended cell interchanges as phase-decorated swaps, since endpoint measurements ignore such phases. Assume each commanded cell angle differs by at most ε from its intended zero or π/2, with fixed coupling axis and no other error. Each cell contributes at most 2ε² squared Frobenius error by its two eigenphases. Telescope the ten unitaries and apply Cauchy–Schwarz over layers, using disjoint cells within each layer. The squared Frobenius distance to the phase-decorated permutation is at most 10·90ε² for 45 cells. Thus W is at most this value and f_i≤W/4 by the cut bound. Taking ε=1/700 radian suffices. This is a model tolerance, not a measured device specification.

Trial-type isolation remains essential. A controller told the type could perform the correct permutation on every pilot and a different permutation on each test. Then measured pilot failure is zero even with unit worst-string mismatch on tests. This invalidates the calibration inference, without asserting a specific score spoof. Thermal coupling to outside modes, comparator infidelity, source errors, switching lifetime and physical isolation remain OPEN.
