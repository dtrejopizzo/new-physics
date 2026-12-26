"""RU1-3. Cell synthesis adapted from phase 032 checks/converse.py."""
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
    # radius .018, width .005, Cauchy bound 10**7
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
    check(cr**2+ci**2 < (Q*99//100000)**2)
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi),(cr,ci)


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


def pair_sum(x,y):
    return (x[0]+y[0],x[1]+y[1])


def column(x, y, j):
    return pair_sum(product(x[j],y[j]),product(x[-j],y[-j]))


def fold(x,y,p):
    return [tuple(a*UNIT//b for a in column(x,y,j))
            for j,b in enumerate(p,41)]


def cells(f,gs,p,weights,s):
    # Fixed template ratios, all bright detector cells.
    result=[]
    for start in (0,1):
        signals=[fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first=(start+k)%2
            for i in range(-first,len(p),2):
                block=range(max(0,i),min(len(p),i+2))
                mass=sum(p[j] for j in block)
                avgs=[[sum(p[j]*signal[j][l] for j in block)//mass
                       for l in range(2)] for signal in signals]
                result.append((k,mass,avgs))
                for h,(r,t) in enumerate(avgs):
                    for j in block:
                        u,v=signals[h][j]
                        signals[h][j]=(2*r-u,2*t-v)
    check(len(result)==8625)
    return result


ini,m,mTX=start()
f,delay,shift=map(propagate,ini)
p=[column(f,f,j)[0] for j in range(41,385)]
s=F(sum(p),Q**2)
w=coeffs(49,1/SIGMA)[1::2]
weights=[x/sum(w) for x in w]
raw=cells(f,[delay,shift],p,weights,s)

def quantize(raw):
    result=[]
    for k,mass,avgs in raw:
        row=[]
        den=UNIT**2*Q**2*2
        scale=s*weights[k]*mass*10**16
        row.append(scale*UNIT**2//den)
        for (r,t),(x,y) in zip(avgs,((0,0),m)):
            for num in (r*r+t*t-UNIT**2,2*UNIT*(r-x*UNIT//Q),
                        -2*UNIT*(t-y*UNIT//Q)):
                row.append(scale*num//den)
        (a,b),(c,d)=avgs
        r,t=a*c+b*d,a*d-b*c
        for num in (2*(r-mTX[0]*UNIT**2//Q),-2*(t-mTX[1]*UNIT**2//Q)):
            row.append(scale*num//den)
        result.append(row)
    return result



def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def show(x):
    n=abs(x)*10**10//1
    return ("-" if x<0 else "")+f"{n//10**10}.{n%10**10:010d}"



B=10**16
rows=quantize(raw)
rows.append([B*(i==0)-sum(col) for i,col in enumerate(zip(*rows))])

def spectral():
    # Same Newton-Cotes rule as start(), retaining each panel separately.
    n=1600
    nodes=list(rule(20,n))
    ws=[w for u,w in nodes[:20]]+[nodes[-1][1]]
    X,Y,U,V=(F(z,Q) for z in m+mTX)
    den=1-X*X-Y*Y-U*U-V*V
    g=[0,0,U*X+V*Y,V*X-U*Y,0,-X,Y,-U,V]
    h=[int(Q*z/(3*den)) for z in g]
    for i in range(n):
        a=[0]*9
        for j,w in enumerate(ws):
            u=nodes[20*i+j][0]
            p=cis(PI*(u-105*Q//100)//(2*Q))[0]
            t=2*PI*u//Q
            x=-32*sq(u)
            b,c=cis(t)
            d,e=cis(x)
            r,s=cis(x-t)
            f=[Q,0,2*b,-2*c,0,2*(d-m[0]),-2*(e-m[1]),
               2*(r-mTX[0]),-2*(s-mTX[1])]
            for k,z in enumerate(f):
                a[k]+=w*p*p*z
        # response to the mixed state, in the same Q**4 units.
        yield a,a[0]+dot(a,h)//Q


def extend(actions):
    q=rows[-1]
    return [v[:4]+[round(F(-dot(v,q[:4]+q[5:]),q[4]))]+v[4:] for v in actions]


games=[
[[0]*9,[0,10767,2454,-8241,-2171,3370,-38509,1000000,0]],
extend([
    [0]*8,[-13, 81, 5, -98, 17, -245, 9997, 18]]),
extend([
    [-718, 259, 906, 510, 1311, -17, 7050, 1621],
    [-2994, 1523, 958, 21, -902, -1007, 3514, 3714],
    [-3412, 1439, 938, -257, -474, -352, 3279, 5556],
    [-3173, 953, 293, -366, 568, 9, 1311, 6267],
    [4349, -3196, -262, 1805, 4406, 2966, 3497, 2791],
    [-3890, 736, -448, -732, -275, 322, -2546, 5687],
    [-3384, 533, -642, -769, -498, 198, -4187, 4227],
    [-3218, 420, -826, -788, -836, -51, -5500, 2617],
    [-3381, 565, -1034, -736, -1351, -407, -6356, 815],
    [5225, -3455, 214, 1484, 3393, 2915, -5307, -6647],
    [-2148, 865, -998, -448, -1384, -1127, -5116, -2437],
    [-1801, 973, -1227, 147, -2196, -893, -3397, -3907],
    [-1502, 929, -622, 134, -2013, -1408, -1114, -4626],
    [23638, -4555, 958, 183, 4328, 608, 7544, -11946],
    [-1081, 517, 805, -295, -2022, -1047, 3113, -3119],
    [-2510, 1496, 988, 105, -2054, -708, 4215, -612]]),
[[0]*9,[0,0,0,0,0,0,0,0,10000]],
[[0]*9,[0,108,25,-82,-22,34,-385,10000,0]],
extend([
    [-71, 121, -62, 4, 25, -403, 9985, 345],
    [71, -121, 62, -4, -25, 403, -9985, -345]]),
extend([
    [179, 72, -87, -22, -180, -666, 9793, 900],
    [-14, -21, -88, 141, 448, -549, 4432, 7469],
    [-193, -55, -58, 55, 573, 155, -3749, 8943],
    [-264, -53, 19, -14, 125, 947, -10142, 764],
    [114, -16, 61, -68, -413, 244, -5811, -9326],
    [178, 74, 153, -92, -554, -131, 5477, -8749]]),
extend([
    [-714, 298, 56, -68, 616, -53, 7370, 55],
    [2383, -362, -242, -122, -1623, -1931, 11085, 8782],
    [-1325, 5, -250, -277, 820, -50, 4096, 7221],
    [-644, 41, -56, 146, 792, 292, 164, 7293],
    [-1027, 119, -149, 482, 973, 993, -3710, 7079],
    [-493, 51, -3, -100, 683, 571, -6202, 3730],
    [1983, -458, 55, 48, -1369, 181, -15432, -79],
    [-649, 156, 110, 80, 553, 546, -6423, -3783],
    [-636, 192, -139, 76, 119, 396, -3594, -6245],
    [2186, -371, 177, -215, -2404, -773, 1346, -13898],
    [-419, 134, 179, -41, 374, 21, 3773, -6238],
    [-646, 197, 262, -8, 467, -192, 7526, -3918]]),
extend([
    [-684, 298, 884, 455, 857, -221, 6883, 1537],
    [-2762, 1614, 795, 287, -1531, -1319, 3392, 3758],
    [-3097, 1675, 759, 126, -1129, -659, 3166, 5663],
    [-2501, 1056, 555, -461, -308, -524, 1107, 6829],
    [9679, -4366, -363, 1801, 6972, 3309, 4312, 4345],
    [-3320, 954, -338, -1033, -922, -83, -2881, 6075],
    [-2894, 786, -523, -1168, -1040, -140, -4533, 4483],
    [-2709, 817, -695, -1236, -1431, -297, -5843, 2776],
    [-2912, 957, -946, -1103, -2010, -608, -6677, 849],
    [9307, -4277, 175, 1160, 6376, 3580, -6410, -5803],
    [-1914, 875, -1053, -331, -1977, -1530, -5266, -2405],
    [-1699, 1045, -1216, 289, -2659, -1122, -3495, -3894],
    [-1470, 930, -605, 113, -2441, -1587, -1202, -4647],
    [10519, -4356, 806, 1293, 6150, 3321, 10404, -15740],
    [-1064, 515, 789, -296, -2438, -1228, 2979, -3150],
    [-2477, 1477, 975, 104, -2469, -892, 4065, -675]]),
]


def test(C,unit):
    # Scores in 1/unit. Refine the proposed bin selector by an affine ratio.
    raw=sum(max(dot(r,c) for c in C) for r in rows)
    L=23000000
    for rep in range(12):
        intercept=slope=0
        for a,z in panels:
            s,b=max(((10**8-L)*c[0]*z+L*dot(a,c),j) for j,c in enumerate(C))
            t=C[b][0]*z
            intercept+=t
            slope+=dot(a,C[b])-t
        if slope<=0:
            L=23000000
            continue
        top=F(raw,B)-F(intercept,Q**4)
        den=F(slope,Q**4)
        L1=int(top/den*10**8)
        if L==L1:break
        L=L1
    cal=sum(F(max(col)-min(col),unit)*F(100 if i==0 else 202,100) for i,col in enumerate(zip(*C)))
    check(cal<30 and max(sum(map(abs,c)) for c in C)<10*unit)
    if den/unit<F(".00001"):
        print("no useful slope")
        return
    print("game",len(C),show(F(raw,B*unit)),show(F(intercept,Q**4*unit)),show(den/unit),show(cal))
    def cap(e):
        return -((-10**6*(top/unit+F("0.000002")+e*cal))//(den/unit-F(".000001")))
    print("upper millionths",cap(0),cap(F(".0005")))
    return cap(0),cap(F(".0005"))

panels=list(spectral())
v=[0,1,0,0,-1,0,0,0,0]
print("T vs X raw TV",show(F(sum(abs(dot(v,r)) for r in rows),2*B)))
for i,C in enumerate(games):
    print("trial",i)
    val=test(C,1000000 if i==0 else 10000)
    if i==0:check(val==(228871,230561))
print("PASS")

