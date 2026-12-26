"""Clocked, noninteracting control NP1-NP5. No inputs or random calls.
Run python3 -I -S -B -W error checks/passive.py. See PASSIVE.md for
the continuum and fixed-point error bounds. Q is the integer scale.
"""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("clocked comparison failed")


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


def rule(n, panels):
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
    # radius .008, width .005, Cauchy bound 4000
    err = 8000*F(factorial(n), n**(n+1))*F(250,panels)**(n+1)
    check(err < F("5e-10"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield Q//20+2*Q*j//(n*panels), 2*Q*w//panels


def start():
    data = [[[0, 0] for _ in range(384)] for j in range(3)]
    mr = mi = 0
    for u, weight in rule(20, 400):
        v = sq(u*(8*Q-u)//Q)
        phi = cis(PI*(u-105*Q//100)//(2*Q))[0]
        amp = weight*phi//sq(2*PI*v//Q)
        phase = -32*sq(u)
        a,b = cis(phase)
        mr += weight*phi*phi*a//Q**3
        mi += weight*phi*phi*b//Q**3
        r, s = Q-u//4, -v//4
        init = [cis(32*u+t) for t in (0, 2*PI*u//Q, phase)]
        x, y = amp, 0
        for j in range(384):
            x,y = (x*r-y*s)//Q,(x*s+y*r)//Q
            for line,(a,b) in zip(data,init):
                line[j][0] += x*a-y*b
                line[j][1] += y*a+x*b
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi)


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


def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def rounded(x):
    a = abs(x)*10**9//1
    return ("-" if x < 0 else "")+f"{a//10**9}.{a%10**9:09d}"


def compression(f,g,m,ref):
    rows = [[0]*3 for _ in range(3)]
    fp = [0]*3
    for j in f:
        t = abs(j)
        if not 41 <= t < 230:
            continue
        k = 2 if t < 165 or t >= 220 else 1 if t < 210 else 0
        a = product(f[j],f[j])[0]
        b = product(g[j],g[j])[0]
        r,s = product(f[j],g[j])
        fp[k] += a
        rows[k][0] += b-a
        rows[k][1] += 2*(Q*r-a*m[0])
        rows[k][2] -= 2*(Q*s-a*m[1])
    A,B,C = rows = [[ref*x/(Q**2 if j == 0 else Q**3)
                     for j,x in enumerate(row)] for row in rows]
    for s,row in zip(fp,rows):
        print("p_f and map",rounded(ref*s/Q**2),*(rounded(x) for x in row))
    det = dot(A,cross(B,C))
    vs = [[x/det for x in v] for v in (cross(B,C),cross(C,A),cross(A,B))]
    vs.append([0,0,0])
    # Differences of two report laws, fourth coordinate implicit.
    for u in vs:
        for v in vs:
            b,r,s = [x-y for x,y in zip(u,v)]
            check(abs(b) < 13 and (13-abs(b))**2 > F(19,16)**2*(r*r+s*s))
    tv = (sum(abs(v[0]) for v in rows)+abs(sum(v[0] for v in rows)))/2
    print("TV",rounded(tv),"success",rounded((1+tv)/2),"inverse < 13 on computed map")
    # f+(1-i)g/2, with incident normalization.
    norm = F(3,2)+F(m[0]+m[1],Q)
    held = [ref*s/Q**2+(row[0]+row[1]-row[2])/(2*norm) for s,row in zip(fp,rows)]
    print("held",*(rounded(x) for x in held+[1-sum(held)]))
    return tv


def parity(wave):
    result = []
    for j in range(41,385):
        for sign in (-1,1):
            a,b = wave[j]
            c,d = wave[-j]
            result.append(F((a+sign*c)**2+(b+sign*d)**2,2*Q**2))
    return result


ini, m = start()
out = [propagate(x) for x in ini]
weights = [mass(w[j] for j in w if abs(j)>40) for w in out]
for x,w in zip(ini,weights):
    print("start loss",rounded(1-mass(x)),"total loss",rounded(1-w))
ref = weights[0]
check(1-ref < F(".0000145"))
print("spatial overlap", *(rounded(F(t,Q)) for t in m))
check(compression(out[0],out[1],(0,0),ref)>F(".2218"))
check(compression(out[0],out[2],m,ref)>F(".4491"))
for k in (1,2):
    dist = (sum(abs(x-y) for x,y in zip(parity(out[0]),parity(out[k])))
            +2-weights[0]-weights[k])/2
    print("full mirror TV upper estimate",rounded(dist))
    check(k != 1 or dist < F(".226"))
check(F(1,13)-F(".0001")>F(1,14))
ell=F(".000015")
dark=1-(1-ell)**2*3/(3+ell)
check(dark<F(".000036"))
print("one-mode ideal rejection upper",rounded(dark))
print("PASS")
