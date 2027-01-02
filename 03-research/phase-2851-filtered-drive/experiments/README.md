# Experiments
Deterministic output and command data after checks.

## Command decoder
In control.txt skip the first nine lines including the header. For normalized forward time t in [0,1], use h=floor(160(1−t)) capped at 159, x=160(1−t)−h. Sum the four real columns times x^j, j=0,…,16, and divide by 620·2²⁴ to obtain the real and imaginary parts of the two complex unmodified command components U(t). **Required ramp:** for 0≤t<w=83/(256·160), use (t/w)U(w) instead. Use zero outside [0,1]. Apply this command before the common first-order filter described in the [law](../LAW.md). The 2850 drive and this command are different signals.

[Output](control.txt) from [script](../checks/control.py). No sampled data.
