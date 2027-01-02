from fractions import Fraction as F
e=F('.000272')
b=F('.8')*F('.06698')
assert b==F('.053584') and (F('.64')+e)*e>F('.000173804')
a=F('.000423')
assert F('.448')**2>F('.2') and 3*((2*F('.448')+e)*e)**2<a*a
assert b-a>F('.05316')
n=16666
risk=(3*(F('.3')+8*e)/n+a*a)/b**2
assert 6*n<=100000 and risk<F('.139')**2
print('shots',6*n,'floor',b-a,'risk',risk)
