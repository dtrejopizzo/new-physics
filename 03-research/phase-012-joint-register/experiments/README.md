# Joint register calculations

All seven text files are preserved stdout from the [local programs](../checks/) under the documented environment. These are calculations on a sharp ideal sea. None is experimental data. Time is in aperture units unless explicitly converted. Scores and visibilities are per incident copy and dimensionless.

1. [Target](target.txt) contains outward values followed by direct floating checks. Read [JT4](../JOINT-TARGET.md) for tails, precision and preliminary sign tests.
2. [Visibility](visibility.txt) gives the basis supports and raw scores for C, Reserve, the earlier sensitivity choice, Normal and Rim. The earlier off-cap score and failed interval residual check are corrected in [JR8](../BASIS.md).
3. [Search](search.txt) gives the retained 16- and 32-sine optimization path, starting points and rounded arrays. The exploratory nine-sine diagnostics in [JR12](../ALL-PLANES.md) precede these retained starts. The rounding and final digits of the search can depend on floating libraries.
4. [Witness](witness.txt) encloses J independently of optimization convergence. The gate derivative price is dimensionless. Peak and RMS conventions are in [JR14](../ELECTRON-TEST.md).
5. [Outer](outer.txt) includes undecided boxes as well as exclusions. Read the final angle-constrained exclusion separately from the first relaxation.
6. [Direct](direct.txt) gives the time-domain convergence check. It cannot resolve the sign margin of Rim.
7. [Event](event.txt) gives the digital experiment, exact-input comparison and sampling tails. The experiment remains a proposal.

## Nine-mode preliminary screen

To recover the earlier diagnostic from the reviewed [search code](../checks/search.py), run the following from this directory. This substitutes the earlier basis size in the initial block and stops before smoothing and the later embedded 16-mode consistency check. The values are binary64 screens. The printed integer coordinates use a scale of 100,000.

```sh
sed -n '1,343p' ../checks/search.py | sed 's/^N = 16$/N = 9/' | python3 -I -S -B -
```

The separate 12 December 2026 rerun reproduced the saved exploratory output exactly. This invocation is outside the standard replay list.

```text
screen 1 radius 0.07728 B 339.1350
screen 2 radius 0.10616 B 229.3820
screen 3 radius 0.09451 B 251.4307
screen 4 radius 0.10790 B 263.1233
screen 5 radius 0.07320 B 377.5167
integers [[20794, 59037, -59921, -23522, 38507, 8557, 3682, 18948, 3126], [-44454, 31011, -26926, 70941, -20448, -15705, -22615, 6601, 9206]]
refined 0 radius 0.1097830 B 273.6813
refined 1 radius 0.1104703 B 265.3563
refined integers [[27256, 50355, -52553, -42389, 37171, 9022, 15831, 21075, 2206], [-45722, 50161, -34759, 53893, -22173, 4018, -22211, 14138, 8930]]
```
