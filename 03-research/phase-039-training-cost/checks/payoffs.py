"""An exact comparison on two branches of the 038 electronic reader."""
from ast import literal_eval, parse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from math import isqrt


def check(condition):
    if not condition:
        raise ArithmeticError("finite edge comparison")


def dependency():
    f=Path(__file__).with_name("words.py")
    check(sha256(f.read_bytes()).hexdigest()=="d4a8779b66b8aafe4e9ee54c0292017032e77869c28e1eeb0efc45a0e085468d")
    return run_path(str(f))


w=dependency()
(pos,block,mul,inv,prod,scale,half,add,diff,tensor,transpose,eye,pairs,trace,matrix,rnd)=(
    w[k] for k in ("pos","block","mul","inv","prod","scale","half","add","diff","tensor",
                   "transpose","eye","pairs","trace","matrix","rnd"))
a=F(".000393")

def inputs():
    source,coh,forms=w["source"],w["coh"],w["forms"]
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    common=source("phase-038-common-accuracy/checks/common.py",
        "db1a87af31280d6101bdb6c3e968dfe96c1715b9c0553af22046377c14ce8ef3")
    group=literal_eval(parse(common.read_text()).body[7].value)
    check(sha256(group.encode()).hexdigest()=="0433c5f9db3ee98d921b3804073cd4e3dee2d575f114a51ec9a80c05070aa04c")
    raw,_=tb["setup"]()
    check(len(raw)==len(group)+1==8626)
    d,tr,L=[coh[k] for k in ("d","tr","L")]
    M=[[[0]*9 for _ in range(4)] for _ in range(9)]
    for word,row in zip(group+"8",raw):
        p=sum(x*y for x,y in zip(d,row))/tr
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in L]
        check(a*a+b*b<49)
        for col,z in zip(M[int(word)],[1,a,b,a*a+b*b]):
            for j,y in enumerate(row):
                col[j]+=z*y
    rows=[[block([round(x,13) for x in forms(row)]) for row in label] for label in M]
    A,H,J,Q=w["lift"](rows)
    x,y=w["dirs"][4]
    L=[add(scale(x,h),scale(y,j)) for h,j in zip(H,J)]
    return A,L,Q

# Prices in 10^-12, probes and knots in 10^-8 units. Column amplitudes
# are normalized with the chosen metric. Interleaved real and imaginary parts.
PRICES=[
    [117525325433, 54206716480, 22232354671, 32290133396, 13947288951, 22501169861, 21476550009, 22617191785, 715906512],
    [104996285485, 35155952573, 62802498609, 36414662327, -17784750544, -9785958842, -42381338772, 5613776267, -16345816480],
    [101757755856, 62628429217, 30413909049, -38330191275, -9557900589, -30066298504, -17296744351, 21946885183, 6991724336],
    [121761389791, 49843408509, 145844006583, -40307107812, 8997850297, -727634758, 51478096053, -4335994235, -32021679886],
    [146589780580, 44868342622, 128951186764, 2930852969, 38360823727, -26230434395, 1080754017, -114506947, 30072164151],
    [125775316541, 63056992368, 29072901637, -11903835790, 39915755830, 17298077682, -25841107816, -27332316851, -6541249520],
    [91276669956, 46143521859, 14794772230, 20452690480, -25926108659, -16862135034, 16522150403, -14859848194, 886298417],
    [91492743992, 41186980588, 75281203722, -6329266737, -37677706713, 40367356646, -3304298369, -5596426687, 16343156893],
    [55081464, 436539472357, 393931466973, 8523047, -7872099, 4167113, 64357970, -1725468279, 308731767]]
SECOND=[
    [14453767, -104595, -5471827, 33452007, -70333407, -60704735],
    [16014677, 286175, -7435561, -15746805, -86729519, 43678296],
    [12853126, -193364, 4260188, 8124947, -57315060, -80343518],
    [-98458848, -25192, -4877144, 15029048, -842618, -7562420],
    [6239320, -140280, 9711060, 1820886, -69757340, -70640704],
    [28594319, 66558, 7387119, -4613, 11931470, 3019569, 2551358, 6353390, 78133591, 53271808, -1854871, -2128827],
    [-93260792, -102540, 16158959, 9064545, 24607581, -18481535],
    [12745647, -190442, 4630061, 7597981, -58076832, -79843104],
    [-99262780, -29492, 7730105, 3514384, 6226537, -5687456]]
