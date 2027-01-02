# Experiments
Local 2816 experiments for inverse response. Read after design. Regenerate 2815 and compare python3 -I -S -B checks/control.py with experiments/control.txt from phase root.

## Command format
Use the lines after the header beginning with h j in [control.txt](control.txt). These are Bernstein controls, distinct from the power coefficients of the target in 2815. For normalized forward time 0<t<1 set y=128(1−t), h=floor(y), x=y−h. Take the 21 four-vectors at index h, in increasing j, divide by 2³² and repeatedly replace each adjacent pair (a,b) by (1−x)a+xb until one vector remains. Outside the interval command zero. Pair adjacent real components into two complex amplitudes. Pass the command through the actuator of [the law](../LAW.md) before constructing the skew generator as in [2815](../../phase-2815-drive-table/experiments/). The post-window output is part of the error budget. This is a theoretical model with exact arithmetic and timing.

[Output](control.txt) from [script](../checks/control.py). No sampled data.
