"""Deterministic audit. Rigorous rational enclosures and separate float diagnostics."""
from fractions import Fraction as F
from math import factorial, isqrt, sqrt
from cmath import exp, pi


def need(test):
    if not test:
        raise ArithmeticError("reference limit audit failed")


def show(name, lo, hi):
    def fmt(n):
        return str(n//10**11)+"."+str(n%10**11).zfill(11)
    need(0 <= lo <= hi)
    print(name, "["+fmt(lo*10**11//1)+", "+fmt(-(-hi*10**11//1))+"]")


def higher(x, d):
    # Sylvester criterion for x I - M^T M, BOTH parity blocks.
    a, b = x.numerator, x.denominator
    for parity in (0,1):
        prev, cur = 0, 1
        for j in range(parity,d+1,2):
            diag = (1 if j>0 else 0)+(2 if j<d else 0)
            prev, cur = cur, (a-b*diag)*cur-2*b*b*prev
            if cur <= 0:
                return False
    return True


def bound(d):
    a,b=F(0),F(6)
    for _ in range(55):
        mid=(a+b)/2
        if higher(mid,d):
            b=mid
        else:
            a=mid
    return a,b


def ladder():
    root=isqrt(2*10**50)
    r,R=F(root,10**25),F(root+1,10**25)
    lo,hi=3+2*r,3+2*R
    limits=[bound(d) for d in range(1,65)]
    for d,(a,b) in enumerate(limits,1):
        if d<=6 or d in (8,10,12,28,30,32):
            show("tagged "+str(d),a,b)
            show("rms "+str(d),F(5,4)/b,F(5,4)/a)
    for pct in (90,99):
        for d,(a,b) in enumerate(limits,1):
            if a>hi*pct/100:
                print("first strictly above",pct,d)
                break
            need(b<lo*pct/100)
        else:
            raise ArithmeticError("increase cutoff")
    show("balanced D2 precision",lo/2,hi/2)
    show("balanced D2 product",F(5,2)/hi,F(5,2)/lo)
    eta,h=F(4,5),F(1,10)
    u=h*h/2
    # V/sqrt(2) = 1/2. Alternating exponential brackets.
    t=sum((-u)**k/factorial(k) for k in range(8))
    low=eta*t*(1-u)*(1+(2-u)/R)/2
    high=eta*(t+u**8/factorial(8))*(1-u)*(1+(2-u)/r)/2
    show("finite minimum singular value",low,high)
    gaussian=F(74341,100000)
    n=1750000
    tol,bias=F(3,1000),F(1,1000)
    err=2*(tol+bias)/h
    show("decision interval",gaussian+err,low-err)
    need(gaussian+err<F(85,100)<low-err)
    x=n*tol**2/2
    risk=16/sum(x**k/factorial(k) for k in range(48))
    show("test risk upper",0,risk)
    need(risk<F(7,1000))
    print("incidents",4*n)


def ports():
    # Sum the physical rows over total number including edge sectors.
    r=[.5,1/sqrt(2),.5]
    for z in (.1/sqrt(2),.1j/sqrt(2),.2-.15j):
        u=abs(z)**2
        f=[-z.conjugate(),1-u,z*(2-u)/sqrt(2)]
        mean=0j
        for s in range(5):
            x,y,w=[f[i]*r[s-i] if 0<=s-i<=2 else 0 for i in range(3)]
            for i in range(3):
                a=exp(2j*pi*i/3)
                mean+=a*abs(-a*x+y+a.conjugate()*w)**2*exp(-u)/3
        want=exp(-u)*(z*(1-u)*(1+(2-u)/sqrt(2))/sqrt(2)
                      +z.conjugate()**2*(2-u)/(4*sqrt(2)))
        need(abs(mean-want)<2e-15)
    print("three-port diagnostic PASS")


def phase_check():
    # Compare raw derivatives, including a rotated non-isotropic target.
    for fraction in (.5,.23):
        rem=fraction
        p=1/sqrt(2)
        c=complex(sqrt(p))
        phase=1+0j
        info=[0.,0.,0.]
        groups=[]
        for k in range(100):
            n=2*k
            w=(n+1)*p/2
            use=(rem>=w)
            if use:
                rem-=w
            g=.37+(0 if use else pi/2)
            d=exp(1j*g)
            odd=phase*d
            phase*=-d*d
            p*=(n+1)/(2*(n+2))
            nxt=phase*sqrt(p)
            x,y=sqrt(n+1)*c,sqrt(n+2)*nxt
            groups.append((x,y,odd,w,int(not use)))
            for prob in (.24,.76):
                for sign in (-1,1):
                    row=sign*odd.conjugate()*sqrt(prob/2)
                    a=sqrt(2)*(row*(x-y)).real
                    b=sqrt(2)*(1j*row*(x+y)).real
                    for h,v in enumerate((a*a,a*b,b*b)):
                        info[h]+=v
            c=nxt
        need(abs(rem)<1e-14)
        a,b=exp(.37j).real,exp(.37j).imag
        vals=[fraction*a*a+(1-fraction)*b*b,(2*fraction-1)*a*b,
              fraction*b*b+(1-fraction)*a*a]
        target=[2*(3+2*sqrt(2))*z for z in vals]
        need(max(abs(v-u) for u,v in zip(info,target))<2e-12)
        for eps in (1e-4,1e-8):
            mass=[0.]*3
            deriv=[0j]*3
            for i,(x,y,o,w,k) in enumerate(groups):
                x*=sqrt(1-6*eps)
                y*=sqrt(1-6*eps)
                if i==0:
                    x=sqrt(abs(x)**2+5*eps)
                b=o.conjugate()*sqrt(eps*w)
                mass[k]+=eps*w
                deriv[k]+=sqrt(2)*complex((b*(x-y)).real,(1j*b*(x+y)).real)
            mass[2]=1-sum(mass)
            deriv[2]=-sum(deriv)
            got=[sum(h(z)/p for z,p in zip(deriv,mass)) for h in
                 (lambda z:z.real**2, lambda z:z.real*z.imag, lambda z:z.imag**2)]
            need(max(abs(u-v) for u,v in zip(target,got))<100*eps)
    print("two-level reference and rare-label diagnostics PASS")


if __name__=="__main__":
    ladder()
    ports()
    phase_check()
    print("PASS")
