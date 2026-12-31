from fractions import Fraction as Q
a=Q(3,4)
def gap(d,r):
    return 4*a*(1-a)/((r+2)**2*d*d*(d+1)**2)
assert gap(2,0)==Q(1,192)
for d in range(2,101):
    assert (d-1)*(Q(d*d,d*d-1)-1)==Q(1,d+1)
    for r in range(12):
        assert gap(d,r)*(r+2)**2*d*d*(d+1)**2==4*a*(1-a)
p2=Q(1,4)
eps=Q(1,10**12)
lo=(p2*(1-eps)-2*eps)**2/(p2*(p2+eps))
hi=1-gap(2,0)+eps/p2
assert lo-hi>Q(52,10000)
print('vacuum gap',gap(2,0),'finite aperture separation above 0.0052')
