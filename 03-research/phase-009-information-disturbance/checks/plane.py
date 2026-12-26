"""Two-counter certificate. Interval sine core from phase 005 wide.py.
Embedded trial C, no file inputs. All final inequalities are outward."""
from fractions import Fraction as Fr
from math import comb, factorial, isqrt

D = 10**340
STEP = D // 10**19
R = range(2)


def check(test, why):
    if not test:
        raise ArithmeticError(why)


class I:
    """Closed real interval with endpoints stored in units of 1/D."""
    __slots__ = ('lo', 'hi')

    def __init__(self, a, b=None):
        self.lo, self.hi = (a*D, a*D) if b is None else (a, b)
        check(type(self.lo) is int and type(self.hi) is int and self.lo <= self.hi, 'bounds')

    def __add__(x, y):
        if isinstance(y, int):
            return I(x.lo+y*D, x.hi+y*D)
        return I(x.lo+y.lo, x.hi+y.hi)

    __radd__ = __add__

    def __neg__(x):
        return I(-x.hi, -x.lo)

    def __sub__(x, y):
        return x + (-y)

    def __rsub__(x, y):
        return (-x) + y

    def __mul__(x, y):
        if isinstance(y, int):
            return I(x.lo*y, x.hi*y) if y >= 0 else I(x.hi*y, x.lo*y)
        v = (x.lo*y.lo, x.lo*y.hi, x.hi*y.lo, x.hi*y.hi)
        return I(min(v)//D, -(-max(v)//D))

    __rmul__ = __mul__

    def __truediv__(x, y):
        if isinstance(y, int):
            check(y > 0, 'integer divisor')
            return I(x.lo//y, -(-x.hi//y))
        check(y.lo > 0, 'interval divisor')
        return x * I(D**2//y.hi, -(-D**2//y.lo))

    def sqrt(x):
        check(x.lo >= 0, 'square root')
        return I(isqrt(D*x.lo), isqrt(D*x.hi)+1)

    def point(x):
        a = (x.lo+x.hi+STEP)//(2*STEP)*STEP
        return I(a, a)

    def __repr__(x):
        def fmt(k):
            return ('-' if k < 0 else '') + str(abs(k)//10**19) + '.' + str(abs(k)%10**19).zfill(19)
        return '['+fmt(x.lo//STEP)+', '+fmt(-(-x.hi//STEP))+']'


def log_series(x):
    z = (x-1)/(x+1)
    check(max(z.hi, -z.lo)*2 < D, 'log argument')
    s = I(0)
    for i in reversed(range(400)):
        s = I(2)/(2*i+1)+z*z*s
    return z*s + I(-1, 1)


LOG2 = log_series(I(2))


def ln(x):
    check(x.lo > 0, 'log domain')
    power = x.lo.bit_length()-D.bit_length()
    reduced = x/(2**power) if power >= 0 else x*2**(-power)
    return log_series(reduced) + power*LOG2


def atan(n):
    # first omitted term below one unit
    return sum(I((-1)**k)/((2*k+1)*n**(2*k+1)) for k in range(270)) + I(-1, 1)


PI = 16*atan(5)-4*atan(239)
ETA = I(4)/5
SQ = I(2).sqrt()


class Z:
    __slots__ = ('x', 'y')

    def __init__(self, x, y=0):
        self.x = I(x) if isinstance(x, int) else x
        self.y = I(y) if isinstance(y, int) else y

    def __neg__(a):
        return Z(-a.x, -a.y)

    def __add__(a, b):
        return Z(a.x+b.x, a.y+b.y) if isinstance(b, Z) else Z(a.x+b, a.y)

    __radd__ = __add__

    def __sub__(a, b):
        return a + (-b)

    def __mul__(a, b):
        if isinstance(b, Z):
            return Z(a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x)
        return Z(a.x*b, a.y*b)

    def __truediv__(a, b):
        if isinstance(b, Z):
            return a*b.star()/b.norm()
        return Z(a.x/b, a.y/b)

    def star(a):
        return Z(a.x, -a.y)

    def norm(a):
        return a.x*a.x+a.y*a.y

    def real(a):
        check(a.y.lo <= 0 <= a.y.hi, 'imaginary residue')
        return a.x

    def point(a):
        return Z(a.x.point(), a.y.point())

    def __repr__(a):
        return f'{a.x} + i {a.y}'


def mat(fn):
    return [[fn(i, j) for j in R] for i in R]


def adj(a):
    return mat(lambda i,j: a[j][i].star())


def times(a, b):
    return mat(lambda i,j: sum(a[i][k]*b[k][j] for k in range(len(b))))


def form(a, b):
    return times(adj(b), times(a, b))


def det(a):
    return (a[0][0]*a[1][1]-a[0][1]*a[1][0]).real()


ID = mat(lambda i,j: Z(int(i == j)))
E = [[Z(1)/SQ, Z(1)/SQ], [Z(0, 1)/SQ, Z(0, -1)/SQ]]


def coefficients(kind):
    # Restricted raw profiles. Same rational construction as phase 003.
    p = Fr("3.1415926535897932384626433832795028841971")
    check(p < Fr(PI.lo,D) < Fr(PI.hi,D) < p+Fr(1,10**40), 'pi')
    check(2*(Fr(5**70,factorial(70))+2*Fr(7**71,factorial(71))+Fr(4,10**40))
          + Fr(71,10**36) < Fr(1,10**30), 'Taylor budget')
    terms = [(-1)**j*(p*kind/2)**(2*j)/factorial(2*j) for j in range(35)]
    m = [sum(t*Fr(2,i+2*j+1) for j,t in enumerate(terms)) if i%2 == 0 else Fr(0)
         for i in range(71)]
    arr = []
    for n in range(71):
        v = p**n/factorial(n)*sum(comb(n,i)*Fr(21,20)**(n-i)*m[i] for i in range(n+1))
        arr.append(I(v*10**36//1)/10**36)
    return arr



N = 160
indices = range(N)
W = [(PI*(i+1))*(PI*(i+1)) for i in indices]


def si(k):
    x = PI*k
    term = x
    s = term
    for m in range(1, 1400):
        term = -term*x*x/((2*m)*(2*m+1))
        add = term/(2*m+1)
        if 2*m > 4*k and max(add.hi, -add.lo) < D//10**55:
            return s+I(-D//10**55, D//10**55)
        s = s+add
    raise ArithmeticError("Si remainder")


def signal(j):
    a = coefficients(j)
    def projection(k):
        p = Z(1)
        t = Z(0)
        value = I(0)
        for r in range(71):
            # Integral (-iy)^r exp(i k pi s), y=2s-1.
            t = ((p*((-1)**k)-p.star())*Z(0,-1)+t*(2*r))/(PI*k)
            if r%2:
                value = value+t.x*a[r]
            else:
                value = value+t.y*a[r]
            p = p*Z(0,-1)
        # For odd r t.x is the negative of the imaginary part of the sine integral.
        return (Z(0,-value) if k%2 == 0 else Z(value))*SQ
    # parity under reflection makes the other component zero
    eps = I(-D//10**30, D//10**30)
    return [projection(i+1)+Z(eps,eps) for i in indices]


def sea():
    ints = [si(i+1) for i in indices]
    def entry(n,m):
        if n == m:
            return Z(I(1)/2)
        if (n+m)%2 == 0:
            return Z(0)
        top = -2*(n*ints[m-1]+m*ints[n-1])
        return Z(0,top/(PI*PI*(n*n-m*m))) if n>m else entry(m,n).star()
    return [[entry(i+1,j+1) for j in indices] for i in indices]



PAIR = [[[256263224,-417578211],[-79775556,471798961],[-381228046,-160727809],[-262746687,-103427484],[-51086302,-348589633],[-34657586,-12205338],[-38310639,-209944570],[-23625645,-2947060],[-29617508,-155855198],[-20908934,-126202],[-24071035,-124733051],[-19638533,1035381],[-20244884,-104069135],[-18747160,1587812],[-17443242,-89214791],[-17992498,1869081],[-15299782,-77968163],[-17307258,2013952],[-13604473,-69131651],[-16669554,2084244],[-12228348,-61991610],[-16070710,2111272],[-11087801,-56093961],[-15506173,2112118],[-10126226,-51135039],[-14972773,2096643],[-9303911,-46903634],[-14467873,2070801],[-8592160,-43248077],[-13989117,2038318],[-7969716,-40056529],[-13534351,2001594],[-7420489,-37244653],[-13101614,1962214],[-6932075,-34747609],[-12689123,1921243],[-6494753,-32514709],[-12295270,1879408],[-6100800,-30505738],[-11918611,1837214],[-5743993,-28688373],[-11557850,1795014],[-5419270,-27036326],[-11211833,1753055],[-5122463,-25527994],[-10879528,1711514],[-4850112,-24145453],[-10560012,1670514],[-4599317,-22873700],[-10252463,1630143],[-4367631,-21700080],[-9956145,1590465],[-4152973,-20613836],[-9670399,1551520],[-3953560,-19605766],[-9394633,1513340],[-3767858,-18667944],[-9128313,1475942],[-3594536,-17793509],[-8870958,1439339],[-3432435,-16976482],[-8622134,1403536],[-3280541,-16211634],[-8381443,1368535],[-3137960,-15494363],[-8148526,1334335],[-3003903,-14820604],[-7923052,1300932],[-2877670,-14186751],[-7704717,1268321],[-2758636,-13589591],[-7493242,1236494],[-2646244,-13026253],[-7288367,1205444],[-2539992,-12494159],[-7089852,1175162],[-2439429,-11990988],[-6897472,1145637],[-2344147,-11514646],[-6711017,1116861],[-2253776,-11063233],[-6530289,1088823],[-2167980,-10635025],[-6355104,1061511],[-2086454,-10228452],[-6185284,1034914],[-2008918,-9842078],[-6020665,1009022],[-1935116,-9474591],[-5861087,983823],[-1864812,-9124784],[-5706400,959306],[-1797791,-8791551],[-5556462,935459],[-1733852,-8473869],[-5411135,912270],[-1672812,-8170796],[-5270289,889728],[-1614500,-7881459],[-5133799,867823],[-1558758,-7605049],[-5001547,846542],[-1505439,-7340814],[-4873417,825874],[-1454406,-7088057],[-4749301,805810],[-1405531,-6846124],[-4629097,786339],[-1358696,-6614407],[-4512705,767450],[-1313788,-6392337],[-4400032,749135],[-1270703,-6179379],[-4290992,731384],[-1229343,-5975031],[-4185501,714189],[-1189614,-5778820],[-4083484,697543],[-1151430,-5590299],[-3984871,681439],[-1114706,-5409044],[-3889602,665871],[-1079365,-5234652],[-3797621,650835],[-1045332,-5066738],[-3708884,636329],[-1012532,-4904931],[-3623358,622352],[-980898,-4748873],[-3541023,608905],[-950361,-4598212],[-3461873,595994],[-920853,-4452604],[-3385927,583628],[-892309,-4311700],[-3313226,571821],[-864660,-4175145],[-3243846,560593],[-837835,-4042567],[-3177912,549977],[-811759,-3913563],[-3115614,540015],[-786348,-3787680],[-3057237,530774],[-761503,-3664385],[-3003216,522349],[-737102,-3543009],[-2954219,514885],[-712985,-3422658],[-2911326,508616],[-688918,-3302031],[-2876380,503937],[-664528,-3179039],[-2852866,501592],[-639139,-3049856],[-2848493,503235],[-611256,-2906052],[-2886308,513811],[-576322,-2721922],[-3124855,567555]],[[244450356,74245532],[92938440,420850502],[-352152236,-64448751],[449621287,-103545320],[-62955260,484216987],[-68934682,-36315016],[-39528992,230717400],[-81889495,-25245401],[-27941315,149354161],[-76933884,-20239297],[-21148608,107908595],[-70138876,-17196687],[-16694296,82676352],[-63785660,-15067314],[-13555074,65711252],[-58206612,-13453032],[-11229649,53550876],[-53358558,-12165618],[-9443320,44435767],[-49131977,-11102578],[-8032830,37374622],[-45420719,-10202412],[-6894986,31765493],[-42136059,-9425531],[-5961322,27221338],[-39206868,-8745072],[-5184588,23481740],[-36576692,-8142032],[-4531090,20364873],[-34200631,-7602520],[-3976135,17739803],[-32042716,-7116090],[-3501184,15509741],[-30073856,-6674704],[-3092039,13601512],[-28270280,-6272050],[-2737622,11958704],[-26612359,-5903079],[-2429156,10537081],[-25083709,-5563686],[-2159589,9301430],[-23670520,-5250487],[-1923187,8223349],[-22361039,-4960656],[-1715232,7279666],[-21145171,-4691802],[-1531809,6451273],[-20014171,-4441881],[-1369640,5722278],[-18960408,-4209130],[-1225960,5079353],[-17977172,-3992013],[-1098419,4511239],[-17058528,-3789182],[-985013,4008369],[-16199193,-3599445],[-884018,3562569],[-15394440,-3421744],[-793948,3166815],[-14640023,-3255129],[-713517,2815052],[-13932107,-3098749],[-641606,2502035],[-13267221,-2951835],[-577238,2223208],[-12642210,-2813690],[-519560,1974598],[-12054198,-2683680],[-467824,1752736],[-11500561,-2561228],[-421372,1554581],[-10978892,-2445804],[-379625,1377462],[-10486986,-2336925],[-342070,1219030],[-10022815,-2234146],[-308257,1077214],[-9584513,-2137059],[-277784,950185],[-9170360,-2045285],[-250297,836328],[-8778768,-1958479],[-225480,734208],[-8408270,-1876318],[-203053,642556],[-8057510,-1798506],[-182767,560244],[-7725230,-1724767],[-164397,486269],[-7410267,-1654847],[-147747,419737],[-7111540,-1588509],[-132638,359853],[-6828046,-1525534],[-118912,305907],[-6558854,-1465716],[-106425,257263],[-6303097,-1408867],[-95051,213354],[-6059970,-1354809],[-84675,173671],[-5828720,-1303378],[-75194,137758],[-5608649,-1254421],[-66514,105204],[-5399104,-1207793],[-58552,75641],[-5199477,-1163363],[-51231,48735],[-5009198,-1121003],[-44484,24183],[-4827735,-1080599],[-38247,1713],[-4654592,-1042040],[-32462,-18925],[-4489302,-1005225],[-27078,-37960],[-4331429,-970056],[-22045,-55602],[-4180564,-936445],[-17319,-72048],[-4036321,-904307],[-12856,-87481],[-3898338,-873561],[-8617,-102075],[-3766275,-844134],[-4562,-115998],[-3639808,-815955],[-653,-129416],[-3518633,-788956],[3148,-142494],[-3402457,-763073],[6881,-155403],[-3291003,-738248],[10588,-168326],[-3184002,-714420],[14315,-181463],[-3081192,-691533],[18116,-195044],[-2982312,-669531],[22052,-209342],[-2887099,-648359],[26200,-224697],[-2795271,-627957],[30662,-241550],[-2706517,-608260],[35575,-260505],[-2620462,-589193],[41134,-282432],[-2536606,-570655],[47644,-308675],[-2454184,-552493],[55611,-341479],[-2371813,-534433],[65987,-385055],[-2286352,-515853],[80890,-448790],[-2187586,-494701],[106779,-561288],[-1994561,-454530]]]


def inner(x,y):
    return sum(a.star()*b for a,b in zip(x,y))


def orth():
    x,y = [[Z(a,b)/10**9 for a,b in v] for v in PAIR]
    r = inner(x,x).real().sqrt()
    x = [z/r for z in x]
    t = inner(x,y)
    y = [a-b*t for a,b in zip(y,x)]
    r = inner(y,y).real().sqrt()
    g = [x,[z/r for z in y]]
    for i in R:
        for j in R:
            check((inner(g[i],g[j])-int(i==j)).norm().hi < D//10**30,'Gram')
    return g


def bloch(a):
    x,y = (a[i][i].real() for i in R)
    check((a[0][1]-a[1][0].star()).norm().hi < D//10**30,'Hermitian')
    return [(x+y)/2,a[0][1].x,-a[0][1].y,(x-y)/2]


def lin(x,y,c=1):
    return [a+c*b for a,b in zip(x,y)]


def scale(x,c):
    return [a*c for a in x]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def unit(x):
    return scale(x,I(1)/dot(x,x).sqrt())


def cross(x,y):
    return [x[j]*y[k]-x[k]*y[j] for j,k in ((1,2),(2,0),(0,1))]


def outer(a,b):
    return [scale(b,x) for x in a]


def plus(*a):
    return [[sum(c) for c in zip(*rows)] for rows in zip(*a)]


def factor(m,r):
    return [scale(x,r) for x in m]


def mv(a,x):
    return [dot(r,x) for r in a]


def trans(a):
    return list(zip(*a))


def prod(a,b):
    return [mv(trans(b),r) for r in a]


def det3(a):
    return dot(a[0],cross(a[1],a[2]))


def minors(m):
    return m[0][0],cross(m[0],m[1])[2],det3(m)


def pd(a):
    return all(x.lo>0 for x in minors(a))


def least(a):
    lo,hi = 0,D
    check(pd(a),'positive information')
    while hi-lo > STEP:
        k = (lo+hi)//2
        m = plus(a,factor(ID3,I(-k,-k)))
        if pd(m):
            lo = k
        else:
            check(any(x.hi<0 for x in minors(m)),'uncertain Sylvester')
            hi = k
    return I(lo,hi)


def absolute(x):
    check(x.lo>0 or x.hi<0,'unexpected zero')
    return x if x.lo>0 else -x


def info(p):
    return plus(*(factor(outer(e[1:],e[1:]),I(1)/e[0]) for e in p))


def score(p):
    return (1+sum(absolute(e[2]) for e in p))/2


def delta(e):
    return e[0]*e[0]-dot(e[1:],e[1:])


def congruent(x,y):
    z = x-y
    return z.lo<=0<=z.hi and z.hi-z.lo<D//10**18


def calibration(p):
    # Independent preparations with both rails empty, either occupied, both occupied.
    def count(i,j):
        l = mat(lambda r,s: (a[r][s]+t[r][0]*t[s][0].star()*i+
                              t[r][1]*t[s][1].star()*j)*ETA)
        c = det(l)
        x,y = (l[k][k].real() for k in R)
        words = [c,x-c,y-c,1-x-y+c]
        check(all(z.lo>0 and z.hi<D for z in words),'sector probability')
        return words
    zero,two = count(0,0),count(1,1)
    centre = scale(lin(count(1,0),count(0,1)),I(1)/2)
    print('no extra',*zero)
    print('two extra',*two)
    for e,u,v,r in zip(p,zero,two,centre):
        check(congruent(delta(e),u*v) and congruent(e[0],r),'sector identity')
    def length2(*ids):
        mass,lo,hi = [sum(x[k] for k in ids) for x in (centre,zero,two)]
        return mass*mass-lo*hi
    x,y,z,s = [length2(i) for i in range(4)]
    xy = (length2(0,1)-x-y)/2
    xz = (length2(0,2)-x-z)/2
    yz = (s-x-y-z)/2-xy-xz
    gram = [[x,xy,xz],[xy,y,yz],[xz,yz,z]]
    check(all(congruent(gram[i][j],dot(p[i][1:],p[j][1:]))
              for i in range(3) for j in range(3)),'sector Gram')
    volume = det3(gram)
    check(volume.lo>0,'sector rank')
    ft = sum(length2(i)/centre[i] for i in range(4))
    fe = (1+sum((u*v).sqrt() for u,v in zip(zero,two)))/2
    check(congruent(fe,(1+sum(delta(e).sqrt() for e in p))/2),'sector fidelity')
    check(congruent(ft,sum(info(p)[i][i] for i in range(3))),'sector Fisher')
    print('sector Gram determinant',volume,'trace',ft,'Fe',fe)


def report(name,n):
    diff = mv(Y,n)
    probs = [both,scale(lin(one,diff),I(1)/2),scale(lin(one,diff,-1),I(1)/2),none]
    print(name,'axis',*n)
    for tag,e in zip(('11','10','01','00'),probs):
        check(e[0].lo>0 and delta(e).lo>0,'interior effect')
        print(tag,*e)
    if name == 'C':
        calibration(probs)
    f = info(probs)
    j = least(f)
    q = score(probs)
    check(q.lo*10**15>666801537024585*D,'half-gain')
    print('p',q,'least',j,'inverse',I(1)/j.sqrt())
    print('Fe',(1+sum(delta(e).sqrt() for e in probs))/2)
    z = [e[1:] for e in probs]
    d = det3(z[:3])
    print('detD',d)
    check((det3(f)*probs[0][0]*probs[1][0]*probs[2][0]*probs[3][0]-d*d).lo<=0
          <=(det3(f)*probs[0][0]*probs[1][0]*probs[2][0]*probs[3][0]-d*d).hi,'det identity')
    normal = unit(cross(lin(z[0],z[1]),lin(z[0],z[2])))
    print('blind',*normal,'TV',4*absolute(dot(normal,z[0])))
    return f,q,j


ID3 = [[I(int(i==j)) for j in range(3)] for i in range(3)]
sigma = [[[Z(0),Z(1)],[Z(1),Z(0)]],
         [[Z(0),Z(0,-1)],[Z(0,1),Z(0)]],
         [[Z(1),Z(0)],[Z(0),Z(-1)]]]
A = sea()
modes = [signal(1),signal(3)]
g = orth()
col = [[sum(q*v for q,v in zip(row,z)) for row in A] for z in g]
a = mat(lambda i,j:inner(g[i],col[j]))
t = mat(lambda i,j:inner(g[i],modes[j]))
h = times(t,adj(t))
check(det(h).lo>0,'signal rank')
tr = (a[0][0]+a[1][1]).real()
cof = mat(lambda i,j: ID[i][j]*tr-a[i][j])
both = scale(lin([det(a),I(0),I(0),I(0)],bloch(form(cof,t))),ETA*ETA)
total = scale(lin([tr,I(0),I(0),I(0)],bloch(times(adj(t),t))),ETA)
one = lin(total,both,-2)
none = lin(lin([I(1),I(0),I(0),I(0)],total,-1),both)
Y = trans([scale(lin([sum(times(s,a)[i][i] for i in R).real(),I(0),I(0),I(0)],
                     bloch(form(s,t))),ETA) for s in sigma])
f,q,j = report('C',ID3[2])
check(q.lo*10**16>6676230018620066*D and q.hi*10**16<6676230018620067*D,'005')
f0 = info([both,none,one])
w,u = one[0],one[1:]
g0,K = Y[0],Y[1:]
B = factor(plus(K,factor(outer(u,g0),-I(1)/w)),w.sqrt())
G = plus(factor(ID3,w*w),factor(outer(g0,g0),-1))
ell = K[1]
offset = absolute(both[2])+absolute(none[2])
check(pd(G),'positive denominator')
print('maximum p',(1+offset+dot(ell,ell).sqrt())/2)

def upper(pmin,lam,tau):
    # λ below both positive eigenvalues of F0 and det(λI−F0)>0
    L = 2*pmin-1-offset
    check(L.lo>absolute(one[2]).hi,'active cap')
    m = plus(factor(ID3,lam),factor(f0,-1))
    check(all(p.lo>0 for p in minors(factor(m,-1))[:2]) and det3(m).lo>0,'inertia')
    co = [cross(m[1],m[2]),cross(m[2],m[0]),cross(m[0],m[1])]
    poly = plus(prod(trans(B),prod(co,B)),factor(G,-det3(m)))
    constraint = plus(outer(ell,ell),factor(ID3,-L*L))
    neg = factor(plus(poly,factor(constraint,tau)),-1)
    print('upper',lam,'dual minors times 10^20',*(x*10**20 for x in minors(neg)))
    check(tau.lo>=0 and pd(neg),'dual upper')


n = unit([I(k) for k in (50787893235,-11071349491829,99385223454091)])
fo,qo,jo = report('edge',n)
upper(I(666801537024584)/10**15,I(819342661)/10**12,I(33267288667)/10**13)
check(jo.lo*10**12>819342659*D,'lower')
fr,qr,jr = report('reserve',unit([I(0),I(-8),I(100)]))
print('ratio edge/base',jo/j,'reserve/base',jr/j)
