# Calibration outputs

Deterministic predictions from [the checks](../checks/), subject to [the design](../DESIGN.md). No measured data.

1. [coupling.txt](coupling.txt) is the stdout of [the central perturbation](../checks/coupling.py). The two final bounds apply to one explicitly attainable decoder. An interval on a calculated upper bound describes that bound, not automatically the underlying optimal quantity.
2. [conditional.txt](conditional.txt) is the stdout of [the converse](../checks/conditional.py). The final lower endpoint bounds every permitted joint rule. The energy-only upper bound uses different calibration constraints.
3. [spatial_control.txt](spatial_control.txt) is the stdout of [the spatial control](../checks/spatial_control.py). The last lines of each block price the words and evaluate a partial replacement.

All probabilities are per incident trigger. Error coefficients refer to worst squared Bloch loss multiplied by incident copy count in the large-sample limit. See [replay instructions](../checks/).

The [interactive comparison](marginals.html) uses MG1 at the equal orbital mixture. Choose the reported weight, compare the two changed rows, then inspect their opposite changes or their sum. The times are one cycle in ps, using rounded JT4 overlaps and double arithmetic only for display. The joint event and minimax coefficient shown alongside the graph are independent of the selected slice. Use the interval programs for verification.
