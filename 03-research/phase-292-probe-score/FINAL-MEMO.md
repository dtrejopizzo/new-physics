# CLOSED · A separating statistic with a remaining shot gap

## Record check

[291-1](../phase-291-lossy-probe/FINAL-MEMO.md) reopens for trusted trials. [Search](bibliography/). Priority OPEN.

## PSC1 · PROVED · Real inertia certificate

In even parity let J exchange complementary words with signs + for e1,23 and e3,12 and − for e2,13 and vacuum,full. By [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md) every pure even Gaussian amplitude z satisfies zᵀJz=0. For real symmetric H suppose H−αJ≤cI and H+αJ has at most one eigenvalue above c. Choose global phase so the imaginary part y is orthogonal to a real top eigenvector of the latter. Writing z=x+iy gives xᵀJx=yᵀJy. Thus the bounds on x and y add to z*Hz≤c for normalized z. Check odd parity directly and use the pure Gaussian decomposition in GW1.

## PSC2 · PROVED · Rank-one receiver

Use LPR1 with d=4/5 uniform, s=49/100. Randomize vacuum and occupied source equally. On one detected charge measure real symmetric W by terminal rotation and score its eigenvalue. Otherwise score zero. In units of 1/100000 the diagonal in e,1,2,3 order followed by entries e2 and 13 (other off-diagonals zero) is

    vacuum     1387  28778  −3771 −24365  −8960  14976
    occupied −30290 −68021    −36  28020  −8960 −46209

Let H sum both pulled-back scores before dividing by two. The [rational certificate](checks/score.py) verifies PSC1 with α=.1745 and c=−.0004, and both W have norm below one. Every convex Gaussian has mean at most −.0002. On (6|e1>+5|12>+6|23>)/√97 the mean exceeds .00118 and second moment is below .0452.

Encode words by bit weights 1,2,4,8. For e occupation h and m occupied complementary modes set q=1−d and z=sh or 1−s+sh respectively. Diagonal weights are zd q^m on e and d q^(m−1)(1−dz) per occupied complementary mode by LPR1. For swapping 1 and 3 the latter coefficient applies with fermionic sign from mode 2. For swapping e and 2 the coefficient is d√s times q per common occupied complement orbital, with sign from mode 1. Indeed the splitter multiplies e coherence by √s for either input occupation by linear rotation of the creation operator with zero source first moment. Common lost orbitals must coincide. These swaps preserve the population on each mode pair, giving the listed blocks. The code counts negative pivots of cI minus each test matrix by congruence elimination with nonzero pivots. Squaring W before pullback gives the second moment. [Receipt](experiments/score.txt).

Parameters were selected after exploration. Optional explore() uses binary64 projected subgradients for design only. A preliminary implementation miscounted common lost orbitals for e swaps and its larger apparent separation was discarded. The certified exponent m−1+h counts common orbitals in either ordering. An initial reciprocal check used the wrong sign for the null mean and failed before correction.

## PSC3 · CONDITIONAL · Finite test

For independent trusted trials with score X form the product of (1+uX)/(1−.0002u), u=.015. Reject the Gaussian null at product ≥20. Its null expectation is at most one, giving error ≤.05. Under the target, 1/(1+uX)≤1−uX+u²X²/(1−u). The certificate bounds the expected reciprocal factor by 1−.00001. Hence miss probability is at most 20 exp(−N/100000), below .05 at 600000 trials (the exponential series through degree 15 gives exp(6)>400).

## OPEN

This sufficient budget is six times the cap. It is no lower bound. Optimize the reciprocal test directly including nuisance calibration. No hardware validation or contextuality conclusion.
