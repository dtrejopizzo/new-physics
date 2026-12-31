from fractions import Fraction as F
k=F(25,199)
s=F(2,3)
def slack(c,d):
    m=(1-s)*max(0,d-c)/4
    L=(1+s*d)/2-m
    p=L+m
    return p*((1-k)*(1+c)/2+k*p)-(L-m)**2
for c,d in [(0,0),(1,0),(0,1),(1,1)]:
    assert slack(c,d)>=0
    print('corner',c,d,slack(c,d))
def ratio(t):
    return F(1,2)+sum(p*p/(1-k+2*k*p) for p in [t]+[(1-t)/3]*3)
R=ratio(F(3,4))
risk=F(199,100000)/R
print('ratio and risk',R,risk,float(risk))
assert risk<F(194,100000)
l,h=F(1,2),F(3,4)
for _ in range(32):
    m=(l+h)/2
    if ratio(m)>1:h=m
    else:l=m
print('sufficient largest mass outward millionths',l*10**6//1,-(-h*10**6//1))

# Word order 12 13 14 23 24 34. Check every graph vector and complementary plane identity.
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def wedge(u,v):
    return dot(u,[v[5],-v[4],v[3],v[2],-v[1],v[0]])
g=[0,1,1,1,-1,0]
h=[1,0,0,0,0,1]
assert dot(g,g)==wedge(g,g)==4
assert dot(h,h)==wedge(h,h)==2
assert dot(g,h)==wedge(g,h)==0
G=[[0,1,j,i,-i*j,0] for i in (1,-1) for j in (1,-1)]
assert all(dot(u,v)==4*(i==j) for i,u in enumerate(G) for j,v in enumerate(G))
assert all(dot(u,h)==0 for u in G)
print('complementary real forms and graph basis verified')

