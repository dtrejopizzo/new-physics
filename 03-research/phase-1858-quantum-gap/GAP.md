# A strict gap at fixed score and information budgets
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fixed-budget comparison](../phase-1857-fixed-budget/BUDGET.md) and [allocation](../phase-1856-star-allocation/ALLOCATION.md). Reopen 1857-4 by allowing nonparallel bottom score vectors. The comparator is the scalar-port star with arbitrary classical flags. This is a separation of maximal joint losses, not a gain in accessible information or a witness against arbitrary classical simulation.

## QG1858A · PROVED · A certificate sandwich
Use B=M₂ and three ports. Take unnormalized diagonal state blocks P>0 and diag(q_j,1) with q_j>0 on bottom j=1,2. Divide by their combined trace Z. Prescribe separate Hermitian scores with upper block √(Z/q_j) a_j e₁* on edge j and adjoint lower block. Use the symmetrized state times score as velocity, so the trace derivative is zero and a small affine neighborhood exists by faithfulness. Identify a_j with the single occupied column of the bottom score vector. Write

    R_j=P/q_j,   v_j=(1+R_j)a_j.

Then M=Σ||a_j||², T=M+Σ a_j*R_j a_j, and L is the minimum discrimination error for the two unnormalized vectors a_j by direct column evaluation. The same identities follow by squaring the separate scores. Here T denotes actual total separate gain.

For any allocation E₁+E₂=1 and common vector z the shared optimum satisfies

    Σ v_j* √E_j (1+√E_j R_j √E_j)⁻¹ √E_j v_j
      ≤ F ≤ ||z||² + Σ (v_j−z)* R_j⁻¹ (v_j−z).

Indeed by SA1856B, F is the supremum of the left expression over allocations. For invertible E the variable X_j in (2) has optimal second column zero, since it has positive quadratic costs and no linear reward. Writing x=√(q_j/Z) X_j e₁ gives the gain

    2 Re v_j* x − x* (E_j⁻¹+R_j) x.

Maximizing yields the display by square completion. Singular allocations follow by continuity of the square-root formula. The optimizing normalized branch block in (1) has first column √(Z/q_j)(1+√E_j R_j √E_j)⁻¹√E_j v_j and zero second column, specifying an actual split receiver. For the upper bound split the linear term into z and v_j−z. Completing the two squares costs z*E_j z and (v_j−z)*R_j⁻¹(v_j−z), respectively. Summing eliminates the unknown allocation. Thus no numerical maximization is required.

## QG1858B · PROVED · Fixed-budget separation
Let N≥100 be an integer, put P=diag(1,N), and take real vectors

    a₁=(√(8/3),√(5/6)),   a₂=(√(3/2),0),
    q₁=N²,   h=(8/3+5N/6)/N²,   q₂=(3/2)/(1−h).

The squared norms are 7/2 and 3/2. Their inner product is 2. The signed density difference has determinant 4−21/4<0 and trace norm √(25−16)=3, hence L=1. The two bottom densities do not commute since their ranges are neither orthogonal nor equal. The top costs are h and 1−h, giving M=5 and T=6 exactly.

Take z=a₁. The upper bound on F is

    7/2 + h + (1/2−h)²/(1−h) + (5/6) q₂/N.

The first residual costs h. The second uses the two coordinates of v₂−z. At N=100 this expression is strictly below 19/5 (also checked by exact fractions below), so C=6−F>11/5>2. By FB1857C the supremum for arbitrary classical flags is 2. The difference cannot be explained by failing to optimize the receiver.

Take E₂=diag(3/8,0) and E₁=1−E₂. For a component of squared amplitude B, diagonal R entry r and allocation w the achieved gain is B(1+r)²w/(1+rw). As N tends to infinity, the first branch tends to (8/3)(5/8)+5/6=5/2. The second tends to (3/2)(5/3)²(3/8)/(1+(2/3)(3/8))=5/4. The certificate above tends to 15/4 as well. Both limits follow by continuity in 1/N after the displayed simplifications. Consequently the optimal loss tends to 9/4. All inputs in the sequence are faithful. No limiting singular state is used as a model.

## QG1858C · PROVED · Scope and extension
The unrestricted supremum at these budgets now lies in [9/4,12/5]. The same separation occurs on tensoring B with any von Neumann algebra carrying a faithful normal state, including type III factors. Tensor every state and velocity with that state. Slicing any extended measurement by it preserves all probabilities and derivatives and lifting a measurement by the identity gives the converse. The same slice argument preserves classifier success and the lifted scores preserve M. This uses a spectator algebra and does not attribute the separation to type III structure. The result does not establish realizability by the more restrictive relative entropy tags or a chiral detector.

## QG1858D · NUMERICAL · Rational audit
[Source](checks/certificate.py) and [output](experiments/certificate.txt) evaluate the analytic bounds by exact rational arithmetic for selected N. The interval encloses optimal loss, not sampling error. The analytic proof covers the limiting sequence.
