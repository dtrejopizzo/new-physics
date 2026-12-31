# Rigidity after one balanced omission
**Correction 2026-12-30** AP1827E omitted a local vacuum term. See [counterexample and replacement](CONCENTRATION.md). See also the [two-axis repair](TRACE-REPAIR.md). Original reasoning preserved below.

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827D](FLAGS.md) by dropping flag retention. The two-site [audit](checks/mixed.py) uses a real swap. The proof below allows complex planes and arbitrary score phases.

## AP1827E · RETRACTED
Keep the center, efficiency and active copies of AP1827D. After one exactly missed balanced mode per active copy, allow **any** rank r missed projection P on all remaining 3n modes. For each direction the retained quantum information divided by η² is at most

    5n/6 − 5r/18 − (3/4) L / [(45/8)² η²],

where L sums squared moduli of entries between distinct copies, both orders included. Equality in the weaker bound without L occurs precisely for deleting entire triples and retaining the other triples intact. Thus with 3n−r=2N, even unrestricted collective decoding on this plane cannot beat J=5/9. The result is for a fixed signal projection. Additional output noise cannot increase the bound and may affect attainment.

### Proof
Use the flagged product center of AP1827D. Locally write S=λ(F)H for the phased partner swap H (zero on empty and double). The partner commutators C_i have squared norm g=4/15. The flag commutator is C_v=(5/3)H a_v with squared norm k=8/9. All are orthogonal by their distinct occupation changes. Use the residual dual of FLAGS with each donor row divided by its squared norm. The pairing is then Tr P=r, since annihilation still preserves support. Write cost for squared real dual norm after projection on Hermitian columns.

### Local terms
Write B for the partner block of P and f for its flag diagonal at a given site. Before Hermitian projection the partner block gives λ times a matrix on singles obtained by multiplying the partner coefficient matrix (transposed in the donor-first convention) by H and dividing by g. The flag diagonal gives
     
    f (5/3) [(2/3)(1−F)−F] H/k = f λ H/(2g).

Thus their combined cost is at most

    (15/4) ||B + f I/2||²_F
      = (45/8)(||B||²_F + f²) − (15/8)||B−f I||²_F.

These terms are centered by the flag mean. For partner donor and flag recipient the terms cancel since λ(0)+(2/3)λ(1)=0. For flag donor and partner recipient j, the first term requires occupied flag and empty partners, with factor 2 for creation into support followed by the swap. The second requires occupied flag and the single that swaps to the partner other than j, and creates an unsupported double. Distinct j give orthogonal entries. Before projection the squared cost per coefficient is

    (2/5)(5/3)² [4/5 + 2/5]/k² = 27/16.

These mixed entries change flag occupation and are disjoint from both diagonal blocks. Local contributions at different sites are orthogonal by centering.

### Between copies
These transfers change site charges, so cannot overlap local terms. For donor type i and recipient type j let R_i and R_j be occupied-to-empty ratios, 2 for a partner and 2/3 for a flag. Let e_j be the empty probability admitting supported creation (1/5 or 3/5 respectively), and d_j the probability admitting only unsupported creation (2/5 or zero). The squared cost per coefficient is

    [e_j (1+R_j)² /(1+R_j/R_i) + d_j] / g_i

with g_i=g or k. Indeed the two orders add by CAR on supported transitions, and the output/input weight ratio is R_j/R_i. For a single forward entry with input and output weights p,q, Hermitian projection costs p²/(p+q) times squared amplitude by minimizing the weighted distance to conjugate entries. Unsupported creation contributes only the second order.

For fixed ordered sites, donor and recipient indices are distinguished by occupation changes. A flag donor also swaps its partner, so its reverse cannot be a simple creation there. A flag recipient would need that extra swap for reversal, also impossible. Only partner-to-partner transfers can reverse. Their projected cross term vanishes by the independent zero means of the two flags as in AP1827D (the CAR sign product for reverse hops is independent of spectator occupations). These arguments preserve arbitrary complex phases. The costs in flag, partner order are

    [15/16    153/160]
    [75/16     39/8  ].

Hence total cost is at most (45/8)r−(3/4)L by idempotence. For r positive Cauchy–Schwarz gives loss at least r² divided by this bound. Expanding 1/(1−x)≥1+x and dividing by η² gives the result. Zero rank is immediate. Equality without the correction requires L=0, zero local flag-partner entries and B=f I everywhere by the strict local penalties. Idempotence forces each f to be zero or one. Conversely independent intact triples contribute exactly 5/6 each in these units.

## Remaining obstruction
General missed projections need not contain a balanced vector supported on each site. Next quantify the cost of rotating these exact local omissions into delocalized directions. No universal passive bound follows yet.
