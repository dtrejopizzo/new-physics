# Passive pair exchange on a finite aperture
## Record check
[Design](DESIGN.md), [search](bibliography/). This changes the copy budget of [2016](../phase-2016-paired-fibres/LAW.md). The single-carrier routing problem of 2415 is deferred.

## RP2416A · CONDITIONAL · Experiment
Let H=L²(I;C^s) on a bounded time interval with s chiral channels. Take a fixed countable orthonormal basis. Let a_i be CAR annihilators, F_ij=ω(a_j a_i) for i<j in any even state. No normal density on the full Fock space, finite particle number or Wick rule is required. Use two disjoint rails carrying the graded product of identical even states in a common phase convention, with b the second copy. This assumes independent preparations and coherent mode matching. Allow arbitrary calibrated passive finite-mode unitaries across rails before two simultaneous ideal occupation counts. Each trial consumes two copies. The setting varies across trials.

## RP2416B · PROVED · Isolation
For i<j and k<l use c=(a_i+z b_k)/√2 and d=(a_j+z b_l)/√2 for the three cube roots z. The output modes are orthonormal even for overlapping index pairs because the rails are distinct. Write p(z)=ω₂(c†d†dc). Terms with odd degree on either rail vanish by evenness. The surviving Laurent powers are 0,2,−2. The coefficient of z² is exactly
    ω₂(a_i† a_j† b_l b_k)/4 = conjugate(F_ij) F_kl /4.
Thus G_ij,kl = (4/3) Σ_z z p(z) equals this product without the factor 1/4. The zero harmonic absorbs arbitrary within-copy connected four-point terms. The two nonconstant powers are distinct modulo three. No anomalous detector coupling is needed.

## RP2416C · PROVED · Exact fibre of the extracted data
All zero diagonals imply F=0. Otherwise choose any index pair h with G_hh>0 and take F_j=G_hj/√G_hh for every pair j, fixing a common phase. Conversely a common phase changes no product. Antisymmetry and the CAR norm estimate |ω(a(g)a(f))|≤‖g‖‖f‖ extend equality on finite sums to H by continuity. This is entrywise identification without a Hilbert–Schmidt assumption. Even the full passive record cannot fix the phase since common gauge rotations commute with all allowed measurements. Other cumulants need not be determined by G.

## RP2416D · NO-GO · One-copy control
Average ω over global charge rotations. Every passive single-copy record has the same law including randomized adaptive number-preserving settings with neutral ancillas, since every resulting effect is gauge invariant. The averaged F vanishes. A nonzero example is the equal superposition of vacuum and a normalized two-mode pair on aperture modes, vacuum elsewhere, with |F₁₂|=1/2. Even within quasifree inputs the averaged rival need not be quasifree, so this obstruction concerns unrestricted even alternatives.

## RP2416E · NO-GO · Independence
Average the common rotation of both copies of that example. Each marginal now has zero F yet all joint passive records are unchanged. Independently averaging each rail instead gives zero extracted harmonic. Thus a nonzero harmonic alone certifies exchange coherence, not marginal pairing under arbitrary shared drift. A product of charge-conserving interacting states gives zero even if its within-rail fourth cumulants are large.

## RP2416F · PROVED · Statistical price
With m independent pairs per setting replace each probability by its sample mean. Independence and Bernoulli variance ≤1/4 give mean squared complex error ≤4/(3m) per product. For D selected pair indices the upper triangle costs 3mD(D+1)/2 preparations of pairs. If all entry errors are ≤ε and true anchor amplitude is ≥a>0 with ε≤a²/2, the reconstructed entry error is ≤√2 ε/a + √2 ε/a². Indeed the estimated denominator is ≥a/√2 and its difference from the true amplitude is ≤ε/a. Use |F_j|≤1. The bound is conditional on the error event, with failure probability ≤4D(D+1)/(6m ε²) by Markov and union. No uniform continuum rate follows.

## RP2416G · NUMERICAL · Sign check
[Exact check](checks/control.py) evaluates the cross coefficient on all four-mode occupation vectors with rational integer CAR signs. It checks the three-root filter by modular exponents on the even sector of each rail operator. This is a finite implementation check only.
