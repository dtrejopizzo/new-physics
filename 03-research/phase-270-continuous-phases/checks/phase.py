from fractions import Fraction as F
L=list(map(F,['.7982536','.7316516','.939889']))
U=list(map(F,['.798254','.731652','.939890']))
m=F('.51')
a=F(8,3)*(sum(L)/3)**2
b=2*max(U)**2
assert a>b
# bound each contribution from below
t=0
for k in range(3):
    s=sum(L)-L[k]
    p=F(1,3)+F(2,27)*(2*U[k]-s)
    g=F(4,81)*(s*s+sum(x*x for i,x in enumerate(L) if i!=k))
    t+=g/p
assert t>F('1.8342')
assert 98000*m*t>F('1.017')*100000*m*b
assert 98000*m*t>91660 and 100000*m*b<90110
print('CAT2 per pass > 1.8342; 98000 assisted > 91660; 100000 unassisted < 90110')
