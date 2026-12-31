from fractions import Fraction as F
r=F(3,10)
def floor(k):
    return 1/(1+(98667+6*k)*r*r/40)-F(2,10**7)
assert floor(258)>F('.004415')>floor(259)
# On a transverse three-pair word, each fixed first rail has four terms.
a=4*F(1,4)/20
assert a==F(1,20)
assert a*a==F(1,400)
assert r*r/2>r*r/(4*(1-r*r/2))
assert r*r/(4*(1-r*r/2))==F(9,382)
assert F(1,800)*(r*r/2-F(9,382))>F(2,10**5)
print('258 scheduled coherent cuts excluded; 259 inconclusive at coarse threshold')
print('two-use relative second harmonic 9/200; classical upper 9/382')
