# Checks
Local 2831 checks for planes. Read after design. Rational certificate based on 2830. Compare python3 -I -S -B checks/control.py with experiments/control.txt from phase root.

[Exploratory alternating solver](search.py) runs with python3 -I -S -B search.py here. Default 28 free coefficients, Python binary64, no random seeds. Other lengths may be given as a positional integer. Only the rounded default witness in control.py is used for certification.

Run python3 -I -S -B control.py here. Exact rational control. Compare [output](../experiments/control.txt).
