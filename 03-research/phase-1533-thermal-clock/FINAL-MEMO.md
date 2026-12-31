# CLOSED · Finite thermal contacts and an ancilla-free register
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1532-3. Polynomial construction, scaling limits, resource bound and examples are post-design. Keep the full [1528](../phase-1528-disk-memory/FINAL-MEMO.md) disk and the [1532](../phase-1532-polarized-storage/FINAL-MEMO.md) two-electron port at τ=π/4. The entire retained register contains m qubits on a line, with a junction at its end. In each cycle a parallel contact of duration t precedes unitary processing. The bath is disconnected during gates. On each cell independently the contact is

    Φ(X)=z X+(1−z) tr(X) γ,   z=exp(−κt),   γ=diag(1−q,q),   0<q<1/2.

Here z is a survival factor, not the disk coordinate. This semigroup follows by composing independent replacements, or by swapping with a fresh identical-gap Gibbs bit on each Poisson arrival of rate κ. Retain no arrival flags. The bath is the sole nonunital resource. No extra clean memory or state-dependent external controller. Free independent Pauli randomization is allowed. Known schedules and arbitrary initial states are allowed in the lower bounds. Final disk distinguishability is the worst pairwise joint trace distance including private settings as in 1528. Logs in A–C are natural.

## TC1533A · PROVED · Necessary and sufficient tests
Write λ=1−z and e_m(q) for the binomial tail above half with half the tie mass. A necessary condition for vanishing distance over N trials is

    sqrt(N) λ^m e_m(q) → 0.

Condition on all earlier records and on independent control schedules. The pre-gate register is a mixture containing the fully refreshed product γ^⊗m with probability λ^m. Its lower-half mass is at least λ^m e_m(q) by minimizing trace over half-rank projections. Thus every conditional slope is at least λ^m e_m(q)/2 by 1525 A. Applying the balanced polarity test of 1532 C to opposite real endpoints proves necessity by sequential binomial domination. The random schedule being conditioned on excludes the inaccessible bath randomness.

