# Charging both endpoints of a transfer

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827Q](INTERFERENCE.md) with commutator constraints at both ends of every attempted partner transfer. The radius was selected after the exact [row calculation](checks/recipient.py), reproduced in [recipient.txt](experiments/recipient.txt).

## AP1827R · PROVED · Corrected edge cost
Use the original center of [FLAGS](FLAGS.md), with orbital order a,b,c,e and pairs ab,ce. Call a,c flag orbitals and b,e partners. Write u=(a+c)/√2, v=(b+e)/√2 and F for occupation of (a−c)/√2. On each site let Y be the lifted triple score λ(F) times the phased partner swap from FLAGS. Here λ(F)=2/3−5F/3. For a partner p the commutator with its annihilator is minus λ(F) times annihilation of the opposite partner with a unit phase.

Consider a transfer from partner i on one site to partner j on another. Its functional on Hermitian T pairs the test −λ(F) a_i with [T,a_j] in the center inner product. Here a_i denotes annihilation of orbital i. Combine it with the reverse transfer with arbitrary complex multipliers and take the real part. Up to adding tests of [T,a(a+c)] on the two sites, the squared dual cost is at most 26/75 times the sum of squared multiplier moduli. The added tests have total squared state norm at most 7/40 times the same sum. In a(a+c) the argument is the unnormalized flag vector.

### Exact finite certificate
Order the two sites first. A word has weight p_X from the product of the two lists (1,2,2,2,2,8,8)/25 on bit masks 0,1,2,4,8,3,12. A real functional on off-diagonal Hermitian entries has squared cost Σ c_XY²/(p_X+p_Y) with one coefficient per unordered pair, by the state norm. For the forward row sum over supported X and outputs Y with coefficients p_X times the Y,X entry of −λ(F)a_i multiplying the Y,X entry of [T,a_j]. Use the reverse row analogously. The [certificate](checks/recipient.py) implements these operations in edge and D with the sign (−1) to the number of occupied preceding bits. Partner permutations within a site accompanied by a,c exchange preserve the center and F, so one pair suffices.

For each sum and difference of rows subtract its projection onto the span of the two local flag commutator entry lists D(X,Y), keeping the actual correction coefficients. Explicitly, start each list with its own unit coordinate and apply identical Gram–Schmidt subtractions to the list and coordinate vector. Drop zero lists, then subtract the components of the target along the remaining lists. Only lists connected to the target by a shared matrix entry are needed. This is a construction, with no requirement that this span exhaust all possible corrections.

In sum,difference order the corrected Gram is (52/75)I. The correction coefficient Gram with weights 1/p_X is

    [[1331/5625, 16/225], [16/225, 1519/5625]].

These rational identities can be checked by the linked finite sums. The maximum absolute row sum is below 7/20. Changing back to ordered coefficients divides the bounds by two. All entries in each correction transfer the same partner occupation between the same sites, as checked in the replay. Thus the identities extend to complex phases by orienting every Hermitian variable in the forward direction. A row with reverse charge is conjugated in its entirety, including its multiplier, inside the real part. The real Gram matrices then act on the real and imaginary coordinates separately. The weighted coefficient norm is the state norm squared of the associated test since entry coefficients divide by p_X to form that test. Reordering fermionic sites introduces only a unitary change of basis. Even commutator functionals carry identity spectators for this norm calculation.

## AP1827S · PROVED · The fractional obstruction is excluded near its endpoint
On n active sites allow any missed projection which is the direct sum of a projection on the u modes with constant diagonal x and an independent projection on the v modes with constant diagonal y. All other sites are wholly discarded. Suppose

    0 < y ≤ 1/200,    1−y² ≤ x ≤ 1.

Then each directional information is strictly below η² n (4−x−y)5/18. In particular at the half budget J<5/9. This covers every AP1827Q Fourier example with m≥200 and arbitrary choices of the two projection bases with those diagonals.

### First subtraction
Write R for the missed projection, r=(1−x)/x, h=8/25 and g=4/15. From the full active score subtract on each site one third of the Hermitian commutator dual of TRACE with donor [S,a(u)] and missed annihilator a(Ru/x). Here S is the original local score. This preserves pairing with every retained even T. The local remainder equals Y on supported columns: for real swaps the single amplitude is 2/3 and ab maps to (5ce−ae)/6, with ce mapping to (5ab−cb)/6 as in AP1827C. This also follows by expanding λ(F). Partner rephasing covers other directions. Its squared norm is η² 5/6. The external remainder transfers flag occupation between sites without changing the partner count on either. Its total squared norm is at most n(43/25)hr/9 by TRACE since ||Ru/x−u||²=r. It is orthogonal to local terms.

### Second subtraction
Form the real functional B by summing the pairings of [Y,a(v)] with [T,a(Rv)] over active sites. It vanishes for retained tests. The local part is y times the commutator test on v. Its pairing with Y is yg per site by FLAGS. Its squared norm per site is at most 16gy² by the commutator norm estimate in [EQUALITY](EQUALITY.md). Local terms are centered and preserve the flag and partner counts.

For every unordered pair of sites apply AP1827R to the external terms, separately for each elementary partner transfer. The total squared ordered multiplier mass is n y(1−y) by projection idempotence and normalization of the partner combinations. Replace each correcting flag annihilator by a(R(a+c)/x) so that the corrections vanish on retained tests too. The change of vector has norm √(2r). By the state-norm commutator bound 4 and Cauchy–Schwarz across the two endpoints, the change of dual norm per unit multiplier norm is at most

    4 √(2r) √2 √(7/40) ≤ (17/5) √r.

This estimate includes third-site terms. In detail the odd test matrices on the ordered pair extend with identity spectators in the graded algebra, with unchanged state norms. Each changed annihilator still uses only flag orbitals. Thus every correction retains its specific partner transfer, even when its flag part reaches a third site. Different unordered partner transfers are orthogonal by independent partner phase rotations preserving the diagonal center. They are also orthogonal to all the local terms and the first external remainder by site partner counts. The local part of B is orthogonal to that remainder by site flag counts.

Consequently the corrected B pairs with the first remainder at nyg and has squared norm at most

    ny [16gy + (√(26/75)+(17/5)√r)²] ≤ ny·39/100,

since √r≤1/199 and √(26/75)<589/1000. Subtracting (g/0.39) times B from the first remainder bounds the retained information per active copy by

    η² 5/6 + (43/25)hr/9 − y g²/0.39.

As r/y≤1/199 and g²/0.39−(43/25)h/(9·199)>8/45, this is strictly below η²(5/6−5y/18), sufficient for the assertion.

## Boundary
This rules out a sequence on which the previous optimized majorant failed. The two projections may mix copies arbitrarily within their respective spaces. Mixing the u and v spaces with each other or using general four-orbital compressions remains open. Next test whether the charge argument survives such cross terms and how the bound depends on nonuniform diagonals.
