# A cubic calibration obstruction and a matching replica design
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BR2456](../phase-2456-blind-rate/LAW.md) by exploiting high single occupancy as a second calibration resource. Use [SI2453C](../phase-2453-shift-information/LAW.md) with hidden loss patterns.

## RF2457A · CONDITIONAL · Scope
Keep BR2456A. Let T=NI and β=2s/(3s+3/2). Consider also classes with I≥j for supplied small j>0, allowing θ=π. Write B for the passive reconstruction bound of BR2456F excluding calibration. All lower bounds are for the full squared pairing orbit risk, worst over the class. No feedback beyond SC2450's restricted preliminary block. Constants may depend on fixed s and η₀.

## RF2457B · PROVED · Replica sampling
At each scale L use BR2456B's ordered edge with probability half. Otherwise sample its first endpoint distribution independently on the two replicas and use those two modes as the ordered pair. Their joint occupancy averages to Q² because conditional phase rotations leave occupation unchanged and copies are conditionally independent. The path experiment needs only the diagonal occupation probabilities: its readout preserves both chosen input numbers separately. Thus the first occupancy remains Q while the new pair probability P satisfies
    P≥Q²/2,   P≥(R−L^(−2s))/(8L).
The same double-hit conditional probe is obtained. No adjustment for distinct unknown source phases is needed.

## RF2457C · PROVED · Improved upper rate
Apply BR2456C–E with these probabilities. At R≥2L^(−2s) use Q≤√(2P) to obtain
    R E(η̂−η)² ≤ C (k+1)^4 R/(T P^(3/2))
                  ≤ C (k+1)^4 L^(3/2+s)/T.
At smaller mass pay 2L^(−2s). Balancing as before gives total risk at most
    C min(1,B+(log⁴(2+T)/T)^β).
For a supplied floor j choose a single scale of order max(1,(Nj)^(1/(3s+3/2))) with constant group fractions. The bound becomes C min(1,B+(Nj)^(−β)). No channel ray is supplied. The exponent strictly improves BR2456A for s>0.

## RF2457D · PROVED · Continuum alternatives
Choose m≥2, L=m(m−1)/2 and a uniformly signed real unit vector a in the first L clique pair coordinates, on modes 1 through m. Put r=(2L)^(−2s)/64, w=√r/m. Give one copy pair block r aa*, single block w times identity on these m modes, vacuum mass 1−r−√r and vacuum-pair coherence √r a/2. The vacuum mass exceeds 1/4 so the Schur complement is positive. Pairing mass r/4 within the first 2L shell slots obeys the tail bound. Use two copies with the same signs, common uniform phase and relative sign mean b. Compare signal efficiency t fixed in (η₀,1) with the uniform vacuum-loss image at survival t and perfect signal efficiency. Hold pilot laws fixed. Loss multiplies pairing amplitudes by t and preserves the cap, so squared orbit separation is (1−t)²r/4. The preliminary center is empty.

Take the classical flag channel E=I₂/2+ρY at θ=π with 0<ρ≤1/4. By SI2453F and PS2454E the product information is comparable to ρ². More explicitly the flag shift block has eigenvalues ±ρ, so I≥ρ²/2 by the root quotient, and I≤Cρ² by the relative floor. The channel can be granted to the decoder.

Let P be the active one-body projection on both replicas. For unit incident orbitals f,g, the incoming pair coincidence C(f,g) obeys
    E_sign C(f,g)² ≤ C w⁴ ‖Pf‖⁴.
For any three orthonormal incident orbitals the expected triple coincidence is ≤Cw³. To verify these estimates, conditional on phase use the positive upper envelope of each copy obtained by doubling its number diagonal (block Cauchy). Products are dominated by four times the product diagonal. For a unit active orbital the diagonal single-sector occupation is ≤w. The pair-sector occupation equals r times a sum over m contractions against wedges of that orbital with basis orbitals. For any test bivector v, E|⟨a,v⟩|⁴≤3‖v‖⁴/L² by expanding the signs. Thus the pair-sector occupation has root mean square ≤√3 rm/L=O(w), and a specified two-mode coincidence has root mean square O(r/L)=O(w²). These bounds scale quadratically in each orbital norm. Expand a coincidence as the squared norm of successive annihilations on the square root of the diagonal product density. Split each orbital into its two active replica components, discarding vacuum components. Squared triangle costs at most 2^k for k annihilations. Each assignment factors into one-copy probabilities since annihilations can be reordered up to sign. Two on one copy use the coincidence bound, and one on each uses the single bounds with Cauchy for the mean but requires a fourth moment for the product in the squared estimate. For that moment the same sign expansion gives E|⟨a,v⟩|⁸≤105‖v‖⁸/L⁴ (pair the eight indices and take absolute values). Minkowski gives the same O(w) single bound in fourth mean. Three annihilations require a two-one split and Cauchy suffices for their mean. This proves both estimates without assuming independent signs on replicas.

## RF2457E · PROVED · All electronic records
Move the uniform loss across passive rotations as in SI2453C. For each lost pattern the two joint amplitudes differ only by a sign on the second control branch when the number of lost left particles is odd. Ignoring the bit the cell probability M is common, the average of the two passive branches. Each bit cell has probability ≥M/4. The change of either bit is at most 2ρ times the common cell mass from odd patterns by off-diagonal Cauchy. For zero surviving clicks there is no change because the surviving left number is zero and the Y expectation on either real control state vanishes.

For at least two surviving clicks, odd loss requires at least three incoming retained particles. Thus total chi-square from these cells is bounded by Cρ² times the probability of at least three retained particles, of mean O(w³) by summing the four triple coincidences. For exactly one click in a mode let f₀,f₁ be that orbital pulled back through the two passive branches, and J=Σ_i ‖Pf_i‖². Then M≥c w J from the incident single plus other vacuum contributions, including survival t. These sectors are incoherent positive summands after common phase averaging. The odd-pattern mass is bounded by the average probability of occupying that output and at least one other before thinning: sum C(f_i,g) over the other three basis modes in each branch. Indeed loss commutes through the passive output for the sum over all patterns with at least one loss, and odd patterns are a subset. By D the squared mass has mean ≤C w⁴ J². Dividing by M therefore costs at most Cρ²w³J on average, with zero contribution at J=0. Summing the fixed cells proves mean per-trial KL ≤Cρ²w³. Clean passive settings coincide exactly.

## RF2457F · PROVED · Matching weak-regime power
Reveal the signs after selection. All settings are independent of them since the center is empty and pilots common. Conditional KL adds, and classical bit labels simulate collective decoding. Thus average KL is ≤C Nρ² L^(−3s−3/2). Take ρ=√(2j) for j≤1/32 and L the next triangular number above a sufficiently large constant times max(1,(Nj)^(1/(3s+3/2))). The joint KL including signs can be made ≤1/8. The affinity and testing argument of SI2453E gives risk at least
    c min(1,(Nj)^(−β)).
Together with C this matches the full risk order when B is at most a constant times that term and the floor j is supplied. For example at s=1/8, fixed b, M=N and j=N^(−1/2) the calibration exponent is 1/15 versus passive exponent 1/10. Without the scale the upper bound retains a logarithmic factor. This is a worst-channel result and does not give a lower bound for every individual channel.

## RF2457G · NUMERICAL · Checks
[Exact controls](checks/control.py) verify small sign moments, replica inequalities and powers. No finite computation substitutes for D–F.
