"""Run from phase 039 alongside the reviewed checks."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from runpy import run_path
from math import isqrt, factorial


def check(x):
    if not x:
        raise ArithmeticError("volume")


def load(file,digest):
    path=Path(__file__).resolve().parent/Path(file).name
    if not path.is_file():
        path=Path(__file__).resolve().parent.parent/file
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return run_path(str(path))


fc=load('checks/coherent.py','2d861cc18bf5e87af18d0b997692872f3f3c867d2f69550f8215dcc4318871b7')
sp=load('../phase-035-alphabet/checks/spectra.py','c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981')
tb=load('../phase-035-alphabet/checks/table.py','5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286')
forms,G,block,mul,positive,m=[fc[x] for x in ('forms','G','block','mul','positive','m')]
Q,pi,cis=sp["Q"],sp["PI"],sp["cis"]

def tv():
    rows=[]
    scale=10**16
    for row in tb['setup']()[0]:
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        a,b=[round(sum(x*y for x,y in zip(w,row[1:]))/p,10) for w in fc["L"]]
        rows.append((int(a*10**10),int(b*10**10),[round(x*scale) for x in forms(row)]))
    check(len(rows)==8626)
    # Uniform drift in directions spaced by five degrees, up to sign.
    for j in range(36):
        x,y=cis(j*pi//36)
        c=[0]*9
        h=[0]*9
        for a,b,t in rows:
            k=a*x+b*y
            for i,z in enumerate(t):
                c[i]+=k*z
                h[i]+=abs(k)*z
        C,H=[block([F(u,scale*Q*10**10) for u in v]) for v in (c,h)]
        l=F('.043')
        B=mul(C,C)
        positive([[(F('.331')-l/2)*G[i][k]-H[i][k]-B[i][k]/(2*l*F('.995'))-F('.00001')*(i==k)
                    for k in range(6)] for i in range(6)])
    print('TV verified')


def cross():
    rows=[]
    for i in range(4096):
        u=Q//20+(2*i+1)*Q//4096
        a,b=2*pi*u//Q,32*isqrt(u*Q)
        env=cis(pi*(u-21*Q//20)//(2*Q))[0]
        terms=[]
        for angle,z in zip([a,-b,-a-b],[(0,0),m[:2],m[2:]]):
            xx,yy=cis(angle)
            terms.extend([2*env**2*(xx-int(Q*z[0])),2*env**2*(-yy+int(Q*z[1]))])
        rows.append(terms)
    err=F(40000,24*2048**2)+F("1e-9")
    # Preserve the longitudinal mask and evaluate its perpendicular contrast.
    for x,y in fc['dirs']:
        def vec(x,y):
            return [x*fc['L'][0][k]+y*fc['L'][1][k] for k in (1,2,4,5,6,7)]
        a=[int(t*10**15) for t in vec(x,y)]
        selected=[z for z in rows if sum(i*k for i,k in zip(a,z))>0]
        u=[F(2*sum(t),4096*Q**3) for t in zip(*selected)]
        upper=abs(sum(i*z for i,z in zip(vec(-y,x),u)))+sum(abs(i)*err for i in vec(-y,x))+F('1e-9')
        print('cross x 1e9 <=',int(upper*10**9)+1)
        check(upper<F('.0015'))


def lower(x):
    check(0<=x<=14)
    return sum((-x)**i/F(factorial(i)) for i in range(62))


def upper(x):
    return lower(x)+x**61/factorial(61)


def count():
    h,u,s,R,T,b=map(F,['.000393','.3958','.000024','1.365','2.2','5.5'])
    check(1-F('3.142')**2/(2*72**2)>F('.999'))
    check(F('.331')<F('.839')*u*F('.999') and 2*s+R*h*F('.839')<F('.0005'))
    loss=F('2.06')*(F('.00005')*(1+2*s)+F('1.08')*s)+R*F('.000170703')*F('1.036')+F('.0000002')+F('.025')*(F('.08')*F('.116')+F('.00055'))
    g=F('.08')*F('.6376')-loss
    check(h/u*(F('.398')**2+F('7e-7')+2*F('2.06')*F('.041')*F('.08'))<F('.000170703'))
    check(g*h>F('.00005')*(1+2*s)*u and loss+F('.08')*F('.0015')<g*F('.016'))
    check(3*(F('.268')+F('.35')*F('.016')**2)<F('.805'))
    n=29500000
    M=8*h*h*(F('.377')/u)**2*n
    k=F('.0085')
    check(h*h<s*F('.081')**2 and 4/(1-T*F('.081'))<F('4.9'))
    check(k/(1+k*T*T)*(s/(4*h*h)/(1+k*T*T)-F('4.9'))>F('.2646'))
    D=2*b+M+F('.82')
    check(M*(1+k*T*T)<36 and 8*M*k<b/2 and D>12*F('3.142'))
    penalty=F('.18')*upper(8*F('.82'))/8*b/(b-16*M*k)
    boundary=upper(b*T*T/2)*(1+F('3.142')*T*6)
    floor=lower(D*F('.805')/(4*F('3.14159')))-penalty-boundary
    ceiling=F('.05')+F('.95')*upper(b*R*R/2)
    print('failure x 1e9 >=',int(10**9*floor),'required <=',1+int(10**9*ceiling))
    check(floor>F('.056135949')>F('.055655301')>ceiling)
    print('excludes',n,'PASS')


if __name__=='__main__':
    cross()
    tv()
    count()
