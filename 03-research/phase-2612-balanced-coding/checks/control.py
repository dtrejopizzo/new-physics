from fractions import Fraction as F
for t in [F(0),F(1,8),F(1,5)]:
    u=t*t
    l=1/(2-u)
    a=(1+l)/2
    f=lambda x:x/(1-u*x)
    law=[(1-a,0),(a/2,l/a**2),(a/2,l*l/a**2)]
    assert sum(w*x for w,x in law)==l
    C=sum(w*f(x) for w,x in law)
    E=1/(2*(1-u))
    assert E==f(l)
    assert C-E==sum(w*u*(x-l)**2/((1-u*l)**2*(1-u*x)) for w,x in law)
    assert (C>E)==bool(t)
    print(t,l,'gain',(C-E)/(2*E),'erasure',1-E/C)
assert (C-E)/(2*E)==F(1483,301840)
assert 1-2*E/(C+E)==F(1483,303323)
assert 1-E/C==F(1483,152403)
gap=(C+E)/2-(F(25,48)+F(1,1000))*(1+F(1,2400))
assert gap>0
print('uniform variance certificate gap',gap)
