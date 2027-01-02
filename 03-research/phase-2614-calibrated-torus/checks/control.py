from fractions import Fraction as F
l=F(25,49)
a=(1+l)/2
x,y=l/a**2,l*l/a**2
def costs(t):
    z=t*t
    c=l+a*z*(x-y)**2/(4*(1-z*(x+y)/2))
    early=1/(2-z)
    return max(l,early),(c+early)/2
lo,hi=F(19,100),F(21,100)
M,H=costs(hi)[0],costs(lo)[1]
print('lower gap',H-M,'risk saving lower',1-M/H)
assert H<M
def early(t): return 1/(2-t*t)
d=2*H-early(lo)-l
g=(d-max(l-early(lo),early(hi)-l))/2
print('coupled gap lower',g,'risk saving lower',g/(M+g))
assert g>0
assert 1-costs(F(1,5))[0]/costs(F(1,5))[1]==F(2,1371)
