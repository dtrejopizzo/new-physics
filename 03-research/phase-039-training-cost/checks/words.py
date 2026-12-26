"""Nine-word calibration. Exact midpoint and one retained two-level memory.
Numerical candidates in 1e-8 units. Proof uses rational matrix inequalities."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from ast import parse, literal_eval


def check(ok):
    if not ok:
        raise ArithmeticError("word slope test failed")


def source(name,digest):
    base=Path(__file__).resolve().parent
    path=base/Path(name).name
    if not path.is_file():
        path=base.parent.parent/name
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return path


coh=run_path(str(source("phase-039-training-cost/checks/coherent.py",
    "2d861cc18bf5e87af18d0b997692872f3f3c867d2f69550f8215dcc4318871b7")))
pos,block,mul,forms,dirs,G=[coh[k] for k in ("positive","block","mul","forms","dirs","G")]
s,t,u=map(F,(".000053",".0001965",".3958"))


def eye(n):
    return [[F(j==i) for j in range(n)] for i in range(n)]


def transpose(x):
    return list(map(list,zip(*x)))


def scale(a,X):
    return [[a*x for x in row] for row in X]


def add(*xs):
    return [[sum(z) for z in zip(*rows)] for rows in zip(*xs)]


def diff(X,Y):
    return add(X,scale(-1,Y))


def inv(A):
    n=len(A)
    rows=[list(map(F,r))+s for r,s in zip(A,eye(n))]
    for j in range(n):
        x=rows[j][j]
        check(x>0)
        rows[j]=[z/x for z in rows[j]]
        for i in range(n):
            if i!=j:
                rows[i]=[a-rows[i][j]*b for a,b in zip(rows[i],rows[j])]
    B=[r[n:] for r in rows]
    check(mul(A,B)==eye(n))
    return B


def prod(*terms):
    A=terms[0]
    for b in terms[1:]:
        A=mul(A,b)
    return A


def half(A):
    return scale(F(1,2),add(A,transpose(A)))


def trace(a):
    return sum(row[i] for i,row in enumerate(a))/2


def pairs(re,im):
    return [x+[-z for z in y] for x,y in zip(re,im)]+[y+x for x,y in zip(re,im)]


def matrix(a,m,n):
    return pairs(*[[[F(a[2*(i*n+j)+h],10**8) for j in range(n)] for i in range(m)]
                   for h in (0,1)])


def tensor(X,Y):
    # Restriction to the unnormalized symmetric basis (ij)+(ji), i<=j.
    def value(i,k,j,l):
        a,b=X[i][k],X[3+i][k]
        c,d=Y[j][l],Y[3+j][l]
        return a*c-b*d,a*d+b*c
    pairs3=[[(i,j),(j,i)] for i in range(3) for j in range(i,3)]
    return pairs(*[[[sum(value(i,k,j,l)[s] for i,j in row for k,l in col)
                     for col in pairs3] for row in pairs3] for s in (0,1)])


def moments():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    common=source("phase-038-common-accuracy/checks/common.py",
        "db1a87af31280d6101bdb6c3e968dfe96c1715b9c0553af22046377c14ce8ef3")
    group=literal_eval(parse(common.read_text()).body[7].value)
    check(sha256(group.encode()).hexdigest()=="0433c5f9db3ee98d921b3804073cd4e3dee2d575f114a51ec9a80c05070aa04c")
    raw,_=tb["setup"]()
    check(len(raw)==len(group)+1==8626)
    d,tr,L=[coh[k] for k in ("d","tr","L")]
    M=[[[0]*9 for _ in range(4)] for _ in range(15)]
    for word,row in zip(group+"8",raw):
        p=sum(x*y for x,y in zip(d,row))/tr
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in L]
        check(a*a+b*b<49)
        weights=[(int(word),1)]
        for k,(x,y) in enumerate(dirs[::2]):
            z=round(a*x+b*y,12)
            weights.extend([(9+2*k,z),(10+2*k,z*z)])
        for idx,weight in weights:
            for col,h in zip(M[idx],[1,a,b,a*a+b*b]):
                val=weight*h
                for j,z in enumerate(row):
                    col[j]+=val*z
    return [[block([round(x,13) for x in forms(row)]) for row in label] for label in M]


def rnd(A):
    return [[round(x,14) for x in row] for row in A]


def lift(rows):
    A,H,J,T=map(list,zip(*rows))
    B0=inv(G)
    L=[add(*H[:9]),add(*J[:9])]
    Y=[mul(B0,h) for h in L]
    h1,h2=[[rnd(scale(1/u,diff(v,half(mul(a,y))))) for v,a in zip(h,A)]
           for h,y in zip([H,J],Y)]
    noise=[]
    for a,h,j,t0 in rows:
        z=t0
        for c,y in zip([h,j],Y):
            z=add(z,scale(-2,half(mul(c,y))),prod(transpose(y),a,y))
        noise.append(rnd(scale(1/u**2,z)))
    Q=add(G,scale(s,add(*noise[:9])))
    pos(diff(Q,scale(F(".9949"),eye(6))))
    return [add(a,scale(s,z)) for a,z in zip(A,noise)],h1,h2,Q

# Skew parameter, favorable input, purification matrix, memory readout.
SKEW=[
    [
        [11129, -194202, -25316, -269270, -458163, 8011, 147157, -137036, 314225],
        [-125564, 132068, 766367, 152379, 18159, -1057464, -651868, -482985, -740856],
        [99682, -644564, -424921, 228679, 1096155, -70630, 1344908, -393428, -236305],
        [-30996, -187197, 584936, 72283, 64709, -1129499, 561265, 1453091, -107486],
        [9047, -451275, -438101, -246448, -924876, 726530, -649418, 317985, -325533],
        [104667, -340622, 72925, 262324, -371866, 732412, 305488, 115925, -290857],
        [73555, 385332, 40578, 668533, -245304, 191097, 210912, -214525, 306758],
        [-41103, 58609, -834163, 45713, -142840, -1056206, 258355, -68293, -665457],
        [-2, -9932803, 9037968, 11416, -9434, -3687, -5602, 18476, -6036020],
    ],
    [
        [-95395, 898613, 137053, 768399, 313855, 344776, 32103, 525665, 192404],
        [-1109473, 201456, -1252116, -213662, -471452, -1683778, 2637862, -1439414, 320928],
        [-244070, 495188, -68217, -381790, -569737, 65301, 390040, 369495, -454851],
        [-1034349, -252696, 269743, 671426, 340356, 2918, -876084, 376872, 136186],
        [1691227, -191812, -606560, -446359, 210685, -1197683, -138481, 83940, -299163],
        [1214200, -388823, 64780, 460562, -176943, -8445, -592072, 41997, -253580],
        [991381, -672596, -120902, -139152, 531607, -69959, 53302, 381163, 142130],
        [873518, -136578, -131120, 590103, -230468, 445439, 1265283, -841222, -344463],
        [0, -273705, 326115, -1598, -1511, -317, 1, -10110498, -5831009],
    ],
    [
        [-23613, 741355, 77588, 681521, 936713, 45284, 263796, 366766, -113785],
        [894676, 427883, 80836, 599709, -659427, 719396, -744693, 292117, 93813],
        [-1345596, 784405, 224628, -808468, -850434, 775564, -391756, 201077, 630269],
        [104862, 228886, 212077, 122738, 176458, 904042, 835359, -1272600, -473655],
        [515563, 150022, -593601, -847380, 617139, -404610, -2296210, -825214, -365463],
        [303635, -453576, -135956, 316306, -700750, -521041, -70637, 156722, 170456],
        [730671, -557216, 21253, -946707, 515134, -242051, 410942, 188935, 85067],
        [-116683, -265879, 96589, 325176, 421889, 209881, 715876, -576612, 140361],
        [1, 1477721, -1256999, 22, -604, -1455, 538, -9978216, 5753712],
    ],
]
PURE=[
    [-99781925, -21006, 2670357, 1371579, 3561894, -4435051],
    [24241967, -32930, -1672966, -568671, -84937794, -46649265],
    [15527916, 304304, 5437346, -2953307, -85195147, 49534306],
    [-99781986, -20980, 2670197, 1377263, 3570797, -4423767],
    [24201937, -33407, -1693482, -564600, -84886574, -46762817],
    [15504279, 304103, 5470500, -2933296, -85243764, 49455562],
]
PURIFY=[-21017349, 11886, -15997782, -301307, 1420555, 3976692, -5206007, 3226785, -2936910, 2107129, 81947859, -50102387]
READOUT=[
    [-50469110, -57891529, -2466770, 3147753],
    [76373470, 71003201, 4152157, 72520],
    [-76212512, -101616636, 1061423, 7120389],
    [86727131, 157871622, -3884295, -307796],
    [-97081633, -118038232, 6080447, -5063627],
    [84051405, 104153177, -1715873, -1578212],
    [37945690, 29022866, -8243579, 993041],
    [-69846574, -99573344, 390212, 1012717],
    [1748524, -812644, 1403786, -1285378],
]

def project(X):
    d=mul(transpose(X),X)
    return trace(d)


def upper(E,H,Q,k):
    sign=1 if k<3 else -1
    im=pairs([[0]*3 for _ in range(3)],eye(3))
    V=scale(0,tensor(Q,Q))
    for e,h,y,c in zip(E,H,SKEW[k%3],[181,157,151,175,176,168,160,151,620]):
        X=add(h,mul(im,scale(F(sign,10**8),block(y))))
        check(half(X)==h)
        D=prod(transpose(X),inv(e),X)
        D1=add(rnd(D),scale(F("1e-11"),eye(6)))
        pos(diff(D1,D))
        B=diff(Q,scale(F(1000,c),e))
        pos(B)
        V=add(V,tensor(D1,B),scale(F(1000,c),tensor(X,transpose(X))))
    cap=F([53560,57951,54537,53563,57947,54548][k],100000)
    pos(diff(scale(cap,tensor(Q,Q)),V))
    return cap


def test(E,H,Q,k):
    lower=0
    v=matrix(PURE[k],3,1)
    for e,h in zip(E,H):
        pos(diff(e,scale(F(".000024"),eye(6))))
        for sign in (-1,1):
            pos(add(scale(F("2.2"),e),scale(sign,h)))
        lower+=prod(transpose(v),h,v)[0][0]**2/prod(transpose(v),e,v)[0][0]
    lower/=prod(transpose(v),Q,v)[0][0]
    cap=upper(E,H,Q,k)
    print("edge",k,"bare x 1e6",int(lower*10**6)-10,int(cap*10**6)+10)
    if k in (2,5):
        R=matrix(PURIFY,3,2)
        gain=0
        for e,h,(a,b,r,j) in zip(E,H,READOUT):
            T=scale(F((1 if k==2 else -1),10**8),pairs([[a,r],[r,b]],[[0,j],[-j,0]]))
            for sign in (-1,1):
                pos(add(scale(F("1.7"),eye(4)),scale(sign,T)))
            gain+=2*trace(prod(transpose(R),h,R,T))-trace(prod(transpose(R),e,R,T,T))
        gain/=trace(prod(transpose(R),Q,R))
        check(gain<1 and gain>cap+F(".00006"))
        print("memory x 1e6",int(gain*10**6)-10)
    check(0<lower<cap<1)


def main():
    A,H,J,Q=lift(moments())
    for k in range(6):
        x,y=dirs[(2*k)%6]
        sign=1 if k<3 else -1
        L=[add(scale(sign*x,h),scale(sign*y,j)) for h,j in zip(H,J)]
        E=[add(a,scale(2*t,h)) for a,h in zip(A,L)]
        test(E[:9],L[:9],Q,k)
        i=9+2*(k%3)
        D=coh["D"]
        score=diff(scale(2*sign/u,L[i]),scale(1/u**2,E[i+1]))
        raw=trace(mul(D,score))/trace(mul(D,Q))
        check(F(".99013")<raw<1)
        print("raw lower x 1e6",int(raw*10**6)-70)
    print("PASS")


if __name__=="__main__":
    main()
