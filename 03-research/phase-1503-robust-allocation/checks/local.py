from fractions import Fraction as F
from math import comb

# eigenvalues of equal-distance blocks: coefficients for distances 0,2,4
def spectra(m,j):
    d=comb(m,j)
    if d==6:return [(1,4,1)]+[(1,0,-1)]*3+[(1,-2,1)]*2
    return [(1,d-1,0)]+[(1,-1,0)]*(d-1)
def design(k):
    for l in range(k+1):
        for h in range(5-k):
            m,j=4-l-h,k-l
            for co in spectra(m,j):
                yield l,h,m,j,F(comb(4,l)*comb(4-l,h),comb(4,k)),co
def prob(k,t,p):
    b=t*p
    u=t+b
    for l,h,m,j,w,co in design(k):
        yield w*(1-u)**l*b**h*sum(c*t**r*u**(j-r)*(1-b)**(m-j-r)
             for r,c in enumerate(co) if c)
def solve(A,b):
    M=[list(row)+[v] for row,v in zip(A,b)]
    for i in range(5):
        M[i]=[v/M[i][i] for v in M[i]]
        for j in range(5):
            if j!=i:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]
def rows(k,t):
    z=[F(i,4) for i in range(5)]
    A=[[comb(4,r)*p**r*(1-p)**(4-r) for r in range(5)] for p in z]
    return list(zip(*(solve(A,v) for v in zip(*(prob(k,t,p) for p in z)))))
def data(k):
    A=[rows(k,F(2,5)+F(i,100)) for i in range(-2,3)]
    return [(list(p),[F(25,3)*(a-8*b+8*c-d) for a,b,c,d in zip(l,m,n,o)]) for l,m,p,n,o in zip(*map(lambda x:zip(*x),A))]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
T=F(2,5)
w=[0,0,0,F('.9864393724252646')]
w+=[1-sum(w)]
v=list(map(F,['.06829997334024587','-.931936636008697','13.064550958646356','-11.047373572961721']))
v+=[-sum(v)]
lam=F('.0013446005624408734')
mix={0:lam,2:1-lam}
def score(k,v):
    for p,d in data(k):
        f=dot(w,p)
        assert f>0
        yield (dot(w,d)+dot(v,p))/f
def info(k,v):
    return sum(dot(w,p)*s*s for (p,d),s in zip(data(k),score(k,v)))
U=F('7.358550135914')
B=F('7.35855013591')
for k in range(5):
    j=info(k,v)
    print('action',k,'information floor in trillionths',int(j*10**12))
    assert j<U
def lin(A,b):
    M=[list(row)+[x] for row,x in zip(A,b)]
    for i in range(len(M)):
        j=next(j for j in range(i,len(M)) if M[j][i])
        M[j],M[i]=M[i],M[j]
        M[i]=[v/M[i][i] for v in M[i]]
        for j in range(len(M)):
            if j!=i:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]
Y={k:list(score(k,v)) for k in mix}
# Basis: four factorial moments on action two, and a constant.
Q=[2-l+h for l,h,*_ in design(2)]
def moments(t):
    return [[(1-lam)*sum(p*comb(q,j) for p,q in zip(row,Q)) for j in range(5)] for row in rows(2,t)]
def residual(t):
    return [sum(mix[k]*dot(rows(k,t)[i],Y[k]) for k in mix) for i in range(5)]
def adjust(t):
    c=lin(moments(t),residual(t))
    y={0:Y[0],2:[s-sum(b*comb(q,j) for j,b in enumerate(c)) for s,q in zip(Y[2],Q)]}
    return y
def obj(t):
    y=adjust(t)
    G=[-B*(t/T)**2]*5
    for k in mix:
        M=[rows(k,t+F(i,100)) for i in (-2,-1,0,1,2)]
        for i,(l,m,p,n,o) in enumerate(zip(*M)):
            d=[F(25,3)*(a-8*b+8*c-d) for a,b,c,d in zip(l,m,n,o)]
            G[i]+=mix[k]*sum(2*r*s-f*s*s for r,f,s in zip(d,p,y[k]))
    return G
n=12
Z=[F(i,n) for i in range(n+1)]
A=[[comb(n,j)*z**j*(1-z)**(n-j) for j in range(n+1)] for z in Z]
for idx,b in enumerate(zip(*(obj(T-z/500) for z in Z))):
    c=lin(A,b)
    print('slack',min(c)>0,int(min(c)*10**14))
    assert min(c)>0
    if idx<3:assert min(c)>F(".02")
    assert min(c[1:])>F('.0001')
assert F('3.397408394078')<25/U<25/B<F('3.397408394081')
assert max(info(k,v) for k in (1,3,4))<U-F('.37')
assert (U-B)/F('.37')<F(11,10**12)
for d in [F(1,10**6),F(-1,10**6)]:
    h=v[:];h[3]+=d;h[4]-=d
    j=[info(k,h) for k in range(5)]
    assert j[2]==max(j[1:])
    cut=(B-j[2])/(j[0]-j[2])
    if d>0:
        assert j[0]>j[2] and cut>F('.00134405')
    else:
        assert j[0]<j[2] and cut<F('.00134515')
print('price and allocation bounds passed')
