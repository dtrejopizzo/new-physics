"""Independent reconstruction from the two PA1 probability tables. No file inputs."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

TABLES = [[2048,[[87,120,162,136,16,5,5,-1,7],[161,176,190,160,-16,3,11,-7,9],[97,120,142,136,16,3,19,9,17],[167,160,146,144,-16,-11,29,-1,31],[289,344,398,392,48,-13,-29,-7,-31],[487,448,402,400,-48,5,-51,15,-49],[295,312,322,360,48,5,5,-1,7],[465,368,286,320,-48,3,11,-7,9]]],[536870912,[[36864,16737384,55350879,26802384,10065000,13294080,250560,-3962880,12692160],[39809024,68328344,104425889,58263344,-10065000,10298880,17444160,-19630080,5002560],[21327872,41244632,53828417,46170032,4925400,3294720,22758720,20551680,10317120],[56266752,54044712,29664447,49119312,-4925400,-26887680,22461120,3041280,34902720],[73232384,110645144,140724929,133066544,22421400,-29882880,-23259840,-12625920,-35701440],[155357184,135639144,93762879,113217744,-22421400,6289920,-57349440,36218880,-44907840],[89952256,78130216,59061151,102926416,24796200,13294080,250560,-3962880,12692160],[100888576,32101336,52321,7305136,-24796200,10298880,17444160,-19630080,5002560]]]]
WORDS = list(product((1,0),repeat=3))
ZERO = (0,0,0)


def check(x, why):
    if not x:
        raise ArithmeticError(why)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def squared(a):
    return dot(a,a)


def mul(a,b):
    out = {}
    for i,x in a.items():
        for j,y in b.items():
            k = add(i,j)
            out[k] = out.get(k,0)+x*y
    return out


def difference(a,*rest):
    return {i:x-sum(t[i] for t in rest) for i,x in a.items()}


def positive_root(v):
    check(v>0,'pivot sign')
    q = Q(isqrt(v.numerator),isqrt(v.denominator))
    check(q*q==v,'rational root')
    return q


def missing(residual):
    # Select a maximal diagonal and reverse bit exponents to make it constant.
    best = max(WORDS,key=lambda i:residual[add(i,i)])
    def flip(j,degree):
        return tuple(degree-u if bit else u for bit,u in zip(best,j))
    if residual[add(best,best)]==0:
        check(not any(residual.values()),'zero residual')
        return dict.fromkeys(WORDS,Q(0))
    h = {ZERO:positive_root(residual[add(best,best)])}
    for j in sorted(WORDS,key=sum)[1:]:
        known = mul(h,h).get(j,0)
        h[j] = (residual[flip(j,2)]-known)/(2*h[ZERO])
    ans = {flip(i,1):v for i,v in h.items()}
    check(mul(ans,ans)==residual,'all square coefficients')
    return ans


def centre(p):
    return {i:sum(q for j,q in p.items() if all(x<=y for x,y in zip(i,j)))
            for i in WORDS}


def rank_test(empty,mix,full):
    # Only sector observations. Coefficients indexed by subsets of occupied bits.
    a,w,c = map(centre,(empty,mix,full))
    g = difference(mul(w,w),mul(a,c))
    i,j,k = (1,0,0),(0,1,0),(0,0,1)
    ij,ik,jk = add(i,j),add(i,k),add(j,k)
    t,r = positive_root(g[add(i,i)]),positive_root(g[add(k,k)])
    check(g[add(j,j)]==t*t and g[ij]==-2*t*t and g[ik]==g[jk]==0,'axes')
    # g1=t z, g2=-t z, g3=r x. Infer projections of d12 from cubic coefficients.
    z12 = g[add(i,ij)]/(2*t)
    z13 = g[add(i,ik)]/(2*t)
    z23 = -g[add(j,jk)]/(2*t)
    x12 = (g[(1,1,1)]/2-t*(z23-z13))/r
    y2 = g[add(ij,ij)]-z12**2-x12**2
    check(y2>0,'rank certificate')
    print('base total cubics x12 z12 y12^2',x12,z12,y2)
    return y2


def fisher(rows,w):
    return [[sum(v[i]*v[j]/w[k] for k,v in rows.items() if w[k])
             for j in range(3)] for i in range(3)]


def gram(rows):
    return [[dot(x,y) for y in rows.values()] for x in rows.values()]


def positive(f,h):
    a,b,c = f[0]
    _,d,e = f[1]
    g = f[2][2]-h
    a,d = a-h,d-h
    det = a*(d*g-e*e)+b*(e*c-b*g)+c*(b*e-d*c)
    return min(a,a*d-b*b,det)>0


def recover(empty,mix,full,first,second,visibility):
    x = {j:(first[j]-mix[j])/visibility for j in WORDS}
    y = {j:(second[j]-mix[j])/visibility for j in WORDS}
    q = difference(mul(mix,mix),mul(empty,full),mul(x,x),mul(y,y))
    z = missing(q)
    return {j:(x[j],y[j],z[j]) for j in WORDS}


def run(which,table):
    scale,arr = table
    columns = [dict(zip(WORDS,(Q(x,scale) for x in col))) for col in zip(*arr)]
    a,w,c,ux,x,yp,zp,ym,zm = columns
    check(all(sum(v.values())==1 and min(v.values())>0 for v in (a,w,c,ux)),'base')
    check(x==difference(ux,w),'x probe')
    y2 = rank_test(a,w,c)
    bound = Q(3,50) if which else Q(42259,50000000)
    for sign,y,z in ((1,yp,zp),(-1,ym,zm)):
        check(sum(y[j] for j in WORDS[:2])**2==y2,'blind rank test')
        true = {j:(x[j],y[j],z[j]) for j in WORDS}
        for v in (Q(1),Q(1,2)):
            px = {j:w[j]+v*x[j] for j in WORDS}
            py = {j:w[j]+v*y[j] for j in WORDS}
            got = recover(a,w,c,px,py,v)
            check(gram(got)==gram(true),'recovered Gram')
            plus = positive(fisher(got,w),bound)
            check(plus==((sign==1)==bool(which)),'Fisher split')
            print('row',which,'network',sign,'visibility',v,'p_y(11*)',
                  py[WORDS[0]]+py[WORDS[1]],'above threshold',plus)
    check(all(v==0 for v in missing(dict.fromkeys(product(range(3),repeat=3),Q(0))).values()),'zero')


for k,t in enumerate(TABLES):
    run(k,t)
print('PASS. Base rank, full Gram up to reflection and Fisher split.')
