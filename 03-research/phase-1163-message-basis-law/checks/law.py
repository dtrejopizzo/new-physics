from fractions import Fraction as Q
a=Q(3,4)
for m,r in enumerate((Q(2,5),Q(8,11),Q(1)),1):
    c=Q(m,3)
    assert c/(a+(1-a)*c)==r
n=100000
d=Q(4,10**7)
lo=4/(n*Q(3,16)*Q(2,5)/(1-Q(1415,10000))+2000)-d
hi=Q(64,3*n)+d
print(lo,hi)
assert lo>Q(370,10**6) and hi<Q(214,10**6)
for p in (2,3,5,7,11,13):
    lines=[{(j,k*j%p) for j in range(1,p)} for k in range(p)]+[{(0,j) for j in range(1,p)}]
    assert len(set.union(*lines))==p*p-1
    assert all((a*d-b*c)%p==0 for line in lines for a,b in line for c,d in line)
print('six prime partitions and commutation checks OK')
