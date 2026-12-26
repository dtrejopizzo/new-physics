# Which information survives an optimal answer?

## Record check

13 December 2026. [Design and amendments](../03-research/phase-039-training-cost/DESIGN.md#exact-sign-optimum-and-useful-refinements), [screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-510. Use [GON](JOINT-SENSING.md) with one fixed protected encoder. The rank pilot motivated a uniform argument instead of another rounded near-optimal example. [KF1–2](../03-research/phase-022-positive-kernels/REFINEMENT.md) already solve abstract qubit completion. The independent spatial test adds a physical parent and a classical simulation bound.

## GOO1 · PROVED · Criterion for a particular target

For two hypotheses under identical priors on requests, include the request in the record and let $\Delta_q$ be the incident weighted difference as in GON1. For each coarse answer put $B_{qa}=\sqrt{M_{qa}}\Delta_q\sqrt{M_{qa}}$. Classical use of the given answers achieves total variation $\sum|\operatorname{tr}B_{qa}|/2$. GON1 achieves $\sum\|B_{qa}\|_1/2$ with one extra bit preserving every coarse probability on every input. Subtraction shows that the improvement equals
$$
 \sum_{qa}\min\{\operatorname{tr}(B_{qa})_+,\operatorname{tr}(B_{qa})_-\},
$$
where the traces mean the masses of the positive and negative spectral parts. Thus the condition is exactly both signs on at least one compressed difference. A higher rank by itself is insufficient. A fixed instrument with inaccessible outputs need not allow this construction.

**CITED.** Rank-one postprocessing cleanness is known from [Buscemi et al., v5, Theorem 5.3](https://arxiv.org/pdf/quant-ph/0505095v5#page=8). For the specific [Paper 02 occupations](../04-papers/02-optimal-capture-modes/main.tex), restrict to the two captured output modes after loss. In their four-dimensional fermionic Fock space each complete word 00,01,10,11 projects onto a single occupation vector. Any positive subeffect is a scalar multiple of that projector by support inclusion. Therefore a refinement preserving the four word effects on that space cannot improve discrimination for any pair. Conditioning an extra bit on the word already simulates it. This argument excludes access to loss ports, other field modes or the uncaptured environment. It does not apply to a receiver retaining just a thresholded sign.

## GOO2 · NUMERICAL · Uniform certificate on the entire protected optimum

Keep the [GON inputs and resources](JOINT-SENSING.md#model). Compare the two masks before axis disclosure. For **every** exactly worst-sign-optimal protected design, and indeed for every such design with $S\ge .632555327233$, the following hold in the ideal model.

* The total variation of the classical pair and two-sign answers is below .0004, even if the sector is also reported.
* A binary quantum refinement of just one answer effect attains contrast above .00666 without changing either sign success or any coarse answer law.

An exact maximizer exists by compactness of the finite encoder and grouped effect sets. The [GON3 witness](JOINT-SENSING.md) reaches the indicated floor. Here the strict gap holds at exact sign optimality. It is independent of selecting a convenient near-optimal point.

### Verification argument

Run `python3 -I -S -B 02-foundations/exact-refinement.py` from the root. The [integer checker](exact-refinement.py) reruns the [support bounds](joint-sensing.py) and contains five rational complex directions. [Receipt](exact-refinement.txt). The largest average-arm bound away from second triples A and B is below the floor by more than .00004. Conjugation, sign relabelling and event complementation transfer A to B as in GON2. Work on B=(15,0,7) after undoing physical row phases. Only this second triangle differs between masks, so all contrast comes from its compression. Other sectors add none even when revealed.

Let $N_{qa}$ be the second-sector compression of each answer effect. For the zero-weight GON price let $L_{qa}$ denote the positive slack over the prior-weighted answer reward, computed on the GOF center. The sum $\sum\operatorname{tr}N_{qa}L_{qa}$ is below $2\cdot10^{-10}$. Indeed the worst score is at most the chosen prior average, and replacing the first triangle by its best disjoint upper and the second by its price gives at most .632555327381 including the center allowance. Each trace is nonnegative. The calculation uses full success, including blanks, and so other losses only reduce the available slack.

Use $\kappa=1/40000$, $l=8\cdot10^{-6}$ and $r=.00283>\sqrt l$. The tested inequalities are $L_{qa}\succeq\kappa(I-P_{qa})$ where P is either a rank-one projector or zero. Thus $\operatorname{tr}N_{qa}(I-P_{qa})\le l$. For each rank-one P the following table gives a strict upper bound on $|\operatorname{tr}P\Delta_q|$ at the center. A dash in the last cell means no such bound is needed.

| Pair | ++ | +− | −+ | −− |
|---|---:|---:|---:|---:|
| Energy and delay | .000020 | .000253 | P=0 | .000272 |
| Momentum and position | .000012 | P=0 | P=0 | — |

The checker verifies both signs of $\|\Delta_q\|<.0075$ by positive minors. For rank one, the off-diagonal block of N relative to P has trace norm at most $\sqrt l$ by factoring through $\sqrt N$ and using $\operatorname{tr}PN\le1$. Hence each table entry costs at most another $c=.0075(2r+l)$ in absolute answer probability difference. For P zero the whole contribution costs at most $.0075l$. The first pair contributes at most $(.000545+3c+.0075l)/2$ to total variation. On the second pair use zero trace to bound the last entry by the sum of the first three, giving at most $.000012+c+2(.0075)l$ after halving. Their sum, even with $10^{-10}$ for input rounding, is below .0004. Any bit generated from that classical record obeys the same bound by contraction.

For the second pair the fifth normalized direction w satisfies $w^*\Delta_q w>.00671$ and each of the **other three** slacks dominates $\kappa ww^*$. Write M for the full −− answer effect and extend w by zero outside the triangle. Then $\langle w,(I-M)w\rangle\le l$ by the summed slack bound. Since $0\le M\le I$, $\|(I-M)w\|\le r$. Use
$$
 F=Mww^*M,\qquad M-F
$$
as the two pieces of that answer, assigning bit zero elsewhere. They are positive since $F\le M^2\le M$. In the full space the mask difference vanishes off the second sector. The event contrast is at least $.00671-2(.0075)r-10^{-10}>.00666$ by telescoping. For the conjugate assignment reverse the event sign by complementing the bit if needed. This argument preserves the full effect even if its implementation mixes sectors. It also proves that the relevant answer cannot have rank one.

Directions were selected after inspecting the eigenvectors of the rounded slacks. The fifth came from the positive direction of the second difference compressed perpendicular to the approximate ++ kernel. Each integer vector is normalized via its squared norm in the projector. Only the integer inequalities enter the proof. The center-to-true transfers use the nominal GOF displacement below $2\cdot10^{-23}$ per coordinate derived in the GON audit. The verifier tests the center slacks directly, without requiring the unknown exact POVM as input.

## GOO3 · PROVED · Independent position–momentum test

Take the fixed [Z2 two-orbital construction](../03-research/phase-006-modular-reconstruction/RECONSTRUCTION.md) with independent state-blind erasure $1-\eta$, $\eta=4/5$. Keep the same packets, energy limit, six effects and null. Use $j=\pm1$ and $k=0,1,2$. Write
$$
 a^2=\frac{27}{8\pi^2+27},\quad b=\sqrt3 a,\quad c=\sqrt{1-b^2},\quad
 E_{jk}=\frac{\eta}{6}(I+jb\,e_k\cdot\sigma).
$$
Here $e_k$ are the orthonormal positive-pixel directions of Z2, each with z component $1/\sqrt3$. The original worst-direction central Fisher information per incident electron is $\eta a^2$.

**Classical parent ceiling.** On the original continuous Zak parent the z score on a hit is exactly $a j_0$ where $j_0$ is the half-cell sign. This follows from the two lobe intensity ratios, independent of the angle. Every stochastic processing, including arbitrary added bits, has z score equal to a conditional mean, so its z information is at most $\eta a^2$. The original six outputs attain this weakest-direction bound. Even retaining the full raw parent cannot improve the minimum. This is stronger than limiting the number of angular bins.

**Quantum refinement attaining the trace ceiling.** On the promised two-dimensional span use
$$
 E_{jkt}=\frac{\eta}{12}\left[I+(jb\,e_k+tc\,e_{k+1\bmod3})\cdot\sigma\right],
 \qquad t=\pm1 .
$$
The directions are unit vectors and summing t gives exactly the old six effects. Choose k uniformly and d uniformly from ±1, measure the projective spinor axis $b e_k+d c e_{k+1}$ on the **orbital code**, report the sign j and set $t=dj$. This needs six calibrated orbital analyzer settings and a recorded bit. It does not assume electron spin access. It implements the stated effects by multiplying the projectors by $\eta/6$ and keeps the independent null.

Averaging the paired outer products cancels cross terms and gives $J(0)=\eta I/3$. Every qubit measurement with this fixed erasure has central trace at most $\eta$ because its detected Bloch vectors have norm at most one. Antipodal pairing also gives $J(r)\succeq J(0)$ throughout the open Bloch ball: each direction's pair contributes its central matrix divided by $1-(r\cdot v)^2$. Thus the optimum for the minimum over states and unit directions is also $\eta/3$. This instantiates KF1–2. Relative to the original best minimum the factor is $(8\pi^2+27)/81$, about 1.3081. These are reconstruction information bounds on identical preparations, not single-electron values of canonical X and P.

## GOO4 · PROVED · Sharp simulation distance on two input states

Test the two orbital basis states with equiprobable true label $s=\pm1$, a z eigenvalue. Put $h=c/\sqrt3=\sqrt{1/3-a^2}$. On a hit the proposed conditional probabilities are
$$
 p(j,k,t\mid s,\mathrm{hit})=(1+s(aj+ht))/12.
$$
On the Zak parent, the conditional expectation of s given the entire raw hit is $a j_0$. Consequently every classical processing to the indicated labels satisfies
$$
 \mathbb E W\le\eta a,\qquad W=s(j+t)-a jt
$$
with W zero on erasure. For $j=t$ the conditional mean is at most $2a-a$, and for $j=-t$ it is a. This holds even without matching the six original effects. The quantum refinement has $\mathbb E W=\eta(a+h)$ since j and t are independent at the balanced mixture. The range of W is $[-2-a,2-a]$. Thus the smallest worst-input total variation distance to a classical postprocessing of the original raw parent is at least $\eta h/4$.

For equality use a classical simulator that clips the posterior bias $aj+ht$ to $m_{jt}=aj$ for $j=t$, and leaves $m_{jt}=aj+ht$ for opposite signs. These biases have modulus at most a and sum to zero. Given the original half-cell $j_0$, sample the twelve labels with probabilities $(1+j_0m_{jt}/a)/12$. Averaging over $j_0$ yields conditional law $(1+s m_{jt})/12$. Exactly six probabilities shift by $h/12$ for either state, giving incident distance $\eta h/4\approx.05604$. The simulator may change the coarse record. The sharp distance is to **all** such classical processors with fixed erasure for these two inputs, not a distance on the entire Bloch ball.

## GOO5 · CONDITIONAL · A direct electronic falsification test

Use independent balanced preparations and no label access during measurement. Score W after unblinding only. Require the complete observed law on each input to be within .0001 TV of the respective ideal model, including preparation, alignment, erasures and recorded bits. This is a design assumption, not measured stability. Compare the sample mean with $\eta(a+h/2)$. Each side has margin at least $\eta h/2-.0004>.1116$ using $3.14159<\pi<3.14160$. Since W has width four, 4,600 independent launches give either wrong crossing probability at most $\exp(-2\cdot4600\cdot.1116^2/16)<.001$. Count every miss as zero. Separately verify the six merged effects on a tomographically complete set before interpreting a crossing as preservation of the coarse device. That calibration is extra. The two-state test alone does not certify full tomography or the analyzer hardware.

**OPEN.** Determine the control resources required to realize the orbital analyzers and the optimal sign-effect split under a specified electronic coupling. The abstract constructions do not identify a common hardware bandwidth or a universal uncertainty principle.
