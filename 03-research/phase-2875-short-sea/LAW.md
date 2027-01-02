# Weak capture orders the two-output experiments at the midpoint
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2874-7](../phase-2874-matched-sea/LAW.md), [profile certificate](../phase-2824-ray-counts/LAW.md). The contraction test removes reflection symmetry. Priority open.

## SS2875A · CONDITIONAL · Experiment
Use MS2874A with arbitrary complex two-row K, KK* ≤ aI, a=4/5. Write u±=Kf±, A=KFK* for the occupied half-line projector F. Mix the gauge-invariant quasifree states with covariance A+u±u±* using probabilities (1±y)/2. Compare midpoint SLD Fisher information J with J0 for A=0 at fixed K. Put S±Y=u±u±*, s=tr S, d=tr Y, h=det S. Assume 0<s≤(1−a)/2. At zero capture both scores vanish.

## SS2875B · PROVED · Blocks
Rank one or less gives det Y=−h and tr(adj S Y)=0 by expanding both determinants. Put C=A+S. Wick gives double weight b=det C−h after averaging, vacuum e=1−tr C+b and single block M=C−bI in a one-particle convention. At zero, slopes are b'=tr(adj A Y), e'=b'−d and M'=Y−b'I. Thus T=tr M=1−b−e and det M=h+be with derivative q=b'e+be' (the omitted term at y is −hy²).

Write M=(TI+m·σ)/2 in Pauli coordinates. Solving ML+LM=2M' with L=lI+w·σ gives w=(m'−lm)/T and l=(TT'−m·m')/(4 det M). Hence tr M'L=(|m'|²+q²/det M)/T, with |m'|²=d²+4h by the eigenvalue gap of Y. Adding scalar scores and expanding yields

    T J = 4h + b'²/b + e'²/e − h q²/[be(h+be)].

Use this for b,e>0. At A=0 the double block is absent, M=S, q=0 and J0=4h/s+d²/[s(1−s)]. If S has rank one, Y is supported there and the same formula follows from the Bernoulli score.

## SS2875C · PROVED · One occupied direction
Diagonalize A=diag(a,0). Set x=S11, z=S22, v=Y22, r=1−s, l=v−zd/s. Then b=az, e=r−a(1−z)>0, T=s+a(1−2z), b'=av. For xz>0 one has s²l²≤4hzx. Indeed Y=S^(1/2) H S^(1/2) with H a contraction on the support by −S≤Y≤S. The normalized columns of the square root have squared overlap 1−h/(xz). Their projector difference has eigenvalues ±√(h/(xz)) by trace and squared trace. Pairing with H bounds |v/z−(d−v)/x| by twice that root.

Direct expansion gives

    T J0 − 4h − av²/z − (d−av)²/e
    = a [ (1−2s−a(1−2z)) x (d−sr l/x)²/(s²er)
          + (1−2z)(4hzx−s²l²)/(szx) ] ≥ 0.

The remaining correction in B only lowers J. If x=0 the sea is an independent spectator. If z=0 the score is d²/[(a+s)(1−a−s)] ≤ J0 since the denominator increases by a(1−a−2s).

## SS2875D · PROVED · Entire operator interval
At A=aI, b=a(a+s), e=(1−a)(1−a−s), b'=ad, e'=−(1−a)d. Substitution in B gives J≤4h/T+d²/[(a+s)(1−a−s)] since T=2a(1−a)+(1−2a)s≥s. This is at most J0, strictly below for s<.1 and Y nonzero.

For general A diagonalize it and independently round each eigenvalue to a or zero preserving its mean. Every vertex is physical since A_vertex+2S≤(a+2s)I≤I. Each endpoint density is separately affine in those eigenvalues by the determinant and single-block formulas. Thus averaging reproduces both state and slope. The score is convex in this pair as the supremum over Hermitian L of 2 tr ρ'L−tr ρL² (complete the square about the SLD on the common support). Consequently J≤J0 with strict inequality for positive definite A, s<.1 and Y nonzero by the full vertex weight det A/a².

## SS2875E · NUMERICAL · Aperture certificate
[Replay](checks/control.py) uses RC2824C with its per-entry padding, giving tr V*V<.249 for the two central columns. The unitary switch to f± preserves this sum. Even allowing an extra row operator of norm ≤.000365 on the exterior under the same total cap, √(2s)≤√(.8·.249)+.000365√2 by the Hilbert–Schmidt triangle inequality and orthonormal inputs. The rational upper bound .895·.499+.000365·1.415 squares below .2. The [810 formal substitutions](experiments/control.txt) check C only as algebra. The first replay rejected an extra factor s in the second denominator at s=.01,z=.001,d=−.01,v=−.001. Expansion corrected it before closure.

## SS2875F · NO-GO · Matched advantage
On this aperture no passive two-output receiver improves the optimized midpoint score by adding the sharp sea. Taking suprema preserves the weak ordering for identical feasible sets. This does not compare fixed count bases or finite binary success. The long-window example of 2874 is outside the guaranteed short-window certificate.

## SS2875G · OPEN · Readout
Can the same sea improve a fixed occupation readout where coherences cannot be analyzed? Compare all four probabilities at fixed rows before optimizing a terminal basis.
