"""Integrate two-lobe Zak records, in units L=1. CPython binary64, no input."""
from math import pi, sin, cos, sqrt, fsum

eta = 4/5
bound = eta*27/(8*pi*pi+27)
a = sqrt(bound/eta)
cp, cm = sqrt((1+a)/2), sqrt((1-a)/2)
axes = [tuple(s*(i == k) for i in range(3)) for k in range(3) for s in (1,-1)]
check_axes = len(set(axes)) == 6
probes = axes + [(0.11,-0.62,0.47),(0.,0.,0.)]


def check(q, what):
    if not q:
        raise ArithmeticError(what)


def mass(lo,hi):
    return 2*(hi-lo)-(sin(4*pi*hi)-sin(4*pi*lo))/(2*pi)


def pixel(j,shift):
    # Half-cell apertures, including the wrapped interval. Direct overlap.
    f,g,h = 0.,0.,0.
    for o in (-1,0):
        lo = shift+j/2+o
        for i,(u,v) in enumerate(((cp,cm),(cm,-cp))):
            x,y = max(lo,i/2),min(lo+0.5,(i+1)/2)
            if x<y:
                z = mass(x,y)
                f += z*u*u
                g += z*v*v
                h += z*u*v
    return f,g,h


def law(r,shift):
    # Trace against the integrated effect, no use of expected score vectors.
    x,y,z = r
    p = []
    for j in range(2):
        f,g,h = pixel(j,shift)
        for k in range(3):
            lo,hi = (2*k-1)*pi/3,(2*k+1)*pi/3
            re,im = sin(hi)-sin(lo),cos(lo)-cos(hi)
            check(f*g*(hi-lo)**2 >= h*h*(re*re+im*im)-1e-12, 'positivity')
            value = ((hi-lo)*(f*(1+z)+g*(1-z))/2+h*(x*re+y*im))
            p.append(eta*value/(2*pi))
    p.append(1-eta)
    check(min(p)>=0 and abs(fsum(p)-1)<1e-12,'normalization')
    return p


def compare(v,w):
    return max(abs(x-y) for x,y in zip(v,w))


def margins(p):
    return [sum(p[:3]),sum(p[3:6])]+[p[k]+p[3+k] for k in range(3)]+[p[-1]]


def verify(d):
    laws = [law(r,d) for r in probes]
    p0 = laws[-1]
    slopes = [[(x-y)/2 for x,y in zip(laws[2*i],laws[2*i+1])] for i in range(3)]
    J = [[fsum(x*y/p for x,y,p in zip(u,v,p0)) for u in slopes] for v in slopes]
    predicted = (1-4*d+sin(4*pi*d)/pi)**2*bound
    error = max(abs(J[i][j]-predicted*(i==j)) for i in range(3) for j in range(3))
    check(error<1e-9, 'frame')
    check(compare(margins(laws[0]),margins(laws[1]))<1e-12,'marginal alias')
    if d==.25:
        check(max(compare(p0,p) for p in laws)<1e-12,'blind alignment')
    else:
        for r,p in zip(probes,laws):
            out = [fsum(t*(x-y)/y for t,x,y in zip(u,p,p0))/predicted for u in slopes]
            check(compare(out,r)<1e-9,'inversion')
    print('offset %.4f    Fisher %.12f    x antipodes TV %.12f' %
          (d,J[0][0],fsum(abs(x-y) for x,y in zip(laws[0],laws[1]))/2))
    if d in (0,.25):
        for label,p in zip(('+x','-x','+y','-y','+z','-z'),laws):
            print(label,' '.join('%.10f'%x for x in p))


check(check_axes, 'six distinct probes')
print('a %.12f   optimum %.12f   inverse %.12f' % (a,bound,1/sqrt(bound)))
print('central raw squared risk coefficient %.10f, continuous-phase ceiling %.10f' %
      (3/bound,eta/3))
for shift in (0,.0625,.125,.1875,.25,.3125,.375,.4375,.50):
    verify(shift)
print('PASS: effects, eight inputs, nine offsets, inversion, paired and marginal nulls')
