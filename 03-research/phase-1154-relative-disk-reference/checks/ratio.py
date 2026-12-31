from fractions import Fraction as F
assert 2*22**2 <= (80-48)**2
g=F(1,48)
assert g+(g+2)/256 < 2*g
# exact rotation 3/5+4i/5 on an oblique readout
def rot(z):
    x,y=z
    return ((3*x-4*y)/5,(4*x+3*y)/5)
def read(z):
    x,y=z
    return (2*x+y+7,3*y-x-2)
def diff(z):
    return tuple(a-b for a,b in zip(read(rot(z)),read(z)))
r=(F(3,4),F(1,4))
d,e,f=map(diff,[r,rot(r),rot(rot(r))])
assert all(a+c==F(6,5)*b for a,b,c in zip(d,e,f))
x=tuple((a-b)/2 for a,b in zip(r,rot(r)))
assert diff(x)==tuple((a-b)/2 for a,b in zip(d,e))
print('recurrence, ratio coefficients 1/2 -1/2, perturbation constants OK')