V=[26134350, 245692, 2350056, -5059774, -91470652, 30044950]
SIGMA=[-60079499, 73232455, -99756716, 155197182, -112066124, 101755770, 24990344, -100597075, 1130975]
BIASED=[3456392, 367662, -14391218, 3415, 14528398, -5736071, -4475847, -8196977, -25594348, 93763660, -1617039, 263298]
BARE=[-99315000, -28117, 7561814, 3401890, 5883063, -5445543]

N=10**8
B=10**10


def design_nodes(k):
    lo,hi=((-85,-40),(57,167),(-116,-36),(82,172),(-145,-82),(74,111),
            (8,73),(-142,-64),(-20,21))[k]
    lo,hi=lo*10**6,hi*10**6
    m=SIGMA[k]
    result=[lo,m,hi]
    for sign in (-1,1):
        d=F(10000)
        while lo<m+sign*d<hi:
            result.append(m+round(sign*d))
            d*=F(118,100)
    return sorted(result)


def integer(A):
    x=[A[i][i] for i in range(3)]
    for i,j in ((0,1),(0,2),(1,2)):
        x.extend((A[i][j],A[i+3][j]))
    return [round(y*10**13) for y in x]


def as_matrix(A):
    return block([F(z,10**13) for z in integer(A)])


def pd(m):
    a,b,c,d,e,f,g,h,k=m
    z=a*b-d*d-e*e
    return a>0 and z>0 and c*z-a*(h*h+k*k)-b*(f*f+g*g)+2*((d*h-e*k)*f+(d*k+e*h)*g)>0


def signs(rows):
    return [[sum(z if i>>k&1 else -z for k,z in enumerate(col)) for col in zip(*rows)]
            for i in range(512)]


def value_function(E,H,Q):
    # Exact upward rounding of the maximum of 512 generalized eigenvalues.
    components=list(zip(signs(list(map(integer,E))),signs(list(map(integer,H)))))
    den=integer(Q)
    last=[0]
    def upper(t):
        cap=0
        prev=last[0]
        for j in [prev]+[i for i in range(512) if i!=prev]:
            u,v=components[j]
            z=[100*(t*r+N*s) for r,s in zip(u,v)]
            def valid(w):
                return pd([w*r-s for r,s in zip(den,z)])
            if valid(cap):
                continue
            l,h=cap,6*B
            check(valid(h))
            while l+1<h:
                m=(l+h)//2
                if valid(m):h=m
                else:l=m
            cap=h
            last[0]=j
        return F(cap,B)
    return upper


def abs_norm(M):
    # Hermitian up to two by two. Enclose both signs of its determinant.
    tr=trace(M)
    if len(M)==2:return abs(tr),abs(tr)
    check(len(M)==4)
    det=(tr**2-trace(mul(M,M)))/2
    if det>=0:return abs(tr),abs(tr)
    return root(tr**2-4*det)


