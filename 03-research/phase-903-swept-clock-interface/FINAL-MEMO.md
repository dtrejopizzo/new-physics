# CLOSED · Two sweeps without distributed cat states

## Record check

[902](../phase-902-local-pointer-erasure/FINAL-MEMO.md) LPER1–2 leave input placement and sink erasure open. Keep [901](../phase-901-homogeneous-clock-learning/FINAL-MEMO.md) HCLK1–4 and [900](../phase-900-single-chain-clock/FINAL-MEMO.md) SCCL3. [Search](bibliography/), [check](checks/sweep.py), [receipt](experiments/sweep.txt). Timing example selected after design.

## SWCI1 · PROVED · Input delivery

Use the L=13041 site path with one occupied memory site. At each site give the occupation a blank internal state, mutually orthogonal incoming and outgoing labels and an abort label space. One mobile register starts at the left endpoint per available trial. Its payload space can contain a blank, two token labels of charges 0 and 1/4, four input rail labels of charges 0 through 3, four loading output labels of charge zero and four reading labels for each sink charge 1 and 2. These 19 states include distinct blank and occupied zero-charge labels. Empty transport slots are initialized to blank. Charges here are additional to the fixed site charge. A stationary carrier independent of payload is immaterial. Take the incoming token or rail supplied at the endpoint, without measuring its label.

On a forward sweep exchange the mobile payload with the internal register only where the memory is occupied. Each controlled exchange is a unitary commuting with total charge and memory position. Adjacent transport swaps move the payload on a fixed schedule independent of its contents. For arbitrary input coefficients c_xj the action on the occupied sector is

    sum c_xj |x,blank〉 |j〉bus → sum c_xj |x,j〉 |blank〉bus.

All other transport slots are blank. This follows term by term since exactly one exchange is enabled. It holds with reference systems by linearity. Run in the common free interaction picture with identical label energies in transit and at a site. Then the elapsed free phase is independent of the drop-off point. Uncompensated site-dependent detunings are not included.

## SWCI2 · PROVED · One return sweep for guard, sink and pointer

At a globally fixed time apply the HCLK1 or SCCL2 flagged pulse from the occupied incoming subspace to the output subspace, with its sink label included in the output internal charge. The generator is zero on unsafe guard inputs. It acts on the one-excitation graph, with hops of at most eight sites, not an arbitrary long-range routing isometry. This assumes the bounded-range hopping layer itself is available. At the end the occupied site may have changed. On the reverse sweep use the same controlled exchanges. For success amplitudes the action is

    sum d_yb |y,out_b〉 |blank〉bus → sum d_yb |y,blank〉 |out_b〉bus.

Unused internal labels revert to blank. The outgoing label carries the fixed sink charge as well as the port. The endpoint measures the label, so histories with the same label have no location tag. Outside the guard, or if the pulse failed to leave the input flag, the original input type returns instead. Treat this entire orthogonal subspace as abort, use uniform fallback and stop. The guard can thus be delayed until the return. To see equivalence, the live transfer acts only on safe inputs and its range is orthogonal to all failed input flags. Position dephasing is diagonal and preserves this block structure. Projecting onto success annihilates all terms involving an unsafe input. Aborted branches have zero future mean regardless of their residual state. No separate guard cat is needed.

In particular this constructs the required controlled instrument on the live sector, not merely the port probabilities. It uses no pre-shared entangled meters. It does require coherent, lossless path transport, blank slots and reversible local control. Stopping the outward transport at its first exchange and recording that time could disclose x and invalidate the proof.

## SWCI3 · PROVED · Latency and control strength

Let t_s bound a local controlled exchange, t_h a nearest-neighbor transport swap and t_o all other idle time including the source, endpoint processing, synchronization and preparation of blanks. A sufficient idle allowance per attempted trial is

    W = 2L t_s + 2(L−1)t_h + t_o.

The return ends at the same controller that chooses the next sink from the availability history. A direct path implementation uses L transport registers with only one logical payload, in addition to site flags. Each swap U, controlled or not, is a Hermitian involution. The projector (I−U)/2 driven through area π implements U exactly, including phases. Two consecutive SLCG1 envelopes of area π/2 suffice in time 2T at the same local norm and slew caps, with zero endpoints. Thus t_s=t_h=2T is one implementable transfer-model budget. The pulse schedule alone costs 104324 T. It does not include the nonzero material cost of ancillary initialization or a decomposition of the range-eight layer into nearest-neighbor gates.

For the separate delivery task with a fixed occupied far endpoint, two orthogonal input labels at the left must give distinct reduced states at the far end before mixing. Fewer than L−1 nearest-neighbor rounds are impossible by the backward causal cone, even with pre-shared entanglement. The reverse task with a newly supplied unknown far-end pointer obeys the same bound. These are stage-specific latency bounds, not a theorem against fused processing or a pre-distributed source.

## SWCI4 · CONDITIONAL · Lifetime accounting

Assume the memory noise generator of SLCG2 acts on position charge alone. All forward and reverse exchanges commute with that charge, so diffusion can be moved to the adjacent idle boundaries exactly. Take the same bound W for every trial. SCCL3's loading idle bound applies to the sum of pre- and post-transfer times since the binomial moment bound holds on both sides. For reading, only the unit difference contributes to a later score and the current probability is unchanged by post-transfer position dephasing. Thus HCLK4 holds with idle multiplier b=W/T. In its notation a sufficient score bound is

    L_score − [1800·211+16·97001/2 + b(3000·196+97001/2)] T/T₂,

where L_score is HCLK3's noiseless lower bound. Use t_o≤T only as a benchmark. With b=104325 the [check](checks/sweep.py) gives a mean above 0.48 at T₂≥3·10¹² T. This is a sufficient and very demanding ratio. The previous 8·10⁷ T guarantee cannot simply be imported when routing consumes these slots. No necessity or feasibility follows.

## OPEN

Quantify transport loss and branch dispersion or reduce sequential latency with parallel resources. The empty-band source, shared timing, position-only dephasing, ideal ancillary transport and bounded hopping layer remain assumptions. Priority and all four gates are open.
