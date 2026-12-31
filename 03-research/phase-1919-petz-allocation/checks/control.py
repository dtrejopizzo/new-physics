from fractions import Fraction as Q
c=[Q(3,5),Q(2,5)]
z=[Q(4,5),Q(0)]
h=[Q(3,5),Q(1)]
assert all(a*a+b*b==1 for a,b in zip(z,h))
def loss(order):
    residual=[c[j]-c[i]*h[j]/2 for j,i in enumerate(order)]
    assert min(residual)>0
    return sum(residual)/4
p=loss([0,1])
s=loss([1,0])
assert (p,s)==(Q(31,200),Q(29,200))
price=c[1]*z[0]/h[0]
assert (c[1]*h[0]+price*z[0])**2==c[1]**2+price**2
assert (c[1]/h[0]+c[0]-c[1])**2>c[0]**2+price**2
assert c[0]*(1-h[0]/2)/2==Q(21,100)
print('Petz',p,'optimal',s,'relative reduction',(p-s)/p)
