"""Locality test LN1-LN4. No inputs or random calls.
Run python3 -I -S -B -W error checks/necessary.py. Integer quadrature and open
propagation adapted from phase 029, checks/passive.py. See NECESSITY.md.
"""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("locality test failed")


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


def rule(n, panels, lo, hi):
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
    # radius .008, width at most .005, Cauchy bound 4000
    err = 8000*F(factorial(n), n**(n+1))*F(250,panels)**(n+1)
    check(err < F("5e-10"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield lo+(hi-lo)*j//(n*panels), (hi-lo)*w//panels


def velocity(u):
    return sq(u*(8*Q-u)//Q)


def shift(u, c, s):
    # Momentum p -> p+t at fixed angle t with c=cos(t), s=sin(t).
    w, v = 4*Q-u, velocity(u)
    return 4*Q-(w*c-v*s)//Q, (v*c+w*s)//Q


def cosine(u):
    return cis(PI*(u-105*Q//100)//(2*Q))[0]


def start(t):
    data = [[0, 0] for _ in range(384)]
    c, s = cis(t)
    lo, hi = Q//20, 41*Q//20
    if t > 0:
        lo = shift(lo, c, s)[0]
    elif t < 0:
        hi = shift(hi, c, s)[0]
    check(Q//20 <= lo < hi <= 41*Q//20)
    mr = mi = m = 0
    for u, weight in rule(20, 400, lo, hi):
        v = velocity(u)
        w, v0 = shift(u, c, -s)
        amp = cosine(w)*sq(v0*Q//v)//Q
        phase = 80*(u-w)
        m += weight*amp*amp//Q**2
        a,b = cis(phase)
        mr += weight*amp*cosine(u)*a//Q**3
        mi += weight*amp*cosine(u)*b//Q**3
        amp = weight*amp//sq(2*PI*v//Q)
        r,s1 = Q-u//4, -v//4
        a,b = cis(32*u+phase)
        x,y = amp*a//Q,amp*b//Q
        for line in data:
            x,y = (x*r-y*s1)//Q,(x*s1+y*r)//Q
            line[0] += x
            line[1] += y
    return data, F(m,Q), F(mr*mr+mi*mi,Q**2)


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


def rounded(x):
    a = abs(x)*10**9//1
    return ("-" if x < 0 else "")+f"{a//10**9}.{a%10**9:09d}"


def root(x):
    return F(isqrt(x*Q**2//1),Q)


def flight(t):
    data,m,o = start(t)
    wave = {j:z for j,z in propagate(data).items() if abs(j)>40}
    return wave,m,o


def measures(t):
    wave,m,o = flight(t)
    loss = m-ref*mass(wave.values())
    residual = []
    for j,(x,y) in wave.items():
        a,b = target[j]
        r,h = cis(t*abs(j))
        residual.append((x-(a*r-b*h)//Q,y-(a*h+b*r)//Q))
    rr = ref*mass(residual)
    print("tilt",rounded(F(t,Q)),"m",rounded(m),"overlap^2",rounded(o),
          "loss",rounded(loss),"r",rounded(root(rr)))
    return m,o,loss,rr


def pairs(t):
    weights = (969,990) if t == 14*Q//1000 else (984,989)
    # Young's inequality applied separately to both signs.
    m0 = o0 = loss = penalty = 0
    for angle,k in zip((t,-t),weights):
        lam = F(k,1000)
        m,o,l,rr = measures(angle)
        m0 += lam*m/2
        o0 += lam*o/2
        loss += lam*l/2
        penalty += lam/(1-lam)*(root(rr)+F("1e-7"))**2/2
    return m0,o0,loss,penalty


def test(t, pair, depth, goal, relaxed, lower):
    n = 2*depth-1
    check(0 < n*t < PI)
    # Each weighted mass, overlap squared, loss and offset errs by < E.
    m,o,loss,penalty = pair
    E = F("1e-6")
    sn = F(cis(n*t//2)[1],Q)**2
    offset = (ref**2-1)+ref**2*sn
    b = m-E
    check(b > 0 and relaxed < F(1,4))
    cost = loss+E+penalty+offset+E
    qmin = (b-o-E)/4-cost
    relaxed_min = qmin-relaxed*b
    check(qmin > lower and relaxed_min > goal+relaxed)
    actual = (goal+cost)/b
    needed = (1-(o+E)/b)/4
    check(0 < actual < needed)
    print("max depth",depth,"qf >",rounded(qmin),"relax",rounded(relaxed),
          "qf >",rounded(relaxed_min))
    print("qf cap",rounded(goal),"mixture q <",rounded(actual+F("1e-9")),
          "required >",rounded(needed))
    # Alternative bound for variable pulse durations.
    action = {15:F("14.6"),16:F("15.5"),17:F("16.3")}[depth]
    qtime = (b-o-E)/4-loss-E-penalty-(ref**2-1)-E
    qtime -= F(t,Q)**2*(action**2+action/2)
    check(qtime > goal)
    print("cap",rounded(goal),"action >",rounded(action),"qf would exceed",
          rounded(qtime))


target,m0,o0 = flight(0)
ref = mass(target.values())
check(abs(1-m0)+abs(1-o0)<F("1e-12"))
print("s",rounded(ref),"pair loss",rounded(1-ref**2))
t = 14*Q//1000
for14 = pairs(t)
test(t,for14,15,F(".005"),F(".001"),F(".0080"))
test(t,for14,16,F(".000141"),F(".001"),F(".0023"))
t = 6*Q//1000
for6 = pairs(t)
test(t,for6,17,F(".000141"),F(0),F(".000250"))
test(t,for6,17,F(".000043"),F(0),F(".000250"))
print("PASS")
