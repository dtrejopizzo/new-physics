# Bibliography

Read after the [design](../DESIGN.md). 26 December 2026. Rehashed the [Google Storage quant-ph index](../../../05-meta-and-planning/20-GOAL.md). Title and abstract screens returned 21 postmeasurement or incompatibility-witness hits, 7 uncertainty and discrimination or joint-measurement proximity hits, 5 optimality-condition hits and 14 fermion and trace-distance or discrimination hits, overlapping. Queries below. Public search for dominated kernels, POVM commutants and joint measurement led to [Pellonpää](https://arxiv.org/abs/1308.3154), [Branciard](https://arxiv.org/pdf/1304.2071), discussion around equations 9–10 and the subsequent equal-spectrum restriction, and [Lu and Wang](https://arxiv.org/abs/2008.08888). Compare [GNX1](../../../02-foundations/SIGN-LAW.md) and its original screen. The joint error and Fisher literatures are competing formulations. This phase makes no priority claim.

Regex on whitespace-collapsed lowercase title and abstract, one hit per record per line.

```
post.?measurement information|incompatibility witness
uncertainty relation.{0,30}(discrimination|recoverability|joint measur)|discrimination.{0,30}uncertainty relation
(optimality conditions|holevo.yuen|yuen.kennedy).{0,100}(discrimination|quantum measurement)|discrimination.{0,90}optimality conditions
fermion.{0,80}(distinguishability|state discrimination|trace distance)|trace distance.{0,80}fermion
```

## Equivalence check after derivation

Cyril Branciard, [Deriving tight error-trade-off relations for approximate joint measurements of incompatible quantum observables](https://arxiv.org/pdf/1312.1857), v1, 2013, [Physical Review A 89, 022124 (2014)](https://doi.org/10.1103/PhysRevA.89.022124), sections III–IV, equations (41)–(42). For the coherent tests take ideal involutions exchanging the reference with each fluctuation vector, extending by identity on the perpendicular complement. Their means are zero, variances one and commutator parameter $|\Im c|$. With a common dilation of the signed readouts, squared RMS errors on the reference are $2-2v_j$ by expansion. Hence the equal-spectrum error factors $\epsilon_j\sqrt{1-\epsilon_j^2/4}$ are $\sqrt{1-v_j^2}$. Substitution in (42) gives the same upper boundary as AK2. Indeed put $v_j=\cos\theta_j$ on the positive quadrant and $|\Im c|=\sin\gamma$ with all angles in the first quadrant. At equality on the efficient arc $\theta_1+\theta_2=\gamma$ and maximizing the weighted cosines gives (2). The earlier inequality and [GNX1](../../../02-foundations/SIGN-LAW.md) rule out standalone priority for this arc. The involutions encode fluctuation directions, not a measurement of the original unbounded operators. This comparison does not establish priority for the physical source controls.

## AK5 control screen

In the same 141676 quant-ph records the intersection of `chirped gaussian|hermite.gauss|kinetic.energy distribution|hermite.gaussian` with `discriminat|uncertainty relation|state distinguish|random access code|decision` returned 1107.3257, 1205.2329, 2601.16952 and 2608.01765 (case insensitive title plus abstract, title triage). Public searches combined chirped Gaussian state discrimination, Hermite modes, energy distribution, position momentum random access codes and Nature electron mode sorting. Nearby articles include [inelastic electron scattering](https://www.nature.com/articles/s42005-023-01300-2) and [Laguerre-Gaussian sorting](https://www.nature.com/articles/s41467-019-09840-4). These are implementation leads only. No claim of a working device, exhaustive priority search or a novel universal law. The canonical example already follows by specializing established sign geometry. A separate publication would require a distinct contribution and editorial review.