def root(x):
    v=10**15
    s=isqrt(x.numerator*v**2//x.denominator)
    return F(s,v),F(s+1,v)


def value(V,E,H,Q,x):
    R=matrix(V,3,len(V)//6)
    lo=hi=0
    for e,h in zip(E,H):
        z=prod(transpose(R),add(h,scale(x,e)),R)
        y,b=abs_norm(z)
        lo+=y
        hi+=b
    d=trace(prod(transpose(R),Q,R))
    check(d>0)
    return lo/d,hi/d


def pair(E,H,Q,f):
    prices=[block([F(z,10**12) for z in row]) for row in PRICES]
    probe=matrix(V,3,1)
    def test(z):
        return prod(transpose(probe),z,probe)[0][0]
    lower=0
    total=0
    for j,(e,h,D,P) in enumerate(zip(E,H,prices,SECOND)):
        grid=design_nodes(j)
        pos(diff(h,scale(F(grid[0],N),e)))
        pos(diff(scale(F(grid[-1],N),e),h))
        xi=test(h)/test(e)
        lower+=test(e)*value(P,E,H,Q,xi)[0]
        xs=[F(t,N) for t in grid]
        ys=[f(t) for t in grid]
        total+=len(grid)
        for x,y,r,s in zip(xs,ys,xs[1:],ys[1:]):
            b=(s-y)/(r-x)
            pos(diff(D,add(scale(y-b*x,e),scale(b,h))))
    lower/=test(Q)
    cap=F(".9034019")
    pos(diff(scale(cap,Q),add(*prices)))
    check(lower>F(".9034026"))
    print("two calls nodes",total,"bare upper and memory lower x 1e8",int(cap*10**8),int(lower*10**8))


def one(E,H,Q,k):
    for j,(e,h) in enumerate(zip(E,H)):
        pos(diff(e,scale(F(".000024"),eye(6))))
        for m in (-1,1):
            pos(add(scale(F("2.21"),e),scale(m,h)))
        if j<8:
            pos(diff(scale([-1,1,-1,1,-1,1,1,-1][j],h),scale(F(".003"),eye(6))))
    f=value_function(E,H,Q)
    b0=value(BARE,E,H,Q,0)[0]
    q0=value(w["PURIFY"],E,H,Q,0)[1]
    best=f(0)
    check(F(".69889")<b0<best<F(".69890") and q0<F(".491"))
    print("edge",k,"fair lower upper, fixed memory upper x 1e9",
          int(b0*10**9),1+int(best*10**9),1+int(q0*10**9))
    x=F(".95")
    b=f(int(N*x))
    y=value(BIASED,E,H,Q,x)[0]
    print("edge",k,"biased bare upper memory lower x 1e9",1+int(b*10**9),int(y*10**9))
    check(y>b+F(".0004"))
    if k==2:pair(E,H,Q,f)


def fisher(A,H,Q,k):
    # Projective qubit readout fixed for all points in this experiment.
    U=matrix(w["PURIFY"],3,2)
    for i in (-1,0,1):
        if (k==2 and i<0) or (k==5 and i>0):
            continue
        limit=F({-1:54552,0:54542,1:54531}[i],10**5)
        T=scale(0,tensor(Q,Q))
        Xsum=scale(0,Q)
        gain=0
        I=pairs([[0]*3 for _ in range(3)],eye(3))
        for b,h,y,c,(p,q,d,j) in zip(A,H,w["SKEW"][2],
                [181,157,151,175,176,168,160,151,620],w["READOUT"]):
            e=add(b,scale(2*a*i,h))
            pos(diff(e,scale(F(".000024"),eye(6))))
            for s in (-1,1):
                pos(add(scale(F("2.21"),e),scale(s,h)))
            K=add(h,mul(I,scale(F(1,10**8),block(y))))
            check(half(K)==h)
            D=prod(transpose(K),inv(e),K)
            D1=add(rnd(D),scale(F("1e-11"),eye(6)))
            pos(diff(D1,D))
            Xsum=add(Xsum,D1)
            G=diff(Q,scale(F(1000,c),e))
            pos(G)
            T=add(T,tensor(D1,G),scale(F(1000,c),tensor(K,transpose(K))))
            R=scale(F(1,10**8),pairs([[p,d],[d,q]],[[0,j],[-j,0]]))
            for s in (-1,1):
                pos(add(scale(F("1.7"),eye(4)),scale(s,R)))
            gain+=2*trace(prod(transpose(U),h,U,R))-trace(prod(transpose(U),e,U,R,R))
        gain/=trace(prod(transpose(U),Q,U))
        pos(diff(scale(limit,tensor(Q,Q)),T))
        pos(diff(scale(F(".5506"),Q),Xsum))
        check(limit+F(".00009")<gain<1)
        print("edge",k,"point",i,"upper lower x 1e6",int(limit*10**6),int(gain*10**6))


def main():
    A,L,Q=inputs()
    Q=as_matrix(Q)
    pos(diff(Q,scale(F(".9949"),eye(6))))
    H=list(map(as_matrix,L))
    for k,sgn in ((2,1),(5,-1)):
        E=[as_matrix(add(e,scale(sgn*a,h))) for e,h in zip(A,L)]
        fisher(A,L,Q,k)
        one(E,H,Q,k)
    print("PASS")


if __name__=="__main__":
    main()
