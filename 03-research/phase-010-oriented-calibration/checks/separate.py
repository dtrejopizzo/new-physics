"""Exact three-counter examples with an exploratory fixed-integer search."""
from fractions import Fraction as Q
from itertools import product
from math import acos, cos, pi, sqrt

BITS = tuple(product((1, 0), repeat=3))


def least(f):
    # Smallest root for a real symmetric 3x3 matrix in packed upper order.
    a,b,c,d,e,g = f
    centre = (a+d+g)/3
    a,d,g = a-centre, d-centre, g-centre
    r = sqrt((a*a+d*d+g*g+2*(b*b+c*c+e*e))/6)
    if not r:
        return centre
    z = (a*d*g+2*b*c*e-a*e*e-d*c*c-g*b*b)/(2*r**3)
    return centre+2*r*cos((acos(min(1,max(-1,z)))+2*pi)/3)


def feasible(t,c,k,l,m,u,v,b):
    for x,y,z,p in ((k,l,m,v), (1-t-k,1-t-l,1-2*t*c*c-m,v+t*c)):
        if min(x,y,z) <= 0 or z*(x*y-u*u) <= (x+y)*(p*p+b*b):
            return False
    return True


def trial(t,c,k,l,m,u,v,b):
    if not feasible(t,c,k,l,m,u,v,b):
        return -1
    f,g = [0.]*6,[0.]*6
    r = v*v+b*b
    for i,j,h in BITS:
        a,d,e = k+i-1, l+j-1, m+h-1
        p = a*d-u*u
        q = e-2*c*v
        w = abs(e*p-(a+d)*r+t*((a+d)*q/2-r+c*c*p))
        x = t*(r-c*(a+d)*v+c*c*p)
        for s,out in ((u,f),(-u,g)):
            y = t*(s*q+c*(d-a)*b)
            z = t*((d-a)*q/2-2*c*s*b)
            out[0] += x*x/w
            out[1] += x*y/w
            out[2] += x*z/w
            out[3] += y*y/w
            out[4] += y*z/w
            out[5] += z*z/w
    return abs(least(f)-least(g))


def search():
    # Fixed 32-bit recurrence. The search is exploratory and chooses no bound.
    state = 7007
    def pick(n):
        nonlocal state
        state = (1664525*state+1013904223) % 2**32
        return (n*state) >> 32
    def evaluate(p):
        if min(p[0],p[1],p[5],p[7]) <= 0:
            return -1
        return trial(*(x/64 for x in p))
    seeds = []
    for _ in range(50000):
        p = [6+pick(46),8+pick(64),3+pick(39),3+pick(39),5+pick(51),
             1+pick(20),-16+pick(19),1+pick(16)]
        val = evaluate(p)
        if val>0:
            seeds.append((val,p))
    print('valid starts',len(seeds),'best initial vector',max(seeds)[1])
    best = max(seeds)
    for val,p in sorted(seeds,reverse=True)[:24]:
        for limit in (12,8,4,2,1):
            for _ in range(1500):
                v = list(p)
                for _ in range(1+pick(6)):
                    v[pick(8)] += pick(2*limit+1)-limit
                score = evaluate(v)
                if score > val:
                    val,p = score,v
        best = max(best,(val,p))
    print('selected vector',best[1])
    return best[1]

def check(value, label):
    if not value:
        raise ArithmeticError(label)


def inner_norm(z):
    return z[0]*z[0]+z[1]*z[1]


def cycle(u,v,w):
    x,y = u
    p,q = v
    r,s = w
    return (x*p-y*q)*r-(x*q+y*p)*s


def law(parameters, sign, signal):
    # Signal matrix has diagonal x,z and upper entry a+i*h.
    t,c,k,l,m,u,v,b = parameters
    x,z,a,h = signal
    # Cyclic order 12,23,31 of the output covariance.
    r = t*a, sign*u+t*h
    y = v+t*c*(z+a), b-t*c*h
    q = v+t*c*(x+a), -b-t*c*h
    result = []
    for i,j,n in BITS:
        d = k+i-1+t*x
        e = l+j-1+t*z
        f = m+n-1+t*c*c*(x+z+2*a)
        det = d*e*f-d*inner_norm(y)-e*inner_norm(q)-f*inner_norm(r)+2*cycle(r,y,q)
        result.append((-1)**(3-i-j-n)*det)
    check(sum(result) == 1 and min(result)>0, 'probabilities')
    return result


