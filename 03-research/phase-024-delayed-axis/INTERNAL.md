# What an accessible internal record can change

## Record check

12 December 2026. This is the added control in the [design](DESIGN.md). Read the [history through 023-20](../../05-meta-and-planning/ROUTES-INDEX.md), [composition argument](../../02-foundations/COMPOSITE-MOTION.md), [modular reconstruction](../phase-006-modular-reconstruction/RECONSTRUCTION.md), [canonical definition of W](../phase-022-positive-kernels/CANONICAL.md) and [posterior sign rule](DECISION.md). Literature and project screening included composite motion, quantum memory, displacement discrimination, finite Weyl shifts, orthogonal translates, grid codes and prior calibration. Compare [Duivenvoorden et al., preprint v4, p. 4, (2)–(3)](../../00-references/positive-kernels/1603.02242v4.pdf) and the [023 review](../phase-023-reference-limits/bibliography/PRIORITY.md). The following is an elementary control using classical preparation information. It has no claim to priority.

## DI1 · PROVED · A finite alphabet can separate external shifts perfectly

Work on the line with physical position shift q and momentum kick p, both positive. Here the apparatus has an ideal phase reference, arbitrary POVMs and no prescribed excitation ceiling. Keep the known displacement grid finite. Put
$$
 d=(m+1/3)\pi\hbar/p>4q+q/2
$$
with integer m chosen sufficiently large. Choose any real normalized smooth bump g supported strictly inside $(0,q/2)$. Let $\psi(x)=3^{-1/2}\sum_{l=0}^2g(x-ld)$. The three supports are disjoint. Write $|j,k\rangle=W(jq,kp)\psi$. For $j=-2,-1,0,1,2$ and k in any one of the sets $\{-2,0,2\}$ or $\{-1,1\}$ the following orthogonality holds.

Different j have disjoint supports since each bump has width less than $q/2$ and different clusters are separated by more than $4q+q/2$ before translation. At the same j, two k values differing by 2 or 4 give an overlap proportional to $\sum_{l=0}^2 e^{i(k'-k)p ld/\hbar}=0$ by the three roots of unity. The Weyl phase convention affects only an overall phase. Every state in this construction is smooth with compact support and finite oscillator energy. A large d increases the position cost and a narrow bump increases the momentum cost. There is no uniform energy bound as q and p shrink. Orthogonalizing finitely many translated states does not imply an orthogonal orbit over a continuum.

## DI2 · PROVED · Same motional input, more recoverable signs

Prepare the classical mixture of $|j,k\rangle$ with j and k independent uniform signs. Store both signs in four orthogonal states of an internal register. The register could equally be a preparation log. Compare access versus no access to that register, with **exactly the same joint preparation** and no free copies. The independent unknown sign s drives either $(sq,0)$ or $(0,sp)$. In the first case the resulting ray is $|j+s,k\rangle$, in the second $|j,k+s\rangle$. Even and odd position indices separate the axis cases, and within a given j after displacement the allowed momentum indices differ only by 2 or 4. Thus all distinct final addresses are orthogonal by DI1.

Without the register the final state for every hypothesis is diagonal on these addresses. Any POVM on it is a classical processing of the address distribution, since only diagonal entries of the effects contribute. Half the time the moved index is nonzero and gives the correct sign. Half the time it is zero and the two signs give the same address probabilities. Even if the axis were disclosed early, success could not exceed $3/4$. It is attained for both axes by one measurement with two reports, assigning a fixed guess to a tie. With the internal register one subtracts the known prepared index and always recovers the sign, still with a binary report. A single POVM can implement these assignments directly by summing the relevant orthogonal projections and completing the complement. No quantum memory is kept after reporting. Independent erasure at 80 percent gives incident success
$$
 \tfrac12+0.8(3/4-1/2)=0.70,\qquad
 \tfrac12+0.8(1-1/2)=0.90 .
$$
The two percentages are theoretical optima for this control. They are unrelated to the Paper 02 efficiency calculation or the finite-reference first-excited experiment.

**Simultaneous extension.** If two independent fair signs act in the same trial, the final address is $|j+s,k+t\rangle$ up to phase. Both indices are now even. The same orthogonality proof works. Under a four-report cap the optimal chance of recovering the **pair** before loss is $(3/4)^2$ without the record since each coordinate has independent posterior ambiguity, and one with it. On erasure chance is $1/4$. This task has a different loss from DA1.

## DI3 · NO-GO · What the control cannot establish

The same advantage could be supplied by classical memory. It does not diagnose any constituent of the electron. An unrandomized reference packet $\psi$ would already identify the corresponding finite shifts without this register. The comparison fixes the randomized preparation, so it establishes a value of side information at that preparation, with no claim to improve the globally optimized probe under a given energy budget. Every conditional packet still obeys [DC1–DC2](../../02-foundations/COMPOSITE-MOTION.md). The finite labels describe applied shifts of a known preparation. They do not give the exact position and momentum of a particle before the drive.
