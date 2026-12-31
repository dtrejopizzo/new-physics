from fractions import Fraction as F
# Both signs follow from pi < 4. Kernel error at most 1/24.
err=F(1,24)
assert F(2,3*4)>2*err
assert (F(1,2)-err)/4>F(1,9)
assert (F(1,2)-err)>err
print('Normalized parity gap >',F(1,6)-2*err)
print('Unscaled top >',(F(1,2)-err)/4)