def receiver(parameters, sign):
    def counts(x,z,a=0,h=0):
        return law(parameters,sign,tuple(Q(j,2) for j in (x,z,a,h)))
    empty,full = counts(0,0),counts(2,2)
    axes = [(counts(1,1,1),counts(1,1,-1)),
            (counts(1,1,0,-1),counts(1,1,0,1)),
            (counts(2,0),counts(0,2))]
    centre,rows = [],[]
    for i in range(8):
        means = [(p[i]+q[i])/2 for p,q in axes]
        check(len(set(means)) == 1, 'centre')
        w = means[0]
        d = [(p[i]-q[i])/2 for p,q in axes]
        check(w*w-sum(x*x for x in d) == empty[i]*full[i],'effect determinant')
        centre.append(w)
        rows.append(d)
    f = [[sum(d[i]*d[j]/w for d,w in zip(rows,centre))
          for j in range(3)] for i in range(3)]
    return (empty,centre,full,axes[0][0]),rows,f


def minors(f,z):
    a,b,c = f[0]
    _,d,e = f[1]
    g = f[2][2]
    a,d,g = a-z,d-z,g-z
    return a, a*d-b*b, a*d*g+2*b*c*e-a*e*e-d*c*c-g*b*b


def enclose(f):
    low,high = 0,10**15
    check(min(minors(f,0)) > 0 and min(minors(f,1)) < 0, 'initial bracket')
    while high-low > 1:
        mid = (low+high)//2
        test = min(minors(f,Q(mid,10**15)))
        check(test != 0, 'strict bracket')
        if test>0:
            low = mid
        else:
            high = mid
    return low,high


def verify(name,vector):
    p = tuple(Q(j,64) for j in vector)
    check(feasible(*p), 'positive background and remainder')
    laws,dp,fp = receiver(p,1)
    other,dm,fm = receiver(p,-1)
    check(laws == other, 'four common laws')
    check(sum(fp[i][i]-fm[i][i] for i in range(3)) == 0,'trace')
    print(name,'parameters times 64',vector)
    scale = max(x.denominator for row in list(laws)+dp+dm for x in row)
    print('scale',scale,'word empty centre double +x dx dy+ dz+ dy- dz-')
    for word,(a,w,g,probe,u,v) in zip(BITS,zip(*laws,dp,dm)):
        values = [a,w,g,probe]+u+v[1:]
        check(all(scale*x == int(scale*x) for x in values), 'exact output scale')
        print(''.join(map(str,word)),*(int(scale*x) for x in values))
    print('least times 10^15 (+), (-)',enclose(fp),enclose(fm))
    for sign,f in ((1,fp),(-1,fm)):
        shift = Q(3,50) if name == 'selected' else Q(42259,50000000)
        powers = minors(f,shift)
        check(powers[0]>0 and powers[1]>0 and powers[2]*sign*(1 if name == 'selected' else -1)>0,
              'Sylvester split')
        print('sign',sign,'threshold',shift,'leading signs',*(1 if x>0 else -1 for x in powers))
    for s,d in ((1,dp),(-1,dm)):
        t,c,k,l,m,u,v,b = p
        prob = sum(laws[1][j]+d[j][1] for j in (0,1))
        check(prob == k*l-u*u+t*(k+l)/2+s*t*u, 'oriented marginal')
        print('sign',s,'+y probability 11*',prob)
    return enclose(fp),enclose(fm)


oldp,oldm = verify('ID21',[4,64,16,32,24,4,0,4])
winner = [15,45,14,32,22,12,-1,12]
check(search() == winner,'fixed search replay')
newp,newm = verify('selected',winner)
check(newp[0]-newm[1] > 380000*(oldm[1]-oldp[0]),'factor over ID21')
print('gap times 10^15',newp[0]-newm[1],newp[1]-newm[0])
