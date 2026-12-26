"""Planar disk TV using a matrix quadratic majorant. Run from phase 039."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from runpy import run_path
from math import isqrt, factorial

def check(x):
    if not x:
        raise ArithmeticError("ring check")

path=Path(__file__).resolve().with_name("volume.py")
check(sha256(path.read_bytes()).hexdigest()=="e693beb10d399b795f07f50a7b49768306f28acbfc32bb80ecb1ed189bcf1d46")
vol=run_path(str(path))
fc,sp,tb,forms,G,block,mul,positive,m,Q,pi,cis=[vol[k] for k in "fc sp tb forms G block mul positive m Q pi cis".split()]
h,u,R,Y,T,b=map(F,[".000394",".3958","1.625","1.63","2.75","4"])
s=h*Y*u/5
I=block([1,1,1,0,0,0,0,0,0])
def add(*zs):
    return [[sum(c*M[i][j] for c,M in zs) for j in range(6)] for i in range(6)]

A=add((1,I),(-1,G))
J=I
for _ in range(4):
    J=add((1,I),(1,mul(J,A)))

def angle(i,n):
    return tuple(F(a,Q) for a in cis(i*pi//n))

def tv(raw,cols):
    d=10**10
    scale=10**16
    rows=[]
    for row in raw:
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        a,b=[round(sum(x*y for x,y in zip(w,row[1:]))/p,10) for w in fc["L"]]
        rows.append((int(a*d),int(b*d),[round(x*scale) for x in forms(row)]))
    check(len(rows)==8626)
    C1,C2,U,_,V=map(block,cols)
    L=add((1,mul(mul(C1,J),C1)),(1,mul(mul(C2,J),C2)))
    D=add((1,U),(1,V),(-1,L),(-F('.31'),G))
    C=[C1,C2,D]
    left=[mul(c,J) for c in C]
    right=[mul(J,c) for c in C]
    # Angles on a circumscribed 48-gon. Units 1/f for t, 1/e for c.
    e=10*d
    f=e*d
    for index in range(48):
        x,y=[round(z*d) for z in angle(index,24)]
        M=[[0]*9 for _ in range(10)]
        for a,b,w in rows:
            t=10*(a*x+b*y)+a*a+b*b-31*d*d//100
            z=max(abs(t),48*f//1000)
            q=[10*x+2*a,10*y+2*b,d]
            vals=[(z*z+t*t)*scale//(2*z*f)]
            vals+=[t*r*scale//(z*e) for r in q]
            vals+=[q[i]*q[j]*f*scale//(2*z*e*e) for i in range(3) for j in range(i+1)]
            for r,value in zip(M,vals):
                for i,w0 in enumerate(w):
                    r[i]+=value*w0
        M=[block([F(z,scale*scale) for z in v]) for v in M]
        Z=add((1,M[0]),(F('.1'),L))
        k=4
        for i in range(3):
            Z=add((1,Z),(-F('.5'),mul(M[i+1],right[i])),(-F('.5'),mul(left[i],M[i+1])))
            for j in range(i+1):
                Z=add((1,Z),(1,mul(mul(left[i],M[k]),right[j])))
                if j!=i:
                    Z=add((1,Z),(1,mul(mul(left[j],M[k]),right[i])))
                k+=1
        positive(add((F('.307'),G),(-1,Z),(-F('.0005'),I)))
    check(Y*(1-F('3.142')**2/(2*48**2)-F('1e-9'))>R)
    check(Y*h*F('.307')/u+2*s*s<F('.0005'))
    print("48 directions TV cap .307 radius",R)

def band(cols):
    rows=[]
    N=16384
    for i in range(N):
        t=Q//20+(2*i+1)*Q//N
        a,b=2*pi*t//Q,32*isqrt(t*Q)
        env=cis(pi*(t-21*Q//20)//(2*Q))[0]
        terms=[]
        for ang,z in zip([a,-b,-a-b],[(0,0),m[:2],m[2:]]):
            xx,yy=cis(ang)
            terms.extend([2*env**2*(xx-int(Q*z[0])),2*env**2*(-yy+int(Q*z[1]))])
        rows.append((terms,env**2))
    err=F(40000,24*(N//2)**2)+F("1e-9")
    for j in range(24):
        x,y=angle(j,24)
        h0=fc["direction"](j,x,y,cols)
        h1=fc["direction"](j,-y,x,cols)
        coeff,other=[[v[k] for k in (1,2,4,5,6,7)] for v in (h0,h1)]
        a=[int(t*10**15) for t in coeff]
        pairs=[(z,r) for z,r in rows if sum(i*k for i,k in zip(a,z))>0]
        prob=F(2*sum(r for z,r in pairs),N*Q**2)
        check(abs(prob-F(".5"))+err<F(".002"))
        vals=[F(2*sum(t),N*Q**3) for t in zip(*(z for z,r in pairs))]
        lower=sum(i*z-err*abs(i) for i,z in zip(coeff,vals))-F("1e-9")
        upper=abs(sum(i*z for i,z in zip(other,vals)))+sum(abs(i)*err for i in other)+F("1e-9")
        check(lower>F(".6381") and upper<F(".0015"))
        for k,cap in enumerate(map(F,[".021",".021",".32"])):
            check(sum((abs(q)+err)**2 for q in vals[2*k:2*k+2])<4*cap**2)
    print("24 masks above .6381 cross below .0015")


def lower(x):
    check(0<=x<=16)
    return sum((-x)**i/F(factorial(i)) for i in range(76))
def upper(x):
    return lower(x)+x**75/factorial(75)

def count():
    pi0,pi1=F('3.14159'),F('3.142')
    check(1/(1-(pi1/48)**2/2)<F('1.004'))
    tilt=h/u*(F('.398')**2+F('7e-7')+2*F('2.06')*F('.041')*F('.08'))
    check(tilt<F('.000173'))
    loss=F('2.06')*(F('.00005')*(1+2*s)+F('1.08')*s)+R*tilt*F('1.004')+F('.0000002')+F('.025')*(F('.08')*F('.116')+F('.00055'))
    g=F('.08')*F('.6381')-loss
    width=F('.00005')*(1+2*s)*u/(g*h)
    check(g>0 and loss+F('.08')*F('.0015')<g*F('.018'))
    a=F('.785')
    t=pi1/48
    check((t-t**3/6+t**5/120)/(1-t*t/2)<F('.06556'))
    t+=F('.018')
    check(t/(1-t*t/2)**3<F('.1'))
    area=12*(F('.06556')+F('.1')*F('.018')**2)*width**2
    print('area x 1e9 <=',1+int(area*10**9))
    check(area<F(".784820105")<a)
    N=33500000
    M=8*h*h*(F('.377')/u)**2*N
    k=F('.0037')
    c=s/(4*h*h)
    z=F('.056')
    q=12
    check(h*h<s*z*z and 0<T*z<1 and q*z*z/(1-T*z)**2<2)
    check(k/(1+k*T*T)*(c/(1+k*T*T)-q/(2*(1-T*z)))>F('.25'))
    margin=F('.5')
    D=2*b+M+margin
    check(M*(1+k*T*T)<49 and q*M*k<b/2 and D>12*pi1)
    check(pi1*T*T/a*upper(F('3.5'))<1 and (a+F('3.5')/3)/(4*pi0)<F('.18'))
    check(F(1,3)+upper(3*a)*a<F('.5'))
    penalty=F('.18')*upper(q*margin)/q*b/(b-2*q*M*k)
    boundary=upper(b*T*T/2)*(1+pi1*T*7)
    check(lower(D*a/(4*pi0))>0)
    floor=lower(D*a/(4*pi0))-penalty-boundary
    ceiling=F('.05')+F('.95')*upper(b*R*R/2)
    print('failure x 1e9 >=',int(10**9*floor),'required <=',1+int(10**9*ceiling))
    check(floor>F(".055394481")>F(".054831766")>ceiling)
    print('excludes',N,'PASS')

def main():
    raw,_=tb["setup"]()
    cols=fc["moments"](raw)
    band(cols)
    tv(raw,cols)
    count()
if __name__=="__main__":
    main()
