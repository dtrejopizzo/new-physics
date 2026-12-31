from fractions import Fraction as Q
def values(k,e):
    p=Q(2,3)**k
    n=3**k
    assert e<=p/5
    u=(1-e)*p+e/n
    l=p*(1-e*(1-Q(1,n)))
    t=p-e*(1-Q(1,n))
    assert 3*e<=1-e and 4*e<=t
    assert u-t==e*(1-p) and l-t==e*(1-Q(1,n))*(1-p)
    return u,l,t
u,l,t=values(1,Q(1,8))
assert (u,l,t)==(Q(5,8),Q(11,18),Q(7,12))
assert l-t-Q(2,200)==Q(4,225)
print('trine uniform local total',u,l,t,'ancilla gain',l-t)
for j in range(8,1001):
    e=Q(1,j)
    k=1
    while Q(2,3)**(k+1)>=5*e:
        k+=1
    u,l,t=values(k,e)
    assert e-Q(15,2)*e**2<u-t<=e-e**2
print('993 tensor choices passed')
