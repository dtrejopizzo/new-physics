# Exact output

Read the [program](../checks/) before its [output](action.txt). Dimensionless quantities. No simulated inputs.

## Discovery

[search.py](../checks/search.py) solves the normal equations for squared error against one on [0,a] plus 10⁻⁶ times full squared norm on the positive half-line, in the basis exp(−y)y^i/i!. Moments use integration by parts. Run python3 -I -S -B search.py in the checks folder to regenerate [coefficients](search.txt) with 170 decimal digits of working precision. The original exploratory grid had 501 points and is not a certificate. Initial trials at penalty 10⁻⁷ and (degree count, a) of (32,16), (48,24), (64,32), (80,40) had approximate normalized energies 1.1864, 1.1219, 1.0901, 1.0713. Increasing the penalty permitted the 44-stage example. Only the embedded integers and exact inequalities in the check support the claim.
# Exact output

Read the [program](../checks/) before its [output](search.txt). Dimensionless quantities. No simulated inputs.
