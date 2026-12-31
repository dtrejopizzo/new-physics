# CLOSED · Zero local loss with an exact positive recovery cost
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1433-2](../phase-1433-graded-information/) at the distinction between local inference and recovery. Follow [803](../phase-803-quantum-record-recovery/) in using full predual norm, twice trace distance for matrices.

## FR1434A · NO-GO · Center sufficiency
Let 0<z<1 and 0<R<√(1−z²). For θ=(x,y), ||θ||≤R, output a fair classical flag s=±1 and conditional qubit

    ρ_s(θ)=(I+xX+yY+s z Z)/2.

Restrict to the common qubit algebra, forgetting the flag. The restricted state is ρ₀(θ) with no Z term. Both algebras are invariant under the qubit phase rotations of 1433. For every unit direction n in the transverse plane the centered score at zero is n₁X+n₂Y in both experiments. Indeed its anticommutator with each density divided by two gives the derivative, and its square is I. Thus variance Cauchy and measuring this score give J=1 in both. Their entire closed Fisher regions coincide by 1433. Even every pairwise norm distance is preserved, since the conditional differences are identical. Nevertheless B below gives strictly positive uniform recovery error.

## FR1434B · PROVED · Sharp recovery frontier
Minimize over all completely positive trace-preserving reconstructions from the restricted qubit to the flagged states, with a single map for the disk. The minimum worst full norm error is

    min over 0≤t≤z of √[(t−z)² + R²(1−√(1−t²))²].

To prove the converse, average any channel over rotations about Z on input and output and conjugation by X accompanied by output flag exchange. This compact symmetry group preserves the target family, disk and norm. Convexity ensures no increase in worst error. Classical output blocks are CP maps. The plus block sends the input diagonal matrix units to diag(a,b), diag(c,d) respectively, and the upper off-diagonal unit to k times itself by rotation covariance. The minus block follows by X exchange. Hence a+b+c+d=1, all four nonnegative, and |k|²≤ad by positivity of the corresponding Choi minor.

On the disk both flags have mass one half. The plus conditional longitudinal component is t=a+c−b−d, the minus component its negative, and the complex transverse multipliers are 2k and its conjugate. Thus

    2|k| ≤ 2√[(a+c)(b+d)] = √(1−t²).

Full norm of a qubit difference is the Euclidean Bloch distance by its two eigenvalues. Summing weighted errors gives the displayed lower bound at radius R. Negative t cannot improve on |t| and t>z cannot improve on z. Conversely use the diagonal Kraus matrix diag(√((1+t)/2),√((1−t)/2)) for plus and its X conjugate for minus. Their squares sum to identity and the bound is attained at every radius for that t. No estimator depending on θ is used.

The unique minimizer lies strictly between zero and z and solves

    z=t+R² t(1/√(1−t²)−1).

This follows by differentiation of squared error as the right side increases strictly from zero to a value above z at t=z. In particular the error is strictly positive. If recovery must fix the central state, twirling still preserves this condition and t=z is forced. The optimal error then becomes R(1−√(1−z²)), attained by the same diagonal channel. At R=2/5 and z=78/125 the unrestricted optimizer is 3/5 and full norm error lies between 0.0835 and 0.0836 by [exact arithmetic](experiments/local.txt).

## FR1434C · PROVED · Entropy and extension
For radius r, the relative entropy drop from the point to its center upon restriction is

    g(√(z²+r²))−g(z)−g(r),
    g(u)=((1+u)log(1+u)+(1−u)log(1−u))/2.

Diagonalizing the qubits gives the entropy terms. The log of the center is diagonal, with unchanged expectation as the transverse signal varies. The fair flag terms cancel. The expression vanishes at r=0 and is strictly increasing for positive r because its derivative is r times the difference of atanh(u)/u at √(z²+r²) and r, and this function increases by its positive power series. Thus entropy detects what the center score projection misses.

Tensor both sides with any common fixed faithful normal spectator state, including on a type III factor. Appending it and restricting away from it are normal channels. Any extended recovery induces an original recovery by appending the spectator then discarding it at output, so contraction gives the same lower bound. Tensor the optimizer with identity for the reverse inequality by norm preservation under adjoining a fixed state. The Fisher regions likewise agree with their originals by slicing every effect with the spectator state. This extension uses an independent spectator and does not settle interacting type III recovery.

The counterexample concerns only center tests. At nonzero radius r the radial scalar score norm squared is 1+r²/(1−z²−r²) in the full model and 1+r²/(1−r²) after restriction, by the qubit score calculation in [1412](../phase-1412-spectator-access/FINAL-MEMO.md). Hence it does not refute the four-point quantum-output question in 803. Next attack that test for genuinely coupled systems. All gates OPEN.
