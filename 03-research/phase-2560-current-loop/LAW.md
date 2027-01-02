# Boundary-sensitive current commutator on the same phase record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2559](../phase-2559-smooth-current/LAW.md), [1789](../phase-1789-current-echo/FINAL-MEMO.md), [2550](../phase-2550-shared-bell-record/LAW.md), [2555](../phase-2555-direct-control/LAW.md). Use the current after decoding. This is a different experiment from the independent pre-capture rings of 2559. Do not combine their success bounds.

## CL2560A · CONDITIONAL · Three representations
Prepare the DC2555 decoded path with marked occupation J and an independent balanced spectator with marked occupation r. Each has one electron on ideal events. Use a fresh mediator ring. On a bilateral momentum ladder let S|j>=|j+1>. Define Q and P by second quantizing S+S* and i(S−S*) respectively. Compare (i) N consecutive filled orbitals on the bilateral ladder, (ii) the infinite wedge filled through zero, normal ordering the currents, and (iii) the unilateral ladder j≥0 with S the unilateral shift and the lowest N orbitals occupied. On fixed finite particle sectors the operators are bounded everywhere with norm ≤2N. Free dispersion is linear in the ladder index with positive spacing on its maximal diagonal domain, bounded below in (iii). In (ii) use the charge-zero oscillator realization of CE1789A. Q=b+b* and P=i(b*−b) are self-adjoint quadratures, with P the quarter-rotation of Q on its rotated domain. These currents preserve charge.

Assume exact integrated controls in the free interaction picture, one at a time, with no direct path-spectator interaction, common pre-setting processing and independent later analyzers as in SB2550. Four bounded-area pulses suffice. The unilateral shift is a projected translation, not multiplication by a phase on the full position Hilbert space. Realizing that projection is a substantive assumption.

## CL2560B · PROVED · Loop and null
Set t=√(π/2) and apply in operator product notation (rightmost first)
    exp(i t J Q) exp(i t r P) exp(−i t J Q) exp(−i t r P).
In (i) S is unitary, so Q and P commute and the product is identity for every filling. In (ii) use the oscillator position representation Q=√2 x, P=−i√2 d/dx with multiplication and Sobolev domains respectively. Multiplication and translation give the phase exp(−2i t² J r)= (−1)^(Jr) on every joint occupation branch, without a formal unbounded commutator expansion. Thus the ring returns exactly and the two controls undergo controlled Z. In (iii) the commutator is 2i n₀ by S*S−SS*=|0><0|. Its expectation alone would not prove the same loop.

## CL2560C · PROVED · Finite bottom error
Embed (iii) into (ii) by shifting the N occupied levels to 1−N,...,0 and adjoining filled levels below. Its range projection R fixes all levels ≤−N occupied. In the partition coordinates of CE1789A this is length ≤N. On finite determinants compressing Q,P by R removes precisely the hop through the lower wall. Internal frozen hops vanish by exclusion. Thus the compressed operators on the range are the bounded finite-particle generators by density. Every grade ≤N lies in R.

For fixed control bits the infinite evolution from the sea vacuum traces a rectangle in coherent amplitude, with maximal squared modulus 2t²=π. This follows by displacement of b by the two perpendicular increments of magnitude t, or by translation and multiplication. The normalized eigenvector of b with amplitude α has coefficients exp(−|α|²/2) α^k/√(k!) by the annihilation recursion. Its grade k is the first oscillator occupation k, all other oscillators vacant. Let ψ be this evolving vector. On grade k the current norm is at most 2√(k+1) since first occupation is at most k. More precisely for any vector ξ in the grade form domain,
    ||Qξ||, ||Pξ|| ≤ 2 ||(grade+1)^(1/2) ξ||
by the triangle inequality. R commutes with grade. For either current A it follows that
    ||R A (1−R)ψ||² ≤ 4 Σ_{k≥N+1}(k+1) Pr(Poisson(π) = k)
    ≤ 4 π^(N+1)/N! · (1+1/(N+1)).
Here the tail increases with the mean by independent Poisson addition; use k+1≤k(1+1/(N+1)) and the factorial moment bound on Pr(Poisson(π)≥N).

A sharper estimate removes the last factor: only the grade-lowering component can enter R from its complement. Indeed a raising hop adds a box to a partition and cannot decrease its length. Hence the norm squared is at most Σ_{k≥N+1} k Pr(Poisson(π)=k) ≤ π^(N+1)/N! by orthogonality of output grades. The derivative of Rψ differs from the finite equation by precisely this omitted term times the instantaneous scalar control. Integrating against the finite unitary costs total absolute area ≤4t. The final infinite vector lies in R. The squared norm error is therefore ≤16t² π^(N+1)/N!, bounded conservatively by 100 π^(N+1)/N!. Orthogonality of the control branches extends the same norm bound to arbitrary inputs with references. At N≥32 this is below 10^−14 by the check and decreasing ratio. Thus trace distance after discarding the ring is below 10^−7 per use. No cutoff in oscillator occupation was used to compute the loop.

## CL2560D · NUMERICAL · Same events for two purposes
Apply spectator Hadamard after the loop. In (ii) the isometry is |j> to |jj> with no dephasing. Use DC2555 preselection, CP2554 collective checks without the extra bank, and SB2550 alignment on the phase-bearing events. Use independent .97 survival on each final arm, alignment radius .20 and Bell threshold .545 as in CP2554. In (iii) charge an additional 4·10^−7 directional bias for the projected scores by C. The [certificate](experiments/control.txt) for 100000 bundles gives combined failure ≤.008247 for both Bell rejections and (.11,.11) reconstruction, with familywise false rejection ≤.021003 under local models. Use up to 22000 balanced spectator electrons, 22000 fresh rings and 88000 current pulses beyond DC2555 preselection. No meter of the outgoing ring is needed.

In (i) identity leaves a product across the stations. More generally replacing the currents by any shared exogenous classical trajectory acting by local phases gives a mixture of product states, even if the four phase samples differ. With independent settings and no communication after settings the SB2550 local bound applies. Thus the test separates the specified models without assuming constant classical phases. It does not distinguish (ii) from a sufficiently deep (iii).

## CL2560E · NO-GO · Attribution and information
A direct controlled phase of π exactly reproduces the (ii) endpoint. So would a hidden entangling connection programmed before the settings. Neither the ring nor a particular current algebra is uniquely identified without an interface assumption. Moreover DC2555B still simulates the ideal product for central inference. This test adds a locality witness, not extra phase information over the decoded path. The noncommuting response relies on changing the lower boundary condition. Increasing N on a bilateral ladder never produces it.

## CL2560F · NUMERICAL · Replay
[Control](checks/control.py) checks the finite error, concentration and retry caps with rational bounds. Current identities are analytic. No claim of physical implementation, universality or priority.
