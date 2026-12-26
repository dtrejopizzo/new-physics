"""Binary64 stress tests independent of the interval and polynomial implementations."""
import cmath
import math
import random

ETA = 0.8
PI = math.pi
PARAMS = [(1.0904155444972205084,0.,0.,0j),
          (1.1159803384326351418,0.2507723971306807285,0.0428920904025266083,
           -0.0534703497362226624-0.0106206059459595701j)]
TARGETS = [
    [[.028116225440819,.492245607942665,.044788935788378,.434849230828137],
     [.055457559622470,.162507884581589,.244032103889884,.538002451906056]],
    [[.045734380987483,.531668110872484,.039533464019639,.383064044120394],
     [.091507742829796,.194199686135222,.241025535598143,.473267035436839]]]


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


def capture(x,y):
    # Reverse design of a passive two-storage-mode cascade for a finite basis.
    # W is the transfer of storage amplitudes through the already designed suffix.
    w = [[1.,0.],[0.,1.]]
    for s,t in zip(reversed(x),reversed(y)):
        r = [math.sqrt(ETA)*a.conjugate() for a in (s,t)]
        (a,b),(c,d) = w
        u = scale([d*r[0]-b*r[1],a*r[1]-c*r[0]],1/(a*d-b*c))
        c0 = math.sqrt(1-dot(u,u).real)
        # The first two rows [I-uu*/(1+c0), u] are coisometric.
        test(max(abs(sum(w[i][j]*u[j] for j in (0,1))-r[i]) for i in (0,1))<1e-12)
        w = [[w[i][j]-r[i]*u[j].conjugate()/(1+c0) for j in (0,1)] for i in (0,1)]
    test(max(abs(dot(w[i],w[j])-(1-ETA)*int(i==j)) for i in (0,1) for j in (0,1))<1e-11)


def aperture(step,ds):
    (u,v),weight = spectra(step,ds)
    alpha,beta = orth(u,v)
    ev = [scale(plus(alpha,beta,k),2**-0.5) for k in (1j,-1j)]
    def sea(w):
        return [a*t for a,t in zip(w,weight)]
    def state(b):
        return lambda w: plus(sea(w),b,dot(b,w))
    ops = [state(scale(plus(u,v,k),2**-0.5)) for k in (1j,-1j)]
    mean = dot(ev[0],sea(ev[0])).real
    test(abs(mean-.1815704955011756)<1e-8)
    print('dx,ds',step,ds,'mean sea %.10f'%mean)
    for case in (0,1):
        x,y,words,score = inspect(ops,planes(ev,weight,case))
        capture(x,y)
        test(abs((1+score)/2-[.664868861680538,.668734212368631][case])<1e-8)
        print(['retained','free'][case], 'success %.10f'%((1+score)/2))
        for law1,law2 in zip(words,TARGETS[case]):
            test(max(abs(a-b) for a,b in zip(law1,law2))<1e-8)
            print(' '.join('%.10f'%p for p in law1))

def finite():
    rng = random.Random(431)
    def vector(n=5):
        return [complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(n)]
    small = large = 0
    for _ in range(80):
        r = unit(vector())
        def op(sign,amp):
            # 0.5 I + amp rr* +/- 0.1 diag(1,-1,0,0,0).
            def apply(z):
                w = plus(scale(z,.5),r,amp*dot(r,z))
                w[0] += sign*.1*z[0]
                w[1] -= sign*.1*z[1]
                return w
            return apply
        h,k = [[0,0]+scale(vector(3),.25) for i in (0,1)]
        e,v = [1,0,0,0,0],[0,1,0,0,0]
        col = plus(e,h),plus(v,k)
        ops = [op(sign,.25) for sign in (1,-1)]
        x,y,words,score = inspect(ops,col)
        a,b = [dot(z,z).real for z in col]
        p = abs(dot(h,k))**2
        det = a*b-p
        diff = math.sqrt((a+b)**2-4*p)
        t,u = (b-a+diff)/(2*det),(a-b+diff)/(2*det)
        mid = [dot(z,op(0,.25)(z)).real for z in col]
        j = ETA*(mid[1]-mid[0])/det
        test(abs(score-.2*ETA*max(t,u,t-j,u+j))<1e-12)
        test(abs(score-inspect(ops[::-1],col)[3])<1e-12)
        test(abs(tv(*[law(op(sign,0),e,v) for sign in (1,-1)])-.2*ETA)<1e-12)
        test(inspect([op(1,0),op(-1,0)],col)[3] <= .2*ETA+1e-12)
        for _ in range(12):
            angle = rng.random()*PI
            xy = rotate(x,y,math.cos(angle),cmath.exp(2j*PI*rng.random())*math.sin(angle))
            alt = tv(*[law(f,*xy) for f in ops])
            test(alt<=score+1e-12)
            small += int(alt<score-1e-8)
            large += 1
    print('complex five-mode trials 80, rotations',large,'strict losses',small)
    print('label reversal, flat null, decoder, finite storage checks passed')


if __name__ == '__main__':
    aperture(.125,.04)
    aperture(.0625,.025)
    finite()
