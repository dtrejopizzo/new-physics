# Selective deletion without recalibration
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1932](../phase-1932-noisy-window/LAW.md), [1931](../phase-1931-sparse-aperture/LAW.md), [1930](../phase-1930-finite-window-gain/LAW.md). Reopen 1932-2. Keep all its assumptions and notation except that every nominal click after imperfect capture survives with its own unknown probability in [4/5,1]. Erased clicks are misses. The contamination branch remains arbitrary. No postselection.

## SL1933A · PROVED · Resolvent estimate
For λ=‖ρ‖ in [l,b], b positive, FW1930C lower bounds reward by the expectation in ρ of I−b(b+τ)⁻¹. For a click τ=A+tU with A=(1−t)σ, U a unit rank projector. Write L=(I+A/b)⁻¹. The increment over A equals

    t LUL/(b+t Tr UL) ≥ c LUL,    c=t/(b+t),

by multiplying the rank-one inverse formula through by b+τ. For u=1/100,

    LUL ≥ (1−u)U − (I−L)²/u ≥ (1−u)U − A²/(ub²)

by Young's inequality on Uv and U(I−L)v and scalar calculus. For spurious results discard the entire positive increment. For misses use A=σ with no increment. In every case the baseline contributes at least Tr ρ(A/b−A²/b²). Since M≤I and Tr M≥S/a with a=1.03, Tr ρσ²≤a²p/S².

## SL1933B · PROVED · Uniform guarantee
Set e=1/25, h=1/50, k=(4/5)c(1−u)S/(S+1). Smaller replacement probabilities can be padded to h by mixing in clean outcomes. The retained click mass is at most p′ while the positive overlap sum is at least 4/5 of J′. Thus by NW1932A scaled mean reward is at least

    p/b − C(p) − htp/b + (1−h)[k(pp′+Tr BB′)−tpp′/b],
    C(p)=a²p/(Sb²) [1+(p+e)(1−t)²c/u].

Here the Young penalty applies only to retained clean clicks, of total probability ≤p+e. The negative part of B′−B has trace ≤(e+p−p′)/2 by Jordan decomposition. Hence Tr BB′≥(p+l−1)₊²−p(e+p−p′)/2 by NW1932B. After substitution the coefficient of p′ inside brackets is p(3k/2−t/b)≤0 on the checked intervals. Taking p′=p+e therefore bounds the bracket below by

    (k−t/b)p(p+e)+k(p+l−1)₊².

This couples the loss of overlap to the mass error. Charging both worst errors independently wastes slack. The resulting bound increases in p since C′≤0.01 and (1−t−t(2+e))/b>0.01. At p=4999/10000 the scaled reward exceeds 0.5116 throughout. Consequently worst expected trace distance improves on the best constant estimate by more than 0.5116/S−1/D > 1.3·10⁻⁷. This is a sufficient guarantee for the same continuum class and one-copy decoder.

## SL1933C · NO-GO · Average-only inference
An average survival floor does not imply the positive overlap comparison used above. For an arbitrary two-label record give a useful projector overlap one on a label of mass 1/5 and zero on the rest (orthogonal projectors and a pure input suffice, with effects I/5 and 4I/5). Delete just the useful label. Survival is 80% and retained overlap is zero. This refutes the general comparison only. The specific aperture risk under average loss remains open.

## SL1933D · NUMERICAL
[Control](checks/control.py), [output](experiments/control.txt). Exact rational endpoints cover [0,1]. Post-design refinements after inspecting bounds included charging the square penalty only on clean clicks and refining the spectral partition. The attempted 0.5117 certificate failed at the final interval (lower estimate between 0.511666 and 0.511667). No optimality follows.
