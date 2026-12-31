from fractions import Fraction as Q
# Quadratic field Q(sqrt(3)) as pairs
def add(*args):return tuple(map(sum,zip(*args)))
def mul(a,b):return (a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(k,a):return (k*a[0],k*a[1])
def xy(x,y):
 return [((x,0),(y,0)),((-x/2,y/2),(-y/2,-x/2)),((-x/2,-y/2),(-y/2,x/2))]
def row(a,b,C,S,sg):
 return add(sc(C,a),sc(-sg*S,b)),add(sc(C,b),sc(sg*S,a))
zero=(0,0)
def dot(v,w):return add(*(mul(a,b) for a,b in zip(v,w)))
for i in range(-5,6):
 for j in range(-5,6):
    x,y=Q(i,8),Q(j,8)
    z=xy(x,y)
    C,S=Q(3,5),Q(4,5)
    for r,t in [(x,y),(Q(1,3),Q(-2,5))]:
        w=xy(r,t)
        vs=[]
        for (a,b),(h,k) in zip(z,w):
            weights=[sc(Q(sign,4)/S,add(sc(2,row(a,b,C,S,-sign)[0]),(-Q(1,2),0))) for sign in [1,-1]]
            d,f=zip(*(row(h,k,C,S,l) for l in [1,-1]))
            D,F=sc(2,dot(weights,d)),sc(2,dot(weights,f))
            assert add(*weights)==b
            vs.append((k,add(D,(-2*C*(y*r-x*t),0)),F))
        # Remove predicted P,D. Residual must telescope via vertex coefficients.
        for l in range(3):
            a,b,f=vs[l]
            assert b==sc(Q(1,2),a)
            assert add(a,vs[l-1][0],mul((0,Q(2,3)),add(f,sc(-1,vs[l-1][2]))))==zero
    # Limit rows of N in coordinates (p,h,sqrt(3) j) from incident edge rotations.
    ns=[]
    for l,(a,b) in enumerate(z):
        d,f=sc(-1,b),a
        if l==0: ns.append([sc(Q(2,3),d),sc(Q(2,3),d),sc(2,f)])
        else:
            sign=1 if l==1 else -1
            p=add(d,mul((0,-sign),f))
            cross=add(mul((0,1),d),sc(sign,f))
            ns.append([p,mul((0,Q(1,3)),cross),sc(-sign,cross)])
    assert ns[0]==[(-2*y/3,0),(-2*y/3,0),(2*x,0)]
    V=[sc(Q(1,2),add(a,b)) for a,b in zip(ns[1],ns[2])]
    T=[mul((0,Q(1,6)),add(a,sc(-1,b))) for a,b in zip(ns[1],ns[2])]
    assert V==[(-y,0),(y,0),(-x,0)] and T==[(x,0),(x/3,0),(-y,0)], (x,y,T,V)
print('moving tests',242,'limit tests',121)
