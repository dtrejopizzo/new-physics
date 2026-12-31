# CLOSED · A reference changes the low-energy aperture law

## Record check

[1020](../phase-1020-interleaved-route-test/FINAL-MEMO.md) routes 1020-1 and 1020-2 reopen with a specified conditional input channel. [642](../phase-642-gapless-window-leakage/FINAL-MEMO.md) GWL1 treated the empty port alone. [643](../phase-643-filled-sea-diameter/FINAL-MEMO.md) treats a different filled representation. [Design](DESIGN.md), [search](bibliography/), [exact checks](checks/energy.py), [receipt](experiments/energy.txt). Numerical points chosen after analysis. Priority and independent review pending.

## MAA1 · PROVED · A uniform bound with quantum memory

Use the single positive-frequency chiral port of GWL1 in empty vacuum with dimensionless energy e=ET/ℏ. On n particles the Hamiltonian in these units multiplies by the sum of x_j=ω_j T on its maximal square-integrable domain, with square-summable graph norms across sectors. Use the associated positive form for energy. Fourier embed by zero extension with the empty negative-frequency modes, keep a unit time interval and discard the exterior. Give the observer an additional arbitrary quantum register R with normal states, using the ordered Fock factorization for fermionic memory. Each hypothesis has port mean energy ≤e and the same marginal on R. Allow arbitrary correlations, with the physical examples conserving total number. Energy of stored modes is not counted in the incoming budget. Let D_R(e) denote the supremal joint trace distance (half trace norm), allowing any register size. Upper bounds include unrestricted joint effects. The lower construction uses only number-conserving effects.

For every a>0 put

    P(e,a)=(e+a)[log((1+a)/a)+2]/(2π)+e(1+1/(48π)).

Then D_R(e)≤min(1,2√P+2P). Indeed the GWL1 mean count proof depends only on the one-body contraction and the energy. It applies to the reduced port even for indefinite number and arbitrary entanglement: the constant time mode contributes the first term by weighted Cauchy–Schwarz, and its orthogonal complement the second by the low-band Hilbert–Schmidt estimate and high-band contraction. Probability p of at least one local count is therefore ≤P.

Split each joint output into vacuum and nonvacuum blocks A,X; X*,B. Positivity gives ‖X‖₁≤√((1−p)p) by factoring through the two block rows of the state square root and Hilbert–Schmidt Cauchy–Schwarz. The common marginal τ on R satisfies τ−A=Tr_field B≥0 of trace p. Thus its distance to vacuum tensor τ is ≤p+√p by block triangle inequality. Compare both hypotheses to that same state. No factor involving the size of R is used. If both outputs commute with local number then X vanishes and the bound improves to 2P. A common marginal alone does not imply that symmetry.

## MAA2 · PROVED · Sharp leading law with a single shared electron

Write L=log(1/e), L≥10. With q=(1−e)/L and one stored mode r take the total-charge-one pure states

    √(1−q) |r〉 ± |f〉,       f(x)=√(e/L) indicator(e ≤ x ≤ 1)/x.

The travelling component has squared norm q and energy e by integration. Both marginal states, including the entire travelling field before gating, agree between hypotheses. The relative sign can be encoded by a number-preserving phase flip. Write W for restriction of the Fourier amplitude to the window. After tracing out the exterior the difference has only off-diagonal blocks between r and Wf. Its distance is exactly 2√(1−q) ‖Wf‖, attained by resolving symmetric and antisymmetric combinations of r and the normalized captured packet. The scalar product with the constant time mode has squared magnitude at least e(L−1/24)/(2π), since integrating (1−sinc(x/2))/x from e to one costs ≤1/48 and squaring (L−1/48)/√L gives at least L−1/24. Thus

    D_R(e) ≥ 2√[e(1−1/L)(L−1/24)/(2π)].

With a=e/L in MAA1 this proves D_R(e)=2√(eL/(2π)) [1+O(log L/L)]. The gate is fixed throughout the limit. A single charged memory mode attains the leading constant. GWL1 gives the smaller unassisted number-invariant diameter e[L+log L+O(1)]/(2π). This is an operational distinction between access algebras for the same channel.

For the subclass with exactly one electron shared between port and storage the sharper law is

    D_one(e)² = (2e/π)[L+O(1)].

To see this let q be the incident probability of a travelling electron, fixed by the common storage marginal. The one-body density has trace q, hence norm ≤q. In the GWL1 constant-mode argument the extracted vector γg/√〈g,γg〉 has norm squared ≤q by γ²≤qγ. Choose a=e. The constant term is bounded by e(1+q)[L+log(1+e)+2]/(2π). Keep the previous O(e) bound for the orthogonal modes. Call the resulting count bound P_q. The off-diagonal block only connects the stored electron sector to the locally captured electron since the lost branch has exterior charge one. Its trace norm is at most √((1−q)P_q). Therefore distance is ≤2√((1−q)P_q)+2P_q. Multiplication by (1−q) cancels any leading increase since (1−q)(1+q)≤1. On squaring the remaining cross term O((eL)^(3/2)) is o(e). The explicit lower bound matches. The general many-particle remainder is not settled by this refinement.

## MAA3 · CONDITIONAL · Calibration consequence and counterexamples

Require at every history and committed route of IRT1 that live and matching control branches have identical prior memory marginal, with all other distinguishing cues passing through the specified port at conditional energy ≤0.00016 ℏ/T each. Permit common downstream processing, including joint processing with storage. At a=e/10, P<0.024² by the linked receipt. Hence D_N<0.05 by MAA1 and restriction or common-channel contraction. This supplies the balanced alarm hypothesis in IRT2 without assuming independent fresh memory. It does not establish the alarm rates needed for target power, control of bypasses, or physical manufacture of the required source.

At e=0.0015 the unassisted number-invariant diameter is below 0.005 by the same count estimate (vacuum coherences vanish and the vacuum scalar gives the maximum of the two nonvacuum probabilities). Yet the charge-one construction has joint distance above 0.068. Its lower-bound integration works already at L>6, without the asymptotic restriction. Thus checking only the port fails the required joint guarantee. This breaks the worst-case concealment condition, not necessarily the performance of a particular alarm.

A mean across histories cannot substitute for a conditional budget: use that latter preparation on a publicly stored branch of probability 1/10 and vacuum otherwise. The mean is 0.00015, while the conditional threshold fails on the stored branch. Without a common memory marginal the two labels can be stored orthogonally even at zero incident energy. Conversely a common marginal is enforced by any trace-preserving encoding acting only on a pre-existing travelling subsystem, provided conditioning does not select a label-dependent subensemble.

## OPEN · Next dependency

The bound is for empty-vacuum positive-frequency input. Determine the corresponding memory-assisted bound for the local filled sea with charge-neutral excitations. No direct reduction of a filled-sea local algebra to a vacuum/nonvacuum register was assumed. No claim of a universal uncertainty law or experimental validation follows.
