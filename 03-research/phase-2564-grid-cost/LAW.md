# Finite-current memory calibration
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LD2563](../phase-2563-loop-dimension/LAW.md), [LC2561](../phase-2561-local-current/LAW.md), [CL2560](../phase-2560-current-loop/LAW.md). Reopen the ideal grid by charging its actual worst displacement.

## GC2564A · CONDITIONAL · Calibration model
Use the full LC2561 quadratic ring, initial filled orbitals −16 through 16, local arcs, and LD2563 known occupied arm and balanced spectator. Allocate 10000 separate independent preparations, one score each with no filtering. Allow total additional conditional mean error .01 from preparation, analysis and imperfect controls beyond the modeled current drive. For the null require this same .01 tolerance relative to fixed unitary powers including inverse implementation error. Assume independent setting-blind erasure with zero score, survival exp(−γD) for total duration D in inverse quadratic-frequency units. This excludes coherent memory outside the counted mediator. The pulse proof controls only drive duration, not preparation or reset time.

## GC2564B · PROVED · Centered power test
Draw a,b independently uniformly from −1,0,1,2. Use elementary areas u=√π/2 on both axes. The model central phase is exp(−2iab u²)=(−i)^(ab). LD2563C still applies since the four consecutive exponents are distinct residues and its projection argument permits negative powers. Thus the null mean including errors is ≤√(3/4)+.01. Use two equal time slots per leg, padding unused slots with drift only, reversing sign for negative powers. Each active slot repeats R cycles of LC2561B with t replaced by u. Free drift is scalar at every slot boundary. No setting-dependent duration can affect the ideal survival.

## GC2564C · PROVED · Finite ladder and storage
With T=512π the duration is D=8RT. Put A²=(3/2)128 u²(3π/2)². LC2561B gives norm error ≤8·33 A²/R. On the ideal current trajectory the maximum squared coherent amplitude is 8u²=2π and length ≤8u. Using LC2561C and the grade tail of CL2560C with depth 32, the additional error is bounded by
     
    E = 16u sqrt((2π)^33 (1+1/33)/32!).

Indeed projection of the ideal solution differs from compressed evolution by the integrated boundary source, and the final vacuum belongs to the projection. This also bounds the spectator superposition by orthogonality of the control branches. A unit-norm observable costs twice the vector error by expanding its expectation difference. Hence the current mean is at least

    1 − γD − .01 − 2E − 16·33 A²/R.

For fixed γ>0 the two R-dependent costs sum to cR+b/R with c=8Tγ and b=16·33 A². The best positive integer R for this bound is one of the positive neighbors of sqrt(b/c), by the derivative sign. This optimizes a sufficient error bound only.

## GC2564D · NUMERICAL · Scale
Take R=100000000 and γ≤1/130000000000000. Then D<1.29·10^12, E<.00042, drive norm error <.009 and mean >.96. Thus [LD2563D](../phase-2563-loop-dimension/LAW.md) applies at .92 with either one-sided error below .00034. Total drive time is 10000D if serialized. This is a separate calibration budget. Carrier frequencies remain those of LC2561. No measured lifetime, thermal robustness or simultaneous science schedule is implied.

## GC2564E · NO-GO · Erasure ceiling
Under this erasure model even perfect dynamics have mean at most exp(−γD). If γD≥.09 then survival ≤1/(1+.09)<.92. Thus the required mean fails for that schedule, irrespective of the current. This does not exclude shorter synthesis. A direct setting-dependent spectator phase would bypass the dimension test completely.

## GC2564F · NUMERICAL · Replay
[Control](checks/control.py) uses π<22/7 and exact rational squares. All risks refer to modeled preparations.