Conversely an achievable joint distance bound is

    sqrt(2N) e_m(q'),   q'=q+z(1/2−q).

Privately Pauli-average each cell before each contact, including the initial preparation. This removes correlations with departing records after averaging independent coins. The product after contact has excitation q'. Concentrate its leading half onto a single cell, then use 1532 C. The electronic small-sector probability lies within e_m(q')/2 of one half. The reference experiment with uniform sector probability therefore has relative entropy at most N e_m(q')² by the binary chi-square bound. Pinsker and triangle give the displayed distance. The Pauli drive costs control resources and the bath must replenish the polarization.

## TC1533B · PROVED · Sharp width in a finite-contact regime
Fix q. With m→∞ and m z bounded, λ^m is bounded below away from zero, and e_m(q')/e_m(q) is bounded above: each word likelihood ratio is at most (1+z(1/2−q)/q)^m. Thus the necessary and sufficient tests coincide as vanishing conditions. Equivalently

    m log(1/[4q(1−q)]) + log m − log N → +∞,

by the geometric tail and central binomial argument in 1532 C. In particular κt=log m suffices, not a claimed lower bound on contact time. At any fixed 0<λ<1, A still requires at least logarithmic width and logarithmic width with a sufficiently large constant suffices since q'<1/2. The constants need not match in that regime. No assertion of a width threshold at λ=0 follows from A.

## TC1533C · PROVED · Exact majority on a line
For odd m, designate the left bit as target b. XOR b into each of the other m−1 bits, by moving the target along the line and returning it. Let h be the weight of these modified controls. The original majority bit is b XOR 1{h>m/2}. This reversible coordinate change retains the controls and maps one member of each complementary word pair to target zero. When m is even use m−1 cells, since e_{2j}=e_{2j−1} by conditioning on the last bit and the ratio of the two central odd masses.

Here is a synthesis of the threshold flip without initializing a work bit. Put ω=exp(2πi/m) and define L_j(Z)=Σ_{k=0}^{m−1}(Z ω^(−j))^k/m. On the unit circle Σ_j |L_j|²=1 by orthogonality. Set A(Z)=Σ_{j≤m/2} L_j(Z)². It has degree ≤2(m−1), modulus ≤1, and value zero or one at each Z=ω^h according to the desired flip. Choose a polynomial B of degree ≤2(m−1) with |B|²=1−|A|² on the circle. For completeness, a nonzero nonnegative Laurent polynomial of order l becomes a degree 2l polynomial after multiplying by Z^l. Its nonzero roots pair by reciprocal conjugation, with circle roots of even order by nonnegativity. Taking one root in each pair and half of each circle multiplicity gives a polynomial whose squared modulus agrees up to a positive constant by matching roots and orders; rescale at any nonzero point. The zero case takes B=0.

The column (A,B) has unit norm on the circle. If its degree is n>0, the leading and constant vectors are orthogonal by the highest Fourier coefficient of the norm. Project onto the leading vector by P. Multiplication by I−P+Z^(−1)P removes one degree without a negative power. Iterate to a constant unit vector. Reversing from a fixed qubit rotation gives a unitary with this first column using at most 2(m−1) factors I−P+ZP. At each grid point its second column necessarily implements the complementary classical output, up to phases. The input is diagonal, so these phases are immaterial.

Implement each factor by a basis change, controlled phase 2π/m from each modified control onto the moving target, and the inverse basis change. Each tour uses m−1 controlled phases and 2(m−1) nearest-neighbor swaps. The preliminary XOR tour costs ≤3(m−1) two-site gates. Total two-site gate count and serial depth for concentration are at most (6m−3)(m−1), plus O(m) one-site rotations. Add the constant junction and Pauli layers of 1531 D. This gives O(log² N) serial depth for logarithmic width and a finite cycle time t plus gate durations. Exact real rotations, perfect idle storage outside contact and a switched coupling are assumptions. No depth optimum follows.

## TC1533D · PROVED · Purity flux is distinct from width
In bits, a necessary inequality under vanishing joint distance is

    m/N + m λ (1−h₂(q)) ≥ 3/8 − o(1).

Here h₂ is binary entropy in bits. Each realized replaced subset of size j decreases register entropy by at most j(1−h₂(q)): subadditivity bounds initial entropy by that of the untouched marginal plus j, and the replacement adds j h₂(q). Concavity and averaging give the mλ bound. On the electronic portions of the cycles the 1528 C entropy argument still applies to the entering marginal. In detail, feed the minimizing +1 ensemble with rare private polarity probes of fraction α. The nonnegative mean slope is at most ε_N/(Hα), H=1/25. Conditional switch information at τ=π/4 costs at most one minus twice the switch probability, so averaging the A and B inputs gives electronic entropy increase at least 3/8−α−3ε_N/(Hα) bits per trial as in 1528 C. Telescope, bounding final minus initial entropy by m, then take α→0 after the large-N limit. This is a lower bound on supplied entropy deficit, not on dissipated heat.

In the particular Pauli-average implementation a qubit with level gap E starts each contact at excitation 1/2 on average. Its energy decreases by Eλ(1/2−q) per contact. Equal-gap swaps transfer exactly that mean energy to the bath, summing to NmEλ(1/2−q). This does not price control work, timing, or preparation of the reservoir. Other implementations need not realize this heat flow.

## TC1533E · NUMERICAL · Finite example
At N=100000, m=17, q=1/10 and κt=log 16, q'=1/8. The pair distance is below .032. The bound uses 1.7 million cell contacts (parallel within each cycle), at most 1584 two-site concentration gates per cycle and expected transferred bath energy 637500 E over the run. See [arithmetic](checks/local.py). These are sufficient budgets, not a measured device forecast.

## Decision
The fixed positive contact fraction leaves different necessary and sufficient logarithmic width constants. Next test whether using the residual polarization across cycles improves the fresh Pauli scheme. Priority, microscopic realization and all gates OPEN.
