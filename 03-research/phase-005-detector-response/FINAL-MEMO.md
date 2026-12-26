# Finite response decision

CLOSED · 12 December 2026 · [Phase record](README.md) · [Next dependency](../../05-meta-and-planning/05-GOAL.md)

## Record check

Read [the design and revisions](DESIGN.md), [mathematical search](bibliography/MATH-REVIEW.md), [device survey](bibliography/DEVICE-REVIEW.md) and [routes 005-1 through 005-12](../../05-meta-and-planning/ROUTES-INDEX.md). This question was triggered by a change of admissible controls in 004-9. Both comparison manuscripts remain frozen. The exact priority of the extended results is OPEN.

## Answer

**PROVED DR1–DR3 and DR5–DR8.** In the [specified passive model](CAPTURE.md), with zero internal Hamiltonian, one calibrated pole per complex drive, common fixed phase reference, two orthogonal zero-trace gates, efficiency 4/5 and joint command RMS at most 2, the minimum pole frequency for weak target a is
$$
 f(a)=\sqrt{L_C(a)/(4-2\log5)}/(2\pi T).
$$
[The constructive definition of the minimum](THRESHOLDS.md) gives convergent upper and lower sequences, including the whole infinite-dimensional complement. At exact equality only the weak target is achieved. Strict success needs a strictly faster line. Both claims concern the best receiver under the stated joint RMS bound, with no extra hard command limit.

**NUMERICAL DR10–DR11a.** The evaluated brackets below use a [full-space dual test](CONVERSE.md) and [explicit pulses](PULSES.md) with [cellwise pricing](PRICE.md). Each left endpoint was rounded down and each right endpoint up. The intervals enclose minimum resources. Their width is not statistical uncertainty. The convergent exhaustive sequence has not been run to a tight numerical optimum.

| Target | B threshold | C threshold | Pole threshold at 100 ps | Maximum pole time at threshold |
|---|---:|---:|---:|---:|
| Strictly beat 66.486886168…% | 345.246–541.322 | 134.743–1135.366 | 20.903–60.678 GHz | 2.622–7.614 ps |
| Reach 66.680153702…% | 854.070–988.941 | 333.327–2187.992 | 32.877–84.234 GHz | 1.889–4.841 ps |

**CONDITIONAL DR12–DR13.** At a common 112 GHz setting, the higher-margin pair predicts 66.76230% against 66.49181% on a cheaper admissible pair. The [test plan](ELECTRONIC-TEST.md) includes four unconditional words per label, reference and reset, finite peaks, systematic and sampling tolerances and a correlated-count diagnostic. No laboratory data have been taken. The pole concerns the command-to-coupling response. The step calibration, mode spectrum, charge integration and repetition rate are different quantities. A second pole, nonzero temperature or uncalibrated hardware invalidates an unconditional extrapolation.

## Falsification and next dependency

- **NO-GO DR4.** Neither the ideal score nor the gate derivative price by itself identifies the hardware response. Even two equal-B gates with reflected timing can have different drive costs.
- **PROVED EP1–EP4, using NUMERICAL EP2.** Exact ideal retention fails the endpoint test. The first two sines provide a feasible comparison. A real plane cannot achieve the target. See [endpoint and overlap proofs](ENDPOINT.md).
- **NUMERICAL DR10a.** The 64-sine sweep missed half gain. The 160-sine witnesses survived the [independent principal-value calculation](INDEPENDENT.md). A reversed sea alone failed positivity. The failed curvature test, excessively loose derivative remainder and corrected residual are preserved in [the protocol](DESIGN.md).
- **NO-GO DR14.** The ideal spectral measure, signal strength and efficiency alone fail to predict the priced optimum. At C at most 3800, equal ideal data permit one success above 0.6676 and another below 0.503 when the detector reference stays fixed. The missing information includes how the accessible measurements transform relative to that clock.

The next dependency is an independent position–momentum reconstruction limit. Specify the compressed outcome effects and the feasible processing, its noise and the reference frame before evaluating performance. A predicted rank loss at unchanged abstract compatibility would test whether this same missing information matters. The broad objective remains OPEN.
