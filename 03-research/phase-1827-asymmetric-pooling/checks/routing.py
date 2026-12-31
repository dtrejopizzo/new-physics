from pathlib import Path
scope={}
source=Path(__file__).with_name('regular.py')
exec(compile(source.read_text(),str(source),'exec'),scope)
globals().update({k:v for k,v in scope.items() if not k.startswith('_')})
A=plus(base,cross)
def make(lo,r):
    G,K=gram(64*(1-lo)/lo)
    inv(plus(K,[[F(i==j,200) for j in range(3)] for i in range(3)]))
    B=plus(plus(G,K),[[F(i==j,100) for j in range(3)] for i in range(3)])
    T=plus(A,B,-1)
    inv(T)
    return [[inv(A),inv(plus(B,T,r))]]*2
def evaluate(M,u,v):
    row=lambda t,n:[comb(n,i)*t**i*(1-t)**(n-i) for i in range(n+1)]
    return mul(mul([row(u,len(M)-1)],M),list(zip(row(v,len(M[0])-1))))[0][0]
def box(lo,hi,r):
    U=make(lo,r)
    a=inverse(7)
    M=mul(mul(a,[[poly(lo+(hi-lo)*F(i,8),F(j,16),U) for j in range(8)] for i in range(8)]),list(zip(*a)))
    u,v=F(2,3),F(3,7)
    assert evaluate(M,u,v)==poly(lo+(hi-lo)*u,v/2,U)
    count=check(M,4)
    assert count>0
    return count
def triangle(k):
    U=[[inv(A)]*2]*2
    M=mul(mul(inverse(14),[[poly(1-d,k*d*F(j,8),U) for j in range(8)] for d in [F(15-i,250) for i in range(15)]]),list(zip(*inverse(7))))
    u,v=F(2,3),F(3,7)
    d=F(3,50)*(1-u)
    assert evaluate(M,u,v)==poly(1-d,k*d*v,U)
    count=check(M,4)
    assert count>0
    return count
print('triangle',triangle(6))
last=940
for l,h in [(940,950),(950,960),(960,970),(970,980),(980,985),(985,990),(990,995),(995,999),(999,1000)]:
 assert l==last and h>l
 last=h
 print(l,h,box(F(l,1000),F(h,1000),F(1,3)))
assert last==1000
assert F(197+1,200)==F(99,100) and F(59+1,200)==F(3,10)
assert 200*4-197-59-2==2*271
print("triangle and nine strips, off-grid values and example ranks OK")
