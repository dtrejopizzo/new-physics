import random,math,cmath
r=random.Random(278)
def z():return complex(r.gauss(0,1),r.gauss(0,1))
def score(L,F,c,b):
    ans=0
    V=[([sum(x*y for x,y in zip(f,l)) for l in L],f[-2],f[-1]) for f in F]
    for i,(a,x,y) in enumerate(V):
        for d,u,v in V[:i]:
            A,B,C=[j*u-k*x for j,k in zip(a,d)]
            D,E,G=[j*v-k*y for j,k in zip(a,d)]
            h=c[0]*(A.conjugate()*E+D.conjugate()*B)
            k=c[1]*(A.conjugate()*C-D.conjugate()*G)
            l=c[2]*(E.conjugate()*C-B.conjugate()*G)
            p=sum(abs(j)**2 for j in (A,B,C,D,E,G))/2+(h+k+l).real
            if p>1e-16:
                ans+=((2*l+k-h).imag**2/2+1.5*b*b*(h+k).imag**2)/p
    return ans/sum(abs(x)**2 for l in L for x in l)
for n in [4,5]:
 for c,b in [([.7982536,.7316516,.939889],1.16),([.9]*3,1),([.999]*3,1)]:
    top=0
    for rep in range(4):
        L=[[z() for _ in range(n-2)] for _ in range(3)]
        F=[[complex(i==j) for i in range(n)] for j in range(n)]
        s=score(L,F,c,b)
        for t in range(4000):
            a=r.gauss(0,1)*.999**t
            if r.random()<.5:
                M=[row[:] for row in L];H=F
                M[r.randrange(3)][r.randrange(n-2)]+=a*z()
            else:
                M=L;H=F[:];i,j=r.sample(range(n),2)
                u=math.cos(a);v=math.sin(a)*cmath.exp(6.28j*r.random())
                H[i]=[u*x+v*y for x,y in zip(F[i],F[j])]
                H[j]=[u*y-v.conjugate()*x for x,y in zip(F[i],F[j])]
            q=score(M,H,c,b)
            if q>s:s,L,F=q,M,H
        if s>top:top=s;best=(L,F)
    print(n,c[0],top,top/(2*max(c)**2))
    if top>2*max(c)**2: print(best)
