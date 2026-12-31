# CLOSED · A calibrated output router with coherent cell errors

## Record check

[Design](DESIGN.md), [screen](bibliography/), [memory theorem](../phase-1228-untrusted-memory-readout/FINAL-MEMO.md), [earlier calibration](../phase-775-paid-switch-audit/FINAL-MEMO.md). No advance program information. Use the affine raw reward with ceiling 1/5 and ideal target 3/10. Price the output scrambler, not the complete apparatus. The internal phase encoder, auxiliary randomization, packet model, secrecy and static pentagon interferometer remain trusted.

## PR1229A · PROVED · Finite control model

Assume ten stored fermionic packet modes with number-preserving rail operations and no uncontrolled side channels. Draw a uniform permutation privately. Sort the ten distinct destination indices by alternating adjacent comparator layers beginning with (1,2),(3,4),... and then (2,3),(4,5),... for ten layers total. Compute every cross/bar choice on classical labels before operating on the modes. The [exact check](checks/router.py) sorts all 1024 binary lists. This proves sorting of real labels since thresholding commutes with min and max and would preserve any strict inversion at a separating threshold. There are 45 two-mode cells.

Apply an independent private sign layer to all ten rails before the first layer, between layers and after the last. Discard the sign keys. Thus 11 phase layers and 10 mixer layers are sequential, with 110 independently chosen signs. One implementation chooses a zero pulse with probability 1/2 and equiprobable +π and −π pulses otherwise. Conditional on all switch settings each nonzero pulse has actual angle ±(π+δ) with the same signed magnitude error under polarity reversal, |δ|≤0.01 radians. Errors may be rail dependent but cannot adapt to these fresh random choices. The averaged single-mode channel preserves its occupation blocks and multiplies cross blocks by (1−cos δ)/2. It is a mixture of exact dephasing and identity with identity weight at most δ²/4. This identity holds with a quantum reference. Replacing all layers by exact dephasing thus costs at most e=110(0.01)²/4 in output total variation by coupling the mixture flags. Correlated control noise requires the same conditional mixture guarantee or a separate bound.

For a concrete time scale let each elementary control Hamiltonian be ℏ u(t) G with G a rail number or the exchange generator c_i* c_j+c_j* c_i. On a slot of length L set u(t)=α[1−cos(2πt/L)]/L, zero outside. The area is α, with |u|≤2|α|/L and |u'|≤2π|α|/L². The generators are bounded on the stored modes and disjoint even generators commute. Area π/2 interchanges occupations up to phases; a bar uses zero. For absolute area cap A covering all actual pulses (e.g. π+0.01 for the small-error realization below), amplitude and slew caps U,S in angular units permit

    L ≥ max(2A/U, √(2πA/S)).

An ideal reconfigured router thus occupies 21L per launch and 2100000 L over the full serial audit, excluding loading, readout, resets and classical choice latency. This is a slew model with finite ramps, not an exactly band-limited pulse or evidence of sufficiently long electronic storage.

## PR1229B · PROVED · Calibration of the whole permutation

Assume within each commanded layer independent disjoint passive two-mode unitaries, possibly with arbitrary phases and systematic mixing errors. Their law conditional on the routing command must be identical in calibration and testing, independent of the input, hidden memory and fresh phase choices. Independent stationary calibration shots are required. During tests the same conditional routing law must hold given past history. With exact sign dephasing, each cell becomes a random classical interchange: vacuum and double occupation are fixed, and the two one-particle transmission probabilities agree by two-by-two unitarity. Thus the actual path is a random permutation π' independent of the occupied string. For a quantum input entangled with the detector the initial dephasing produces a classical string with conditional memory operators, and the same random permutation acts without changing that memory. This also proves the reduction under the actual sign mixture conditioned on all its flags choosing dephasing.

On calibration launches prepare ten independent fair occupations at the router input. A trusted comparison counter reads the full physical string and flags any disagreement with the commanded permutation π. Use the same phase distribution and routing settings in both runs. Let f be the actual failure probability including imperfect signs. If π' differs from π, the relative permutation has at most nine cycles and fixes at most half the binary strings (one free bit per cycle). The ideal-dephasing part of the physical mixture therefore contributes at least half its unconditional mismatch mass to f. Consequently the whole physical router differs from the ideal privately signed router on arbitrary inputs by at most

    2f + e

in outcome total variation even after the adversarial memory POVM. Indeed the mass of good-dephasing but wrong permutations is at most 2f, the missing-dephasing mass at most e, and on remaining paths the joint state equals the ideal dephased output for the same command. This coupling retains the permutation key in the trusted analysis. It does not require the detector to be trustworthy in the witness run. The comparison counter and occupation preparation in the calibration run are separate trusted resources.

## PR1229C · PROVED · Finite two-stage test

Use exactly 10000 calibration launches and 90000 test launches. Declare a detection only if at most 15 calibration failures occur and the test mean exceeds 0.241. Include every test launch. Calibration failure means no certification. The source under the null obeys the conditional local convex Gaussian promise of UM1228. For soundness the final detector may share memory and fabricate arbitrary records. For power assume the coherent target and ordinary deletion with triple survival at least 0.94 under the ideal route (independent 98 percent per click suffices), plus f≤0.0003. Use the OP1222 finite gate with ΩT₀=200π.

If f≤0.005, the conditional mean error relative to ideal routing is at most

    0.0005 + 2(2·0.005 + e) = 0.026.

For the gate term, the identical attenuating packet channels commute through the trusted passive unitary and the ideal sign average. On an input entangled with memory, the ideal dephased output is a classical occupation string with subnormalized memory states. Independent residuals implement the same bit kernel on each string by the Heisenberg pullback of diagonal effects tensored with arbitrary memory observables. The union coupling error is therefore still at most 10/40000 before multiplying by the reward range. Compare actual to ideal routing first, so that no gate diagonality is required at the faulty router.

The null mean is at most 0.226, the alternative mean at least 0.256. Both conditional test tails are bounded by exp(−90000·0.015²/2)<0.0001 by the interval-length-two argument of PL1220B. If f>0.005 the calibration failure count has mean μ>50 and variance at most μ, so the chance to pass is at most μ/(μ−15)²≤50/35². Under the power assumption μ≤3 the chance to fail is at most 3/12². Both total error bounds are below 1/20 by addition. See the [receipt](experiments/router.txt). No pilot shots outside these 100000 launches are included for the router itself.

For a nonempty power regime, exact signs and angular mixer errors at most 1/400 radian give f≤45/400² by the union bound on wrong paths using sin² ε≤ε². With sign magnitude errors at most 1/2000 the extra probability is at most 110/(4·2000²), still giving f<0.0003. The looser 0.01 tolerance is a soundness allowance and by itself does not imply power.

## OPEN

Source fabrication, reference readout quality, programmable signed phases, hardware isolation, memory lifetime and stability across calibration and testing are model assumptions. A router that recognizes calibration can pass it and implement a different test channel, outside the stated guarantee. No measured device or claim of achieving the macroscopic frontier follows.
