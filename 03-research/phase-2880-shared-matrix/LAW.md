# A single randomized design dominates the filled count matrix
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2879-7](../phase-2879-ball-capture/LAW.md), [directional identity](../phase-2875-short-sea/LAW.md), [control orbit](../phase-2877-drive-symmetry/LAW.md). Unlike a directional SLD comparison this requires one design for all tangents.

## SM2880A · CONDITIONAL · Experiment
Keep BC2879A at incident I/2, known stationary transfer B from the two incident orbitals into two outputs, and arbitrary free terminal rotations. Write S=BB*/2, s=tr S≤.1, r=1−s, h=det S, g=4h/s. If s=0 there is no signal. The filled endpoint covariances on any unit Bloch diameter u are A+S±Y with Y=B(u·σ)B*/2 and 0≤A≤aI, a=.8. They are gauge invariant quasifree for each pure addition. Interior laws mix endpoints. All scores are per copy at the center in the three Bloch coordinates. Denote the linear form tr Y by d, identifying forms with Euclidean vectors and writing d² for ddᵀ in matrix bounds. Define H=d²/(sr).

## SM2880B · PROVED · Empty design region
The empty number flag (vacuum versus single) gives H. A basis choice adds a positive rank-at-most-one conditional binary Fisher term by the chain rule (the conditional score has conditional mean zero). The directional SLD bound of SS2875B equals H+gI as a matrix since det Y=−h on every unit diameter. For each u diagonalize its single-sector SLD to attain the bound along u, counting vacuum separately. Since the extra term has rank at most one and is bounded by gI, it must then equal guuᵀ if g>0. At g=0 every basis gives H.

Thus an arbitrary matrix F is dominated by a recorded random choice of empty bases iff tr (F−H)₊≤g. Necessity follows by tracing on the positive eigenspace against the available positive term of trace at most g. For sufficiency allocate the eigenvalues of the positive part divided by g as probabilities on the corresponding axes, assigning leftover weight to one axis. At most three settings suffice. This is expected Fisher information with the random choice recorded.

## SM2880C · PROVED · One filled direction
Take A=diag(a,0) in its eigenbasis. Assume h>0. Put x=S11, z=S22, v=Y22, l=v−zd/s, b=az, e=r−a(1−z), T=s+a(1−2z). Write F for a fixed count matrix and C for the matrix from number sectors alone. Then F=C+wwᵀ for some w by the conditional binary split. Set k=as(1−2z)/(zx). We claim

    T(C−H) ≤ k llᵀ,
    T(F−H) ≤ 4h I + k llᵀ,       k‖l‖² ≤ (T−s)g.

Indeed on unit u evaluate all linear forms there. Write b'=av, e'=av−d and Q=b'²/b+e'²/e. Expanding the three probabilities yields TC=Q−(eb'−be')²/(be)≤Q. The square completion SS2875C after cancellation gives

    Q−T d²/(sr) = k l² − a(1−2s−a(1−2z))x(d−sr l/x)²/(s²er).

Since H(u)=d²/(sr) this proves the first inequality. SS2875B gives TF≤4h+Q by dropping its nonpositive term and bounding counts by SLD. Finally SS2875C bounds s²l(u)² by 4hzx for every unit u. Taking the supremum proves the last inequality.

## SM2880D · PROVED · Sharing the budget
Let P project onto the positive eigenspace of F−H. If nonempty choose the first unit vector of its orthonormal basis parallel to Pw when nonzero, otherwise arbitrary. On this vector use the second bound in C. On every remaining vector the conditional rank-one term vanishes, so use the first. Summing gives

    T tr (F−H)₊ ≤ 4h + k‖Pl‖² ≤ 4h+(T−s)g = Tg.

The same conclusion is trivial for empty P. This step avoids spending the full directional allowance separately on three coordinates.

## SM2880E · PROVED · All fillings
At A=aI use b=a(a+s), e=(1−a)(1−a−s) and T=2a(1−a)+(1−2a)s≥s. Then Q/T=d²/[(a+s)(1−a−s)]≤H. The sector matrix satisfies C≤H and F≤H+(4h/T)I. As F−C has rank at most one, the positive space of F−H has dimension at most one, proving B's test. The empty vertex is immediate. For general A independently round its eigenvalues to zero or a preserving their means. Endpoint density matrices average exactly by SS2875D, with the same weights for every diameter. Fisher information of the fixed counts is bounded by the average of the vertex matrices by scalar Cauchy in each cell and direction. Mix their dominating empty designs, then compress by B. Singular B with s>0 has g=0 and directional SS2875D already implies F≤H. Null cells have zero slopes by positivity.

## SM2880F · NUMERICAL · Checks
[Exact checks](checks/control.py) verify the sector identity and square cancellation on rational arguments and the full vertex coefficient. The first check rejected a missing factor s in the denominator of the subtracted term. Restoring the full sector baseline H resolved it. These checks do not establish the operator inequalities. [Output](experiments/control.txt).

## SM2880G · NO-GO · Operational boundary
Any recorded random schedule of filled two-output counts on the fixed transfer is dominated at the mixed center by one empty schedule of at most three bases by averaging and B. All local Fisher directions are covered simultaneously. Under DS2877B–C the alternative commands have identical vector costs. This excludes strict improvement of any Loewner-monotone Fisher objective over optimized empty designs there. The two schedules need not use the same axes. No claim of statistical simulation, unknown-plant dominance, finite risk ordering or collective optimality follows. Away from the center the rank-one diameter identities require a different argument.
