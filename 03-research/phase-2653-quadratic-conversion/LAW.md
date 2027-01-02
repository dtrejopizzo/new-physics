# Quadratic particle-hole conversion cannot reproduce the conditional gain
## Record check
[Comparison](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [TM2641](../phase-2641-third-mode/LAW.md), [TC2642](../phase-2642-third-certificate/LAW.md), [SC2648](../phase-2648-sector-ceiling/LAW.md). Reopen the two-input obstruction of [2640](../phase-2640-neutral-exchange/LAW.md) with a correlated third orbital and a different control class. Priority open.

## QC2653A · CONDITIONAL · Interface
Use the original equal-prior ±Y incident Pauli pair and exactly the three captured modes x,y,z of PT2644 at η=4/5. Both arms have the same aperture, independent pre-control attenuation, ideal storage and two final occupation bits. Allow an arbitrary fixed passive orbital rotation or an arbitrary parity-preserving quadratic Majorana unitary including pairing (ideal classical phase standard available, no cost penalty). No extra quantum modes, in-shot feedback or further nonlinear interactions. Randomized settings with classical labels cannot exceed the best binary success.

Use half differences (plus minus minus, divided by two) throughout. In the odd sector write the half difference as diag(D₁,d₃) in one-particle and full coordinates. In complementary even coordinates after conjugation it is diag(D₂,d₀), with D₂ the signed-hole matrix and d₀ the vacuum term, as in SC2648. A signed event half difference h gives success 1/2+h. Paper 02's optimum has h*=V₂/2.

## QC2653B · PROVED · Complementary columns
Choose the antiunitary C taking vacuum to the full vector and annihilators to creators. Applying the CAR on the ordered occupation basis gives the signed complementary basis, with C|i〉=a_i|full〉. Both Majoranas of each mode are fixed under C (the second sign change is canceled by complex conjugation). Products of two distinct Majoranas with real coefficients generate the unitary, hence commute with C. Global phases do not matter. Every reported word b corresponds to one odd occupation vector and one even vector. In the pulled-back odd orthonormal basis u_b the even vector for b is C u_{bar b} up to phase, where bar flips both reported bits.

In fact all odd orthonormal bases are available. The fifteen real bilinear generators are traceless anti-Hermitian and Hilbert–Schmidt orthogonal on odd parity. Products tested for orthogonality reduce to nonidentity even monomials of degree two or four, with zero trace there by conjugation with a bilinear sharing exactly one index. Squared norms are four. Thus they span su(4); diagonalizing a special unitary and choosing eigenphases summing to zero gives a traceless logarithm. Adjusting basis phases supplies any desired basis. Only the upper inclusion is needed for the bound.

For a two-word event with odd projection P, the even projection pulled back by C is P if the set is closed under bar, and I−P otherwise. Either objective is a constant plus tr(PH) for a matrix block diagonal between the one-particle space and the full flag. The maximum is the sum of its two largest eigenvalues plus the constant by diagonalizing H and using diagonal weights in [0,1] summing to two. Choose a maximizing projection respecting the flag. Passive mixing realizes it: select a two-word set of the same bar type containing word 11 iff the full flag is selected, then assign the remaining one-particle basis vectors by a passive unitary. Thus no two-word event beats the passive optimum. The empty and full events are trivial.

## QC2653C · PROVED · Singleton certificate
Put A=D₁−d₃ I, B=D₂−d₀ I, c=d₀+d₃. For a singleton its half difference is

    c + a* A a + b* B b,

where a,b are the three-component projections of u_word and u_complement. Thus aa*+bb*≤I. A common positive semidefinite upper bound T for A,B gives the upper bound c+tr T. For the opposite sign use a common positive majorant of −A,−B and constant −c. This also handles three-word events by complementation.

For word 10 in the original plane, a=x and b=y (the complementary odd word is 01). The passive maximum h* is attained there. Vary x towards z with arbitrary complex phase, then y towards z, then mix x,y with both phases. Stationarity gives A_zx=B_zy=0 and A_xy=B_xy. In x,y,z coordinates define

    T = [[A_xx,A_xy,0],[A_yx,B_yy,0],[0,0,0]].

Hence T−A has its x row and column zero, T−B has its y row and column zero. D verifies strict positivity of the remaining two-dimensional blocks and of T on the plane. Therefore c+tr T=h* exactly, without treating small numerical residuals as zeros. Equality for a positive singleton requires a,b along x,y respectively, each of norm one: the positive slack vanishes and the plane must be covered by aa*+bb*. The opposite singleton sign is strictly suboptimal by D.

## QC2653D · NUMERICAL · Majorants
[Replay](checks/), [output](experiments/control.txt). Use the SC2648 interval charge blocks and the same inflated graph. The three nontrivial determinants for T,T−A,T−B exceed 0.00616, 0.00240 and 0.00247 respectively, with positive diagonals. The negative witness is constructed by 300 rounded ascent steps on two columns starting from y,x. With their trial outer products P,R, put

    H = −(AP+BR+PA+RB)/2 + 0.00001 I.

The search need not converge or produce exactly orthogonal columns. Outward arithmetic checks all leading minors of H,H+A,H+B positive and tr H−c<0.167842, below h*>0.168. The rotation search is a witness generator only. These checks use the certified Paper 02 solution, not experimental measurements.

## QC2653E · PROVED · Exact comparison
By B–D every decoder is bounded by the passive value and the passive basis is allowed. Thus optimal quadratic success equals Paper 02's 0.6687342123686308999 to the quoted lower endpoint (upper endpoint 0.6687342123686309000). TC2642 attains at least 0.6719315786 by a neutral occupation-controlled rotation on these very three modes. The improvement is strictly outside the closed three-mode quadratic model. The conditional Hamiltonian includes a quartic term. This result neither prices a physical converter nor excludes ancillary ports, measurements during conversion, different support or different incident states.

## QC2653F · NO-GO · Distributional simulation
Equality of binary optima does not imply passive simulation on all invariant inputs. Restrict to one-particle states on this triple. Choose the four odd columns to be a real normalized order-four Hadamard matrix in the one-particle and full basis. B allows it. The four projected one-particle effects are rank-one, have trace 3/4 each and any two defining vectors have inner product of modulus 1/4. No two rays are orthogonal. A passive measurement even with all three occupations is a projective basis on this sector. Any mixture with classical processing producing these effects must send each basis ray with positive probability only into a collinear target effect: integrate its squared projection onto the target kernel, which must vanish. This holds almost surely for all four targets. It is impossible to assign three orthogonal rays this way. The counterexample concerns all invariant preparations on the triple, not the restricted two-packet family alone.
