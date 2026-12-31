from fractions import Fraction as Q
eta=Q('.9')
D2=(eta*Q('.8'))**2
a,b=Q('.001'),Q('.09')
c,d=Q('.091'),Q('.154')
assert Q('.101')*Q('.899')<=c and Q('.81')*Q('.19')<=d
values=(a*(1+c/D2),(1+b)*d/D2,(1+a)*c/D2,b*(1+d/D2))
bounds=[Q(x) for x in ('.00118','.324','.176','.117')]
assert all(x<=y for x,y in zip(values,bounds))
l0,l1,h0,h1=bounds
r=Q('.01')
roots=[Q(x) for x in ('.067','.57','.42','.345')]
for v,w in zip((l0+r*l1,l1,h0,h1+r*h0),roots):
    assert v<w*w
cost=Q('1.415')*(roots[0]+r*roots[1]+r*roots[2]+roots[3])/Q('.98')
print("gain correction cost below",cost)
assert cost<Q('.63')
z=Q('.368')
assert Q(1957,720)*z>1
assert -Q(1,2)+2*z-z*z/2<Q('.17')
assert Q('.658')**2>4*Q('.87')**2*Q('.171')*Q('.829')
print("root saving", (eta*Q('.87')-Q('.63'))/2)
