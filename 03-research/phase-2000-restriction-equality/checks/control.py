from fractions import Fraction as Q
b,g,s,d=Q(3,5),Q(4,5),Q(1,2),Q(1,4)
assert b*b+g*g==1 and 0<d<s<g
err=s*(1-g)/2
assert err==Q(1,20)
norm2=s*s+d*d*b*b
assert (s+2*Q(11,1000))**2<norm2<(s+2*Q(12,1000))**2
print('reference preserving error',err,'decision gap in (11/1000,12/1000)')
for n in (2,10,100,1000):
    r=1-Q(1,n)
    # Equal unit lengths, imaginary overlap -r.
    block=2-2*r
    assert block==Q(2,n)>0
    print(n,block)
