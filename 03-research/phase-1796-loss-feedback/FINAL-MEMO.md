# CLOSED · Minimax count correction without a timing model
## Record check
[Screen](bibliography/). Reopen [1795](../phase-1795-intrapulse-residue/FINAL-MEMO.md) with arbitrary common loss timing. The fourth-moment power counterexample, feedback duration and nonlinear converse were added during analysis. Priority OPEN.

## LF1796A · PROVED · Timing minimax
Keep the charge orbit, symmetric shifts, independent photons and diagonal residue programs of 1795. Use M=160, d=8, N=1272, η=.01. Replace du in the emitted one-photon space by any probability measure ν on [0,1], identical for both paths, independent of charge and command. Atoms are allowed. The normalized phase columns and survivor trace in 1795 A are unchanged as an argument, so full-reader half distance remains ≤V+δ with δ≤.000065882.

Count emitted photons by path with independent efficiency p, no dark counts and no timing information. For detected difference J apply a rail phase −πcJ/M. The measurement can be represented by splitting each emitted column into detected and missed orthogonal copies with amplitudes √p and √(1−p). Expanding by counts and tracing time gives the same characteristic average as 1795 B with
    X=(π/M) Σ s_i L_i (Z_i−cD_i).
Here s_i are the initial signs, L_i independent Bernoulli(η) emission indicators, D_i independent Bernoulli(p) detection marks, Z_i=1−f(u_i) for independent u_i drawn from ν. All marks are independent of the initial digit sum. This average describes the unconditional corrected rail, without assuming a classical measurement of emission times.

Write m=E Z, A=Nη and B=η²[d(M²−1)/3−N]>0. The first two signed population moments in 1795 imply E X=0 and
    E X² (M/π)² = A(E Z²−2cpm+c²p)+B(m−cp)².
Indeed distinct signed pairs sum to the squared population difference minus N. Since E Z²≤m and the resulting bound is convex in m, the exact supremum is attained by immediate or final loss and equals
    R(c)=p(A+Bp)c²+(A+B) max(0,1−2pc).
For 1/2≤p≤1 the unique minimizer over real linear gains is c=1/(2p). Below the kink the derivative at the kink from the left is A+Bp−2p(A+B)<0 and above it the quadratic increases. Thus R*=A/(4p)+B/4. The equality test on both endpoints rejected an initial gain (A+B)/(2p(A+Bp)) which incorrectly retained a quadratic term in their difference.

For p=1 even arbitrary randomized phase corrections from the two counts cannot lower this worst unwrapped mean square. Both endpoint experiments have identical counts. Their uncorrected errors in M/π units are 0 and J. Averaging their squared residuals for any correction H gives E[(H−J/2)²]+E[J²]/4≥(A+B)/4. This proves minimax optimality only for this loss function and information set.

## LF1796B · NO-GO · The previous honest power is not uniform
Use the uncorrected aligned reader, all emissions at u=0, visibility .9995 exp(−.001), electronic efficiency .999 and independent fair fills. For either sign, E X²=π²(A+B)/M². Since |X|≤πL/M for total emitted L, the real contrast drop is at least
    E X²/2−(π/M)^4 E L⁴/24.
This follows from Taylor's bounded fourth derivative. For binomial L expand its fourth power in falling factorials with coefficients 1,7,6,1 for orders 1 through 4. Each factorial mean counts ordered distinct successes. Multiplying the remaining contrast by the visibility and efficiency gives mean mistakes μ≥299.13 in 100000 trials. The first check with no intrinsic drift did not certify μ>250 with this coarse fourth moment. The allowed endpoint T/T₂=.001 does. Independence gives variance ≤μ, hence rejection probability ≥1−μ/(μ−250)²>.876. This concerns the specified reader and tolerance, not impossibility for all readers. Continuity extends strict failure to sufficiently concentrated continuous profiles.

## LF1796C · CONDITIONAL · Recovering a continuous ideal orbit
Assume isolated source and independent calls as in 1795 C. Give the reader the whole emitted field for soundness. Feedback from counts with independent apparatus is a channel on that input, so [1787 B](../phase-1787-private-visibility/FINAL-MEMO.md) still limits false certification of V>.9938−δ to below .01. The product tilted argument also works for predetermined different profiles by multiplying individual dual bounds. Exclude command-dependent timing, adaptive memory and access to survivors.

For honest use assume calibrated p and a known count-to-phase response. Let waiting plus correction introduce independent extra contrast loss at most h=.0001. Taylor's integral remainder and A give |1−E exp(iX)|≤ε=π²R*/(2M²). The full trace norm rail perturbation is ≤ε+h by the off-diagonal block formula. As in 1795 C, convex interpolation and contractivity then yield one fixed recovery against the ideal joint electronic family with uniform error at most
    1−cos(π/M)(.9938−δ)+ε+h
on the certified visibility region. The target excludes feedback records. The honest error mean is at most 50000[1−.999·.9995·.999·(1−ε)(1−h)] under the same input and electronic efficiency bounds. Apply 1791 C's independent-trial rejection bound.

For a wrapped correction angle β in [−π,π] a charge term H/ℏ=Q₁β(1−cos(2πt/τ))/τ during τ suffices. Its peak and slew are bounded by 2π/τ and 2π²/τ². Under exponential damping the latency plus τ must fit .0001 T₂ as a sufficient condition. This additional calibrated actuator is a resource. No unconditional claim of feasible latency or leakage-free control follows. A final equatorial measurement can instead use a count-dependent analysis axis for sign testing, which alone does not implement coherent recovery.

## LF1796D · NUMERICAL · Fixed photon budget
[Replay](checks/local.py) uses rational arithmetic, 3.14<π<22/7, exp(−.001)≤1000/1001, quadratic cosine lower bound and a positive exponential partial sum for the rejection bound. At p=.8 the gain is 5/8, uniform certified error ≤.007647559 and honest rejection ≤.000035766. At perfect collection the error bound is .007494187. [Output](experiments/local.txt) also records the uncorrected control. Next test whether direct time-binned electronic readout can avoid the fast actuator while retaining continuous information relative to matched measurements. No hardware advantage or universal ceiling is certified.
