# Which heralds preserve calibration?

## Record check
[Design](DESIGN.md), [screen](bibliography/), [matched audit](../../05-meta-and-planning/42-MATCHED-AUDIT.md), [earlier affine calibration](../phase-2957-attempted-records/LAW.md). Searches for three standards, partial heralds and relative acceptance located 2957-4. Change the common attempt efficiency to independent unknown scales across groups. Numerical example adjusted after testing positivity.

## PH2992A · CONDITIONAL · Model
Rescale a square to [0,1]². Coordinates u=(1−x−y,x,y) use standards at the origin and two unit axes. Accepted categorical probabilities per attempt are c M u with failure the remaining mass. M has three independent columns and maps the whole square to nonnegative subprobabilities. Take three outcomes here, or three aggregated categories with that rank. Efficiency c in (0,1] is shared within each connected component of the standards graph (edges certify equality), unknown between components and separately unknown for the target. Attempts independent. This is a statistical envelope for affine unnormalized injection, not an assertion that every M comes from the specified chiral sea.

## PH2992B · PROVED · Criterion
Uniform population identification over this model with three standards holds iff the graph is connected. Indeed the measured columns form B=c M for a connected graph. Invert B on the attempted target vector and divide by the sum of coordinates to obtain u. The unknown target efficiency cancels. More generally with measured columns B=M diag(c_i), write w=B⁻¹p for target p. The entire identified set consists of normalize(diag(c_i)w) for component-constant feasible c_i. Feasibility means the implied point lies in the square, M=B diag(1/c_i) passes the four corner tests, and the sum used for normalization lies in (0,1]. These conditions reconstruct the target efficiency and reproduce every category, proving sufficiency as well as necessity. C gives the disconnected obstruction.

## PH2992C · NO-GO · All records can agree
Every disconnected three-vertex graph has an isolated i. Set M=(I+2J)/12 with J all ones, q=(1,1,1)/3 and all efficiencies 1/2. Replace M by M diag(s) with s_i=5/4, others one. Divide standard efficiencies by s_j. Replace q by normalized q/s componentwise and target efficiency by sum(q/s)/2. Products and failures agree identically even under adaptive selection of these inputs. Both matrices are invertible. At the fourth corner the worst numerator is 2(2−5/4)−5/4>0 and total success at most (7/12)(5/4). Affinity extends feasibility throughout the square. The changed coordinate becomes 2/7 and the others 5/14. Squared separation in x,y is at least 1/882, so the midpoint identity forces worst squared risk at least 1/3528 at every budget. This concerns unknown independent throughput, not the common-channel theorem.

## PH2992D · PROVED · Fourth standard
Let b_i denote the measured columns and b₄ the attempted vector at (1,1). Then B⁻¹b₄ has entries (−c₄/c₁,c₄/c₂,c₄/c₃). Multiplying columns by their absolute coefficients gives c₄M even with all efficiencies unrelated. Apply B's normalized inverse argument. This also works for conditional frequencies alone since normalization simply rescales rays. It independently checks the frame formula in barycentric coordinates.

## PH2992E · NUMERICAL · Checks
[Rational replay](checks/control.py), [output](experiments/control.txt). All isolated choices and full laws checked. Initial (I+J)/8 failed positivity at the fourth corner for a scaled origin. The replacement adds strict slack.

## PH2992F · PROVED · Paid connected design
Use n attempts per input including the target, total 4n. Suppose smallest singular value of B is at least b>0 and target to standard efficiency ratio at least h>0. Fit by minimizing ‖empirical B times v minus empirical p‖ over v=t u in the square cone with h≤t≤H for a known finite upper ratio H. The feasible set is compact. Let Z be the Frobenius error of the three columns and target combined. Every residual changes by at most √(3H²+1) Z since ‖u‖≤√3. Optimality and zero true residual imply parameter vector error ≤2√(3H²+1) Z/b. Normalizing and keeping the last two coordinates costs at most (1+√6)/h by subtracting the true position times the sum error. Each empirical column including zero failures contributes expected squared error at most 1/n by independence. Thus squared position risk is at most 16(1+√6)²(3H²+1)/(nb²h²), capped at two. This is a rate upper bound only.

## PH2992G · OPEN · Physical scope
Can the disconnected example be realized by the actual common interacting injection instrument with source-dependent losses? The fourth-ray argument needs only rank and common affine numerators. It does not certify a physical realization of the counterexample or priority.
