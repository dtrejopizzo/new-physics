# CLOSED · Parallel reads separate transfer from retention

## Record check

[664-1](../phase-664-raw-pointer-calibration/FINAL-MEMO.md) reopens with unknown exchange. We change the measured axes, so this does not prove sufficiency of the old transcript. [Search limits](bibliography/README.md). The continuum extension, converse and moment constants were selected during analysis. [Arithmetic](checks/parallel.py), [receipt](experiments/parallel.txt).

## PEX1 · PROVED · Conditional transfer identity

Use two copies of a one-electron Hilbert space H, with exactly one electron in each register. The bounded flip F on H tensor H is a self-adjoint unitary on the entire space. In the ordered one-per-register sector of the fermionic space it agrees with [CRC1](../phase-659-collision-reset-clock/FINAL-MEMO.md) on basis vectors, hence extends by continuity without an unbounded series assumption. Exchange exp(−iθF) against fresh density σ sends trace-class memory ω to

    (1−a)ω + a tr(ω)σ + i sin θ cos θ [ω,σ],    a=sin²θ.

This follows on matrix units by partial trace and extends by trace-norm continuity. Allow θ to vary arbitrarily conditionally on past and setting, committed independently of current private operations and fresh sample, with a bounded below. The initial memory can be arbitrary conditional on this information.

Choose a self-adjoint involution C whose two eigenspaces are unitarily equivalent. An involution D exchanging them anticommutes with C. Uniformly conjugate memory by I,C,D,iCD privately. The average ρ commutes with C and has tr(Cρ)=0 by pairing terms. Both pointers now read C, with known Lüders strengths λ,ν. Conditional on first ideal sign j the normalized memory is (I+jλC)ρ since the square root commutes with ρ. Each j has probability half. The updated state commutes with C so the commutator term contributes zero to the second mean by cyclicity. With x=tr(Cσ) the exact two-sign law is

    Pr(j,k) = (1+kν(ax+(1−a)λj))/4.

Consequently λ E k = x(λν−E jk). The signal and the calibration coefficient are both linear in the same transfer a. No division by a realized pulse area is required. Unknown sign of exchange is immaterial. The same one-step law holds for a stochastic swap. This statistic alone cannot certify exchange coherence.

## PEX2 · PROVED · Joint drift with electronic noise

Use [RPC2](../phase-664-raw-pointer-calibration/FINAL-MEMO.md) including private polarity and independent blanking with active probability p=.95. Condition on the same committed electronics, possibly correlated with θ. Per port E U=E UW=p l J, E W=l, E W²=m≤2.4 independent of ideal sign J, and U²=1. Ports are conditionally independent given signs. Form

    A=pλ W₁ U₂,     B=p²λν W₁ W₂−U₁ U₂.

Then E A=Gx, E B=G with G=p²λν l₁l₂ a. Signed samples of B may be negative. For checking variance,

    E A²=p²λ² m₁,
    E B²=p⁴λ²ν² m₁m₂+1−2p⁴λ²ν² l₁l₂(1−a),
    E AB=p⁴λ²ν² m₁ l₂ a x.

The last expansion uses E W₁U₁=0 after averaging j. These conditional equalities tolerate arbitrary history dependence under the commitment assumption. They do not separate θ from its periodic aliases.

For the four-rail case choose λ=ν=sin(1.538)>.999 and exchange magnitude within .05 of π/4. Then .45≤a≤.55 by |sin(.1)|≤.1. With slopes above .90 we have G≥g=.328. In each block t of fifteen live Pauli settings hold a physical coordinate vector z fixed, starting at zero. Use H_i=A−z_i B and project z+H/(gt) onto the physical coordinate body. The expected inner product with z−x is at most −g times squared coordinate error by conditioning at each visit. Using both squared norms ≤3, Cauchy–Schwarz and the moments above bounds the summed second moments by

    K=15p²·2.4+3(1+p⁴·2.4²)+6p⁴·2.4·.55.

Projection and expansion give squared coordinate risk L_t≤(1−2/t)L_{t−1}+K/(gt)². Dropping the negative term for t=1 and inducting yields squared HS risk ≤K/(4g²t), below .157 at 833 blocks. This uses 12495 live collisions. The same [661 clock](../phase-661-reversal-clock/FINAL-MEMO.md) fits the new randomization because each product is a single Pauli up to phase. This assumes the same independent generators, output rails and handling budget. No hardware validation follows.

## PEX3 · PROVED · Continuum identification and failure of uniform reconstruction

Let H=L²(I) for a finite nonzero time aperture. Assume access to every balanced involution above and its exchange of eigenspaces. For any unit f split its orthogonal complement into two infinite-dimensional closed summands. Take C₊ and C₋ to act as +I and −I respectively on f, agreeing as +I on the first summand and −I on the second. Then (C₊−C₋)/2 projects onto f. Thus all quadratic forms are determined, and polarization on a countable basis and its normalized real and imaginary pair sums identifies every trace-class density. Each scalar has a consistent estimator by the same recursion on the interval from −1 to 1 with the single-coordinate moment bound. Even adaptive nuisance choices cannot equate distinct states on all these settings because E B≥g. A schedule visiting each countable setting infinitely often gives coordinatewise mean-square consistency.

Uniform HS consistency over all such densities fails. Fix allowed constant controls and take M equiprobable orthogonal pure inputs. Conditional on independent design randomness, an adaptive binary two-pointer tree of depth N has at most 4^N leaves. Any classifier succeeds with probability at most 4^N/M by summing one likelihood per leaf. Nearest-state decoding errors require squared HS loss at least 1/2 since pairwise distance is √2. Letting M grow gives minimax risk at least 1/2 at every finite N. Randomized designs obey the same bound by averaging. This concerns classical records without final memory readout.

## OPEN

Implementing arbitrary mode involutions and a whole-register flip is an idealized nonlocal control assumption on the interval. Derive a calibrated finite-sample rate under explicit spectral concentration and bounded control costs. Neither positive-energy localization nor passive background-only readout follows.
