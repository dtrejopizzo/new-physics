from math import exp,sin,cos,sqrt,pi
N=400
def ramp(t):return 4*(t+exp(-t)-1) if t>0 else 0
def c(t,a,b):return ramp(t-a)-ramp(t-a-.25)-ramp(t-b)+ramp(t-b-.25)
for j in range(11):
    u=j/10
    e=0
    f=g=0j
    for i in reversed(range(N)):
        t=(i+.5)/N
        x=t-.6
        y=(1-u)*c(t,0,.375)+u*c(t,.25,.75)
        w=y*exp(-e/2-y*y/(4*N))/N*complex(cos(5*x),sin(5*x))
        e+=y*y/N
        f+=w*sin(3*x)/x/sqrt(3*pi)
        g+=w*(cos(3*x)-cos(5*x))/x/sqrt(2*pi)
    R=f*g.conjugate()
    a,b=R.real,-R.imag
    p=.001+.45*(1-exp(-e)+abs(f)**2+abs(g)**2)
    v=(.024**2*(7*a-4*b)**2+.008**2*(4*a+7*b)**2)/65
    print(j,*[round(x,6) for x in [p,a,b,81000*v/p/(1-p),sqrt(a*a+b*b)*.9/p]])
