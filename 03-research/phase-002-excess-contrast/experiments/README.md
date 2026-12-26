# Excess occupation calculations

Read the [protocol](../DESIGN.md) first, then [checks](../checks/). This directory holds only phase-specific calculations and their outputs. No external measurements or data supplied.

**NUMERICAL E5.** [Run on 2026-12-12](contrast.txt) from [the local script](../checks/contrast.py) with the [fixed protocol](../DESIGN.md). All 16 amplitude comparisons passed within 0.00002 and gate norms within 1e-10. At N = 128 the dimensionless increments for the midpoint input are 0.9940711 and 0.0000151. For the fixed input they are 0.0000099 and 0.2395358. The mixed-state ceiling 0.0078125 is an analytic control. No errors or tolerance changes. Printed precision describes the output format. The resolution test is not a certified quadrature error bound.
