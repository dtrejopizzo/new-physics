"""Reproduce Paper 02 waveform coordinates. Adapted from the phase 004 direct quadrature."""
import cmath
import math

ETA = 0.8
PI = math.pi
PARAMS = [(1.0904155444972205084,0.,0.,0j),
          (1.1159803384326351418,0.2507723971306807285,0.0428920904025266083,
           -0.0534703497362226624-0.0106206059459595701j)]

def test(flag):
    if not flag:
        raise ValueError('independent check failed')


def dot(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))


def plus(x,y,c=1):
    return [a+c*b for a,b in zip(x,y)]


def scale(x,c):
    return [a*c for a in x]


def unit(x):
    return scale(x,dot(x,x).real**-0.5)


def orth(x,y):
    x = unit(x)
    return x,unit(plus(y,x,-dot(x,y)))


def law(op,x,y):
    a,b = op(x),op(y)
    m,n = ETA*dot(x,a).real,ETA*dot(y,b).real
    both = m*n-abs(ETA*dot(x,b))**2
    p = [both,m-both,n-both,1-m-n+both]
    test(min(p)>-1e-12 and abs(sum(p)-1)<1e-12)
    return p


def tv(p,q):
    return sum(abs(a-b) for a,b in zip(p,q))/2


def rotate(x,y,c,s):
    return plus(scale(x,c),y,s),plus(scale(x,-s.conjugate()),y,c)


def inspect(ops,plane):
    x,y = orth(*plane)
    # Jacobi rotation for the actual compressed covariance difference.
    a,b = [plus(ops[0](u),ops[1](u),-1) for u in (x,y)]
    w = dot(x,b)
    theta = math.atan2(2*abs(w),(dot(x,a)-dot(y,b)).real)/2
    x,y = rotate(x,y,math.cos(theta),cmath.exp(-1j*cmath.phase(w))*math.sin(theta))
    test(abs(dot(x,y))<1e-12 and abs(dot(x,x)-1)+abs(dot(y,y)-1)<1e-12)
    test(abs(dot(x,plus(ops[0](y),ops[1](y),-1)))<1e-12)
    words = [law(op,x,y) for op in ops]
    return x,y,words,tv(*words)


def sinc(v):
    return math.sin(PI*v)/(PI*v) if v else 1.


def spectra(step,ds):
    # Direct midpoint DFT of the two aperture profiles in the logarithmic coordinate.
    indices = range(-round(68/step),round(68/step))
    coords = [(k+.5)*step for k in indices]
    raw = []
    for j in (1,3):
        sample = []
        for x in coords:
            y = math.tanh(x/2)
            val = (sinc(y-j/2)+sinc(y+j/2))*cmath.exp(-1j*PI*1.05*y)
            sample.append(val*step*math.sqrt(ds/(2*PI))/(2*math.cosh(x/2)))
        raw.append(sample)
    out = [[],[]]
    weights = []
    for k in range(-round(13/ds),round(13/ds)+1):
        s = k*ds
        phase = [cmath.exp(1j*s*x) for x in coords]
        for i in (0,1):
            out[i].append(dot(phase,raw[i]))
        weights.append(1/(1+math.exp(-2*PI*s)))
    return out,weights


def solve(lhs,rhs):
    # Modified Gram-Schmidt on four columns.
    q,columns = [],[]
    for col in lhs:
        row = []
        for u in q:
            row.append(dot(u,col))
            col = plus(col,u,-row[-1])
        row.append(math.sqrt(dot(col,col).real))
        columns.append(row)
        q.append(unit(col))
    sol = [dot(u,rhs) for u in q]
    for i in reversed(range(4)):
        sol[i] /= columns[i][i]
        for j in range(i):
            sol[j] -= columns[i][j]*sol[i]
    return sol


def planes(ev,weight,case):
    a,n,m,z = PARAMS[case]
    directions,cols = [],[]
    for u in ev:
        for side in (0,1):
            f,g = [],[]
            for v,t in zip(u,weight):
                d,b = a+n-ETA*t,a-1+m+ETA*t
                p = v/(d*b-abs(z)**2)
                f.append(p*(b if side==0 else -z.conjugate()))
                g.append(p*(-z if side==0 else d))
            directions.append((f,g))
            cols.append([dot(x,y) for x in ev for y in (f,g)])
    sol = solve(cols,[1,0,0,1])
    raw = [[sum(sol[k]*directions[k][j][l] for k in range(4))
            for l in range(len(weight))] for j in (0,1)]
    if case==0:
        raw[0] = ev[0]
    for i in (0,1):
        for j in (0,1):
            test(abs(dot(ev[i],raw[j])-int(i==j)) < 1e-12)
    return raw


def profiles(step,ds):
    (u,v),weight = spectra(step,ds)
    alpha,beta = orth(u,v)
    ev = [scale(plus(alpha,beta,k),2**-0.5) for k in (1j,-1j)]
    def state(b):
        return lambda w: plus([a*t for a,t in zip(w,weight)],b,dot(b,w))
    ops = [state(scale(plus(u,v,k),2**-0.5)) for k in (1j,-1j)]
    x,y,_,score = inspect(ops,planes(ev,weight,1))
    test(abs(score-.3374684247372618)<1e-9)
    # Choose phases by positive overlaps with the two signal lines.
    gates = [scale(g,cmath.exp(-1j*cmath.phase(dot(e,g)))) for e,g in zip(ev,[x,y])]
    out = []
    for j in range(-99,100):
        t = j/200.
        w = 2*math.atanh(2*t)
        factor = 2*math.cosh(w/2)*math.sqrt(ds/(2*PI))
        phase = [cmath.exp(-1j*ds*(k-len(weight)//2)*w) for k in range(len(weight))]
        vals = [factor*dot(phase,g) for g in gates]
        out.append([t,vals[0].real,vals[0].imag,vals[1].real,vals[1].imag])
    return out


if __name__ == '__main__':
    coarse, fine = profiles(.125,.04), profiles(.0625,.025)
    test(max(abs(x-y) for a,b in zip(coarse,fine) for x,y in zip(a,b)) < 1e-8)
    for k in range(1,5):
        print(" ".join("(%.3f,%.5f)"%(r[0],r[k]) for r in fine))
