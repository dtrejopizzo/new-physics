from fractions import Fraction as F
from itertools import combinations
# Entries in units of 1/2 for the circular endpoints and occupied column.
c=[1,1j,-1,-1j]
pairs=list(combinations(range(4),2))
laws=[]
for sign in (1,-1):
    u=[1,sign*1j,1,sign*1j]
    assert sum(x.conjugate()*y for x,y in zip(u,c))==0
    law=[]
    for i,j in pairs:
        w=u[i]*c[j]-u[j]*c[i]
        # Gaussian integer operations within [-2,2], exact in binary64
        law.append(F(int(w.real)**2+int(w.imag)**2,16))
    assert sum(law)==1
    assert all(sum(p for p,ij in zip(law,pairs) if i in ij)==F(1,2) for i in range(4))
    print(sign,*law)
    laws.append(law)
fi=sum((p-m)**2/(2*(p+m)) for p,m in zip(*laws))
assert fi==F(1,2)
q=F('.092')
print('central FI coefficient, example FI, pair ceiling',fi,fi*q*q,q*q/(2*(2-q)**2))
assert fi*q*q>3*q*q/(2*(2-q)**2)
