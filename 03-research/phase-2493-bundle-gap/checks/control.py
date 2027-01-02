from fractions import Fraction as F
def mul(a,b):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*b)] for r in a]
def mat(f):
    return [[f(i,j) for j in range(3)] for i in range(3)]
a,b=[mat(lambda i,j:int(i==k)-int(j==k)) for k in (0,1)]
assert sum((x-y)**2 for r,s in zip(mul(a,b),mul(b,a)) for x,y in zip(r,s))==6
for n in range(4,65):
    z=F(1,n*n)
    c=2*z/(2+z)
    s=mat(lambda i,j:(z+(1-z)*(i==j))/3)
    for k in (a,b):
        u,v=mul(s,k),mul(k,s)
        assert mat(lambda i,j:c*(u[i][j]+v[i][j])/2)==mat(lambda i,j:z*k[i][j]/3)
        assert -c*c*sum(mul(u,k)[i][i] for i in range(3))==4*c*z/3
count=0
for q in range(2,20):
    for m in range(2*q):
        for n in range(2*q-m):
            seen={}
            for h in range(m+1):
                for j in range(n+1):
                    key=q*j+(q-1)*h
                    if key in seen:
                        assert (m,n,h,j,seen[key])==(q,q-1,q,0,(0,q-1))
                    seen[key]=(h,j)
                    if m>=3 and 0<h<m:
                        assert 2*m+2*key>=2*q+4
                    count+=1
print('61 rational matrices, sector assignments',count)
