from fractions import Fraction as F
for n in range(1,6):
    r=n+1
    def a(i,p,b):
        return complex((i*p+b)%5-2,(i+p*b)%3-1)
    def u(p,b):
        return sum(complex(i,-1)*a(i,p,b) for i in range(r))
    def norm(z):
        return z.real**2+z.imag**2
    left=sum(norm(sum(u(p,b).conjugate()*a(i,p,c) for p in range(r)))
             for i in range(r) for b in range(n) for c in range(n))
    right=sum(u(p,b).conjugate()*a(i,p,c)*a(i,q,c).conjugate()*u(q,b)
              for i in range(r) for b in range(n) for c in range(n)
              for p in range(r) for q in range(r))
    assert left==right and left<2**40
for h in range(2,41):
    d=2**h
    for j in range(h):
        k=2**j
        assert (d//(2*k))*F(k,2*d)+F(2*(d-1),3*d)<1
s=F(1,4)
assert 2*s/(4*s+F(3,2))==F(1,5)
print('5 stack identities, 819 block budgets and endpoint passed')
