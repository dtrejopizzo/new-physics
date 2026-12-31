from fractions import Fraction as Q
a,c=Q(3,5),Q(1,2)
assert c*(1-a*a/2)==Q(41,100)
assert c*(1-a/2)==Q(7,20)
for n in (1,4,16,64):
    w=Q(1,2**n)
    assert sum(Q(1,2**i) for i in range(1,n+1))+w==1
    petz=c*(1-a*a*w)
    pure=c*(1-a*w)
    assert 0<pure<petz<c
    print(n,'least Fisher',c*c*a*a*w,'prefix Petz worst',petz,'improved',pure)
