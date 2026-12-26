# Reproduction programs

Begin with the [design](../DESIGN.md). This folder holds local calculations derived from the 030 and 031 models. No external scripts or measured inputs.

## Run order

Reviewed Python 3.9.6 standard-library code. From the phase directory run

~~~
python3 -I -S -B -W error checks/nine.py
python3 -I -S -B -W error checks/marginals.py
python3 -I -S -B -W error checks/calibration.py
python3 -I -S -B -W error checks/converse.py
~~~

1. [nine.py](nine.py) reproduces the 030–031 open-chain templates, the eight-way frozen lookup, rejection cross term, 36 cubic brackets, two blind directions and relative-phase controls.
2. [marginals.py](marginals.py) checks the spectral covariance and two Fourier shifts by polynomial quadrature.
3. [calibration.py](calibration.py) checks positive completions on the printed rows and constructs the distinct randomized lookup on the same raw cells.
4. [converse.py](converse.py) computes the signed raw contrast and the bound from all pairs of cells. This last loop is quadratic in the internal count.

All inputs, including the fixed lookup and rational certificates, are embedded. No random sampling, external libraries, file reads or network. See [the output list](../experiments/) and the memos for precision and the separate exploratory search.
