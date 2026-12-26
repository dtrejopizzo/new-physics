"""LF4, nine reports. Reuse the checked phase 031 synthesis and UW3 remainder."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("clocked comparison failed")


Q = 10**32
PI = 314159265358979323846264338327950


def atan_recip(n):
    r = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(26))
    return r, r+F(1, 53*n**53)


a, b = atan_recip(5)
c, d = atan_recip(239)
check(PI-1 < Q*(16*a-4*d) < Q*(16*b-4*c) < PI+1)


def sq(x):
    return isqrt(x*Q)


def cis(x):
    # Reduce to [-pi,pi] then alternate real and imaginary terms.
    x = (x+PI) % (2*PI)-PI
    t = r = Q
    s = 0
    for k in range(1, 57):
        t = t*x//(Q*k)
        if k % 4 == 0:
            r += t
        elif k % 4 == 1:
            s += t
        elif k % 4 == 2:
            r -= t
        else:
            s -= t
    return r, s


def rule(n, panels):
    # Integrated Lagrange polynomials on 0,...,n, scaled to a panel.
    weights = []
    for j in range(n+1):
        a = [F(1)]
        for i in range(n+1):
            if i != j:
                b = [F(0)]*(len(a)+1)
                for k, z in enumerate(a):
                    b[k] -= z*i/(j-i)
                    b[k+1] += z/(j-i)
                a = b
        weights.append(sum(z*n**k/(k+1) for k,z in enumerate(a)))
    check(sum(weights) == 1 and sum(map(abs, weights)) < 1000)
    # disk .018, width .005, Cauchy bound 1e7
    err = 2*10**7*F(factorial(n), n**(n+1))*F(5,18)**(n+1)
    check(err < F("5e-14"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield Q//20+2*Q*j//(n*panels), 2*Q*w//panels


def start():
    data = [[[0, 0] for _ in range(384)] for j in range(3)]
    mr = mi = cr = ci = 0
    for u, weight in rule(20, 400):
        v = sq(u*(8*Q-u)//Q)
        phi = cis(PI*(u-105*Q//100)//(2*Q))[0]
        amp = weight*phi//sq(2*PI*v//Q)
        phase = -32*sq(u)
        a,b = cis(phase)
        mr += weight*phi*phi*a//Q**3
        mi += weight*phi*phi*b//Q**3
        a,b = cis(phase-2*PI*u//Q)
        cr += weight*phi*phi*a//Q**3
        ci += weight*phi*phi*b//Q**3
        r, s = Q-u//4, -v//4
        init = [cis(32*u+t) for t in (0, 2*PI*u//Q, phase)]
        x, y = amp, 0
        for j in range(384):
            x,y = (x*r-y*s)//Q,(x*s+y*r)//Q
            for line,(a,b) in zip(data,init):
                line[j][0] += x*a-y*b
                line[j][1] += y*a+x*b
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi), (cr,ci)


def propagate(ini):
    # Open chain indexed by 1,...,769. Input site -1 has index 384.
    sc = sq(385*Q)
    sine = [cis(PI*j//770)[1]*Q//sc for j in range(1540)]
    eig = []
    for n in range(1,770):
        r = s = 0
        for j,(x,y) in enumerate(ini):
            h = sine[((384-j)*n)%1540]
            r += h*x
            s += h*y
        a,b = cis(-448*(Q-cis(PI*n//770)[0]))
        eig.append(((r*a-s*b)//(Q*Q),(s*a+r*b)//(Q*Q)))
    result = {}
    for j in range(-384,385):
        r = s = 0
        for n,(x,y) in enumerate(eig,1):
            h = sine[((385+j)*n)%1540]
            r += h*x
            s += h*y
        result[j] = (r//Q,s//Q)
    return result


def product(x,y):
    a,b = x
    r,s = y
    return a*r+b*s, a*s-b*r


def mass(data):
    return F(sum(product(z,z)[0] for z in data),Q*Q)


# Fixed exploratory dual, rounded after a finite spectral LP.
# Centers in 1e-11 units. Weights normalized below.
DUAL = [
    (99963649888, 658998467),
    (99712123514, -181540411),
    (99058943432, 59137545),
    (97891757400, -27859028),
    (96456638237, 16483743),
    (94323267090, -10254381),
    (92024548862, 7649181),
    (89112244597, -5772977),
    (85987392225, 4804898),
    (82639391430, -3594125),
    (78256634883, 2845679),
    (74113119656, -2640858),
    (69670596868, 2139431),
    (64303658494, -1827261),
    (59126174533, 1755193),
    (53592458969, -1632923),
    (47657543555, 1660121),
    (42192471580, -1624872),
    (36378168926, 1302956),
    (29184378113, -1186296),
    (23014398208, 1237422),
    (16153718396, -1283215),
    (9893995434, 1329195),
    (2915841095, -1439822),
]
SIGMA = F(999637, 1000000)
UNIT = 10**40


def coeffs(n, a):
    # coefficients of T_n(a*x) in T_j(x) basis
    v, w = [F(1)], [F(0), a]
    for k in range(1, n):
        r = [F(0)]*(k+2)
        for j, b in enumerate(w):
            r[abs(j-1)] += a*b
            r[j+1] += a*b
        for j, b in enumerate(v):
            r[j] -= b
        v, w = w, r
    return w


def chebyshev(x, n):
    t = [1, x]
    for _ in range(1, n):
        t.append(2*x*t[-1]-t[-2])
    return t


def sturm(mass_int, x):
    # Inertia of diag(sqrt(p)) (xI-S) diag(sqrt(p)).
    # Conductance w = p*q/(p+q). Exact rational diagonal and offdiagonal.
    # Outward rounding of pivots in units 1e-45 on the integer weights.
    scale = 10**45
    count = 0
    omega = F(0)
    for j,p in enumerate(mass_int):
        v = mass_int[j+1] if j+1 < len(mass_int) else 0
        edge = F(p*v,p+v)
        center = scale*((x-1)*p+omega+edge)
        if j:
            correction = (scale*omega)**2
            low = (center-correction/low)//1
            high = -((correction/high-center)//1)
        else:
            low, high = center//1, -((-center)//1)
        check(low<=high and low*high>0)
        count += low < 0
        omega = edge
    return count


def certify(p):
    check(min(p)>0 and len(p)==344)
    check(sturm(p, SIGMA)==1 and sturm(p,-SIGMA)==len(p))
    check(sturm(p, F(999636,1000000))==2)
    print("folded columns",len(p),"sigma2 in (0.999636,0.999637)")
    w = coeffs(49,1/SIGMA)
    check(all(x==0 for x in w[::2]) and min(w[1::2])>0)
    check(sum(w)==chebyshev(1/SIGMA,49)[-1])
    check(1/sum(w)<F(".49848") and 1/sum(coeffs(47,1/SIGMA))>F(".522"))
    weights = [x/sum(w) for x in w[1::2]]
    print("degrees",*range(1,50,2))
    print("probabilities",*("%.9f"%x for x in weights))
    print("uniform residual %.10f, mean layers %.8f"%(1/sum(w),
          sum((i+2)*x for i,x in enumerate(weights))))
    # Every possible length through degree 47 tested against one common
    # signed probability mixture at actual nontrivial eigenvalues.
    total = sum(abs(a) for c,a in DUAL)
    radius = F(2,10**11)
    test = [F(0)]*24
    for c, a in DUAL:
        point = F(c,10**11)
        check(0<point-radius<point+radius<SIGMA)
        check(sturm(p,point-radius)-sturm(p,point+radius)==1)
        vals = chebyshev(point,47)[1::2]
        for j, y in enumerate(vals):
            test[j] += F(a,total)*y
    floor = min(test)-47**2*radius
    check(floor>F(".51948"))
    print("24 signed eigenspaces, unavoidable residual > %.8f"%(floor-F("1e-8")))
    return weights


def pair_sum(x,y):
    return (x[0]+y[0],x[1]+y[1])


def column(x, y, j):
    return pair_sum(product(x[j],y[j]),product(x[-j],y[-j]))


def fold(x,y,p):
    return [tuple(a*UNIT//b for a in column(x,y,j))
            for j,b in enumerate(p,41)]


def walk(x,p):
    # Similarity in ratio coordinates. S'=I-diag(p)^(-1) Laplacian.
    y=[list(v) for v in x]
    for i in range(1,len(x)):
        for j in (0,1):
            diff=x[i][j]-x[i-1][j]
            y[i-1][j]+=p[i]*diff//(p[i]+p[i-1])
            y[i][j]-=p[i-1]*diff//(p[i]+p[i-1])
    return y


def sub_twice(b,a):
    return [(2*x-xx,2*y-yy) for (x,y),(xx,yy) in zip(b,a)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


# Fixed scores on each bright cell. First maximum wins.
SCORES = [
    [-121,168,1007,256,-82,38,-52],
    [-325,110,-744,771,-182,47,-79],
    [-216,270,-142,-903,-113,-35,-24],
    [-61,22,34,-10,18,114,1005],
    [4,-77,12,51,-34,-785,-428],
    [-2,-30,40,129,-34,712,-553],
]


def inverse(B):
    n=len(B)
    A=[v+[F(i==j) for j in range(n)] for i,v in enumerate(B)]
    for i in range(n):
        h=next(k for k in range(i,n) if A[k][i])
        A[i],A[h]=A[h],A[i]
        A[i]=[x/A[i][i] for x in A[i]]
        for k in range(n):
            if k!=i:
                A[k]=[x-A[k][i]*y for x,y in zip(A[k],A[i])]
    return list(zip(*(r[n:] for r in A)))+[(F(0),)*n]


TABLE = (
    "444411111522222222733333333344441111111222227773300000111555277773000444555573333444112222733304"
    "115577770000015556677640006666266666666666666633333333334444444444114223223344444111155222222227"
    "333333334444111111122222773330000011115557777730044455555733334441122273330011155777700002255667"
    "666446666666666666666666666333333333346444444421432322323444441111522222222733333333344441111111"
    "222227773300000111155277773000441555553333444112227733304111277770000025556666664446662666666666"
    "666666663333336334444444443143233232344444411152222222227333333334444111111122227777330000011115"
    "557777700044455555733334441122273330011127777700001555666764444416662266666666666666333333333333"
    "444444444343323332444441111222222222733333333344411111112222277733300000111555777773000445555573"
    "333444112222733301111277770000015556663644444666666666666666666633333333333344444444422423323314"
    "444411152222222227333333330441111111122227777330000011115557777700044455555333334441222273330011"
    "122777700001555556764444441662262666666666666333336333334444443444234233323144441115222222222733"
    "333333344411111112222277733000001111555777770004445555533333444112222333001111277770000055555737"
    "744444412222666666666666666333633333344444444442432332311444111152222222273333333330441111111222"
    "227773300000111155277777000444555555333344415222233330111122777700005555557777444444022226666666"
    "666666663363333333444444444444323332111111115522222227333333333304111111112222277730000011111527"
    "777700044555555533344441522333331111127777000755555555557774444444222266266666666666633333333334"
    "444444444423323311111111522222222733333333330411111111222227773000001111122777770004455555533444"
    "445552333331111227770001115577770000055734444442222222666666666666633633333344344431432332323111"
    "111112222222273333333333041111111112227777300000111115777770000455555533444444522333334111122277"
    "300011157777000000255334444422222226666666666666363333333443444444244432315251152222222227333333"
    "333304111111111222777730000111112777777000055555553334444452223333411111222733001115577770000022"
    "255334444422222226666666666633333333334444444423413332222222222222222733333333330411111111112277"
    "770001111111277777000005555555333444445222333334111122277300011157777700000222563334444122222266"
    "666666663333333333334344431434323322222222322222273333333333041111111222277733001111111277777000"
    "000555555733344444522223333441111222733001111577777000022256666644444222222666666666663333333333"
    "443444244444323222222233322227333333333304111111122277773001111111122777770000055555553334444452"
    "222333334411122227330011115777700000222566666644446222226666666666633333333334334444444432322222"
    "222333333333333330001111111112227733300011111122777770000001555557733444441222233333444111222733"
    "300111577777000002256666666644416226266666666666333333333334444444444433222222223333333333333411"
    "111111112222773300001111111227777700000155555773334444122222333334441122227333011115777700000022"
    "666666666644662662666666666633333333333443444444444322222222333333333333041111111112222777330000"
    "111111222777770000005555557333444412222233333444441222233300111157777000001266666666666666666666"
    "666666666333333333334334444444433222222273333333333041111111112222777733000001111112577777000000"
    "555555733344444222223333334444412222333011115777770000012666666666666666666666666666666333333333"
    "333344444444322222227333333044044111111112222277773300001111115527777700000055555573334444422222"
    "333333344441222233330111127777700000166666666666666666666666666666633333333333433444444433222277"
    "773333344444411111112222222773330000011111255777770000005555553333444402222233333333444412222333"
    "341111277773000001666666666666666666666666666666333333333334344444444322227777333334444441111111"
    "222222777333000001111115577777000000555555733344441222223335553334441222223330111122777730000016"
    "666666666666666666666666666663333333333346444444443227733373333044444111111122222277733300000111"
    "111557777700000055555553334444122222001555533444412222333301111277777000001156666666666666666666"
    "666666666663333333333433444444477737333333334444411111112222222773330000011111555777777000005555"
    "553333444412222300115557344444222233330111122777730000001566666666666666666666666666666633333333"
    "334334444444777733333333444441111111222222777773300000111155277777700000555555333344442222000015"
    "555777444422223333311111277777700000011556666666666466626666666666663333333336346444444444444111"
    "155222222227333333330044111111122222777330000011115557777730044455555733334441122273330011155777"
    "700001525566364000666666666666666666666333333336344444444443243232332444411111552222222733333333"
    "304411111112222277773300000111555277773004444555573333444112227733304115277770000025556666660466"
    "666666666666666666663333333363444444444432432332344444111155222222277333333333044111111122222777"
    "330000011115557777730044455555733334441122273330011127777700001555666666440066666666666666666666"
    "633333336634444444444224223223444411111552222222773333333304411111112222277733300000111555577773"
    "000445555553333444112222733301111277770000015556666644444666666666666666666666333333366344444444"
    "442422323244444111155522222277333333333444111111122227777330000011115557777700044455555333334441"
    "122273330011127777700001555566666444446666626666666666666633333333346444444431332232232444411111"
    "552222222733333333344411111111222277733000000111555777770004445555553333444112222333301111277770"
    "000055555677744441466222666666666666666333333334634443443124224232244444111155222222277333333330"
    "441111111122227773330000011115557777700044555555333344441222273330011112777700001555557774444444"
    "222262666666666666636333333443344444442422423223114411115552222222733333333344411111112222277733"
    "000001111555777770004455555533334444122223333011111277770000055555577744444412222266666666666663"
    "663333334343444444344244223211111111552222222273333333334441111111222227773300001111152277770004"
    "445555553333444452223333311111277700015555555555777444444422222666666666666666333333334434443443"
    "123232232111111115222222222333333333441111111112222277330000011115277777000445555555334444455223"
    "333111112277700011157777000005553444444222222226666666666633333443346344334432422232211111111522"
    "222222233333333304411111111222227773000001111527777000005555555334444455523333311111227730001115"
    "577770000022553344444222222266666666663366334334433443344244223223122111115222222227333333330441"
    "111111122227777000011111127777000004555555333444445222333334111122277300011157777700000225533344"
    "442222222666666666636633333333333433433442222222222511122222222333333333441111111112227773300011"
    "111117777700000455555573344444522223333441112227733001115577770000022266633444442222262666666666"
    "363333343343334334334232232222222212222222233333333344111111111127777300011111122777770000005555"
    "553334444412222333334111122277330011155777700000225566666444412222226666666666333334334333443344"
    "223222222222222222233333333333344111111111222777300001111112277777000000555555733344441222233333"
    "441111222733304111577777000002255666666444422222266666666633633333333334333442423223222222232333"
    "333333333334111111111222227730000111111227777700000055555573334444122222333334411122227333011155"
    "777700000022666666664444666226666666666363333333333334334331222222222222333333333333333411111111"
    "222277773000011111122777770000005555557333444442222233333444411222233300111557777000002266666666"
    "666446262266666666666633333333333343433142232222222233333333333400041111111122277733300001111112"
    "277777000000555555733344444222223333334444112222333011115777770000016666666666666666666666666666"
    "663333333333333342444412222222227333333333441111111111222222733330000111111227777700000015555573"
    "334444412222233333344441222233330111157777700000166666666666666666666666666666633333333333334334"
    "414123222222233333333344111111111122222777333000011111152777770000001555555333444441222223333333"
    "444412222333011115277770000011666666666666666666666666666663633333333333433444411222222227333333"
    "344441111111112222277733300001111115577777700000055555533344444222222333333344444222273330111127"
    "777700000116666666666666666666666666666663333333333334334444432722227773333330444111111112222227"
    "773330000111111555777770000005555553334444422222233555333444412222333001111277773000001666666666"
    "666666666666666666666633333333333333344444277777777333333444411111111222222777333000001111155577"
    "777000000555555333444412222230015557334444222223330111122777730000016666666666666666666666666666"
    "663633333333633433444421777333733333344441111111122222277733300001111115527777700000055555533344"
    "441222220001155733444422222333311111227777300000115666666666666666666666666666666333333333334334"
    "444277333333333334444111111122222227777330000011111557777770000005555553334444122220000555577344"
    "442222233334111122777777000001156666666666666616266666666666633333363336346444442"
)


def response(f,gs,p,weights,s,m,cross):
    # Base plus eight slopes. Use fixed table and the old six score rows
    # independently on exactly the same raw outcomes.
    data=[[F(0)]*9 for _ in range(14)]
    ptr=0
    m0,m1=[x*(UNIT//Q) for x in m]
    h0,h1=[x*(UNIT//Q) for x in cross]
    for start in (0,1):
        signals=[fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first=(start+k)%2
            totals=[[0]*9 for _ in range(14)]
            for i in range(-first,len(p),2):
                block=range(max(0,i),min(len(p),i+2))
                mass=sum(p[j] for j in block)
                avgs=[[sum(p[j]*signal[j][l] for j in block)//mass
                       for l in range(2)] for signal in signals]
                (x,y),(a,b)=avgs
                row=[UNIT**2,x*x+y*y-UNIT**2,2*x*UNIT,-2*y*UNIT,
                     a*a+b*b-UNIT**2,2*(a-m0)*UNIT,-2*(b-m1)*UNIT,
                     2*(x*a+y*b-h0*UNIT),-2*(x*b-y*a-h1*UNIT)]
                scores=[dot(d,row[:7]) for d in SCORES]
                for idx in (int(TABLE[ptr]),8+scores.index(max(scores))):
                    for j,v in enumerate(row):
                        totals[idx][j]+=mass*v
                ptr+=1
                for signal,(r,t) in zip(signals,avgs):
                    for j in block:
                        u,v=signal[j]
                        signal[j]=(2*r-u,2*t-v)
            for dest,row in zip(data,totals):
                for j,v in enumerate(row):
                    dest[j]+=v*s*w/(2*Q**2*UNIT**2)
    check(ptr==len(TABLE)==8625)
    print("counts",*[TABLE.count(str(i)) for i in range(8)])
    def complete(data):
        return data+[[F(j==0)-sum(col) for j,col in enumerate(zip(*data))]]
    return complete(data[:8]),complete(data[8:])


def spectral(x,y,p,w,l):
    # Polarized Chebyshev recurrence on the folded chain.
    def form(z):
        return F(sum(t*product(a,b)[l] for a,b,t in zip(x,z,p)),UNIT**2*Q**2)
    terms=[]
    v,u=y,walk(y,p)
    for i in range(1,50):
        if i%2:
            terms.append(form(u))
        v,u=u,sub_twice(walk(u,p),v)
    return s*(form(y)+dot(w,terms))/2


def prod(z,w):
    x,y=z
    r,t=w
    return x*r-y*t,x*t+y*r


def summed(terms):
    return tuple(map(sum,zip(*terms)))


def moments(v):
    b,r,t,h,x,y,u,w=v
    a=-b-h-2*(mx*x-my*y+hx*u-hy*w)
    D=[[(a,0),(r,-t),(x,-y)],
       [(r,t),(b,0),(u,-w)],
       [(x,y),(u,w),(h,0)]]
    M=[[summed(prod(z,t) for z,t in zip(row,col)) for col in zip(*D)] for row in G]
    check(summed(M[j][j] for j in range(3))==(0,0))
    p,im=summed(prod(M[i][j],M[j][i]) for i in range(3) for j in range(3))
    det=(a*b*h-a*(u*u+w*w)-h*(r*r+t*t)-b*(x*x+y*y)
         +2*((r*u-t*w)*x+(r*w+t*u)*y))
    check(im==0 and p>0)
    return p/2,abs(det)*(1-mx**2-my**2-hx**2-hy**2)


def bracket(v):
    p,d=moments(v)
    lo,hi=0,20000000
    def sign(z):
        k=F(z,10**6)
        return k**3-k*p-d
    check(sign(hi)>0)
    while hi-lo>1:
        mid=(hi+lo)//2
        if sign(mid)>0:
            hi=mid
        else:
            lo=mid
    check(sign(lo)<=0<sign(hi))
    return lo


def certify_map(data):
    B=[row[1:] for row in data]
    cols=inverse(B[:-1])
    pairs=[]
    for i in range(9):
        for j in range(i):
            v=[x-y for x,y in zip(cols[i],cols[j])]
            check([dot(r,v) for r in B]==[int(k==i)-int(k==j) for k in range(9)])
            pairs.append((bracket(v),i+1,j+1))
            check(sum(map(abs,v))<50)
    for k,i,j in pairs:
        print("pair",i,j,k)
    high,i,j=max(pairs)
    print("max pair",i,j,high)
    check(11000000<high<11489900)
    margin=1/F("11.49")-F(".0010001")
    check(margin>1/F("11.63"))
    check(margin*F(".8")>1/F("14.54"))
    print("lower gain %.10f retained %.10f"%(margin,margin*F(".8")))


def blind(old,data):
    V=inverse([r[1:7] for r in old[:-1]])
    for j in (0,1):
        v=[-sum(x[i]*r[7+j] for x,r in zip(V,old)) for i in range(6)]
        v+=[int(j==0),int(j==1)]
        check(all(dot(r[1:],v)==0 for r in old))
        new=sum(abs(dot(r[1:],v)) for r in data)/2
        print("blind",j,*("%.10f"%x for x in v),"norm",bracket(v),"TV %.10f"%new)
        check(new>F(".08"))


def controls(data):
    for j,(a,b,m) in enumerate([(1,0,hx),(0,1,-hy)]):
        out=[]
        for sign in (-1,1):
            v=[1,0,0,1,0,0,sign*a,sign*b]
            h=2+2*sign*m
            y=[r[0]+dot(r[1:],v)/h for r in data]
            check(min(y)>0 and sum(y)==1)
            print("control",j,sign,*("%.10f"%z for z in y))
            out.append(y)
        diff=[x-y for x,y in zip(*out)]
        print("negative larger",j,*[i+1 for i,c in enumerate(diff) if c>0])
        print("contrast",j,"%.10f"%(sum(map(abs,diff))/2))


ini,m,cross=start()
f,delay,shift=map(propagate,ini)
p=[column(f,f,j)[0] for j in range(41,385)]
s=F(sum(p),Q**2)
weights=certify(p)
check(F(min(p),Q**2)>F("7e-9"))
print("minimum column %.14f"%F(min(p),Q**2))
mx,my,hx,hy=[F(t,Q) for t in m+cross]
check(mx*mx+my*my<F(".0039")**2 and hx*hx+hy*hy<F(".001")**2)
print("Gram fX TX",*("%.12f"%v for v in (mx,my,hx,hy)))
G=[[(1,0),(0,0),(mx,my)],[(0,0),(1,0),(hx,hy)],[(mx,-my),(hx,-hy),(1,0)]]
data,old=response(f,[delay,shift],p,weights,s,m,cross)
check(data[-1]==old[-1])
for label,record in [("nine",data),("seven",old)]:
    print(label,"f bT rT iT bX rX iX rTX iTX")
    for r in record:
        print(*("%.12f"%z for z in r))
xt,xx=fold(f,delay,p),fold(f,shift,p)
for j,z in enumerate((hx,hy)):
    acc=spectral(xt,xx,p,weights,j)
    check(abs(z*s*s+data[-1][7+j]*(-1)**(j+1)/2-acc)<F("1e-28"))
    print("spectral TX",j,"%.12f"%acc)
certify_map(data)
blind(old,data)
controls(data)
print("PASS")
