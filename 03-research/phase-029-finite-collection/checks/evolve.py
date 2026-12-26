"""Fixed two-guide evolution. Run in isolation with the reviewed step.c."""
from decimal import Decimal as D, getcontext
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

getcontext().prec = 78
pi = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628621")
R, N, B = 384, 1152, 128


def check(ok):
    if not ok:
        raise ArithmeticError("finite evolution")


def cis(x):
    x = x.remainder_near(2*pi)
    t = -x*x
    a = b = c = s = D(1)
    for k in range(2, 106, 2):
        a = a*t/((k-1)*k)
        b = b*t/(k*(k+1))
        c += a
        s += b
    return c, x*s


def root(u):
    lo, hi = D(0), D(2)
    for _ in range(210):
        p = (lo+hi)/2
        if 4*(1-cis(p)[0]) < u:
            lo = p
        else:
            hi = p
    check(abs(4*(1-cis(p)[0])-u) < D("1e-60"))
    return p


def leg(x):
    p, q = D(0), D(1)
    for n in range(1, 17):
        p, q = q, ((2*n-1)*x*q-(n-1)*p)/n
    return q, 16*(p-x*q)/(1-x*x)


def rule():
    last = D(-1)
    for k in range(16, 0, -1):
        x = cis(pi*(4*k-1)/66)[0]
        for _ in range(10):
            a, b = leg(x)
            x -= a/b
        delta = D("1e-54")
        check(last < x-delta < x+delta < 1 and
              leg(x-delta)[0]*leg(x+delta)[0] < D("-1e-110"))
        last = x+delta
        yield x, 2/((1-x*x)*leg(x)[1]**2)


def waves():
    left, right = root(D(".05")), root(D("2.05"))
    width = (right-left)/(2*B)
    check(width < D(".0036"))
    rays = [[0j]*R for _ in range(3)]
    moments = [[0j, 0j] for _ in rays]
    for v, wt in rule():
        for j in range(B):
            p = left+(2*j+1+v)*width
            c, s = cis(p)
            u, velocity = 4*(1-c), 4*s
            phi = cis(pi*(u-D("1.05"))/2)[0]
            weight = wt*width
            amp = float((velocity/(2*pi)).sqrt()*phi*weight)
            prob = float(velocity*phi*phi*weight)
            a = complex(float(c), -float(s))
            for i, theta in enumerate((D(0), 2*pi*u, -32*u.sqrt())):
                z = complex(*map(float, cis(theta)))
                moments[i][0] += prob*z
                moments[i][1] += prob*z*z
                w = amp*complex(*map(float, cis(32*u+theta)))
                ray = rays[i]
                for n in range(R):
                    w *= a
                    ray[n] += w
    check(abs(moments[0][0]-1) < 1e-12)
    return rays, moments


def tables():
    c, s = [D(0)]*N, [D(0)]*N
    for j in range(N):
        x = cis(pi*(2*j+1)/(2*N))[0]
        k = (1000000+16064*x).sqrt()
        a, b = cis(112*k)
        b *= 1000/k
        v, w = D(1), x
        u = 2*x
        for n in range(N):
            c[n] += a*v
            s[n] += b*v
            v, w = w, u*w-v
    for t in (c, s):
        for n in range(N):
            t[n] *= D(2 if n else 1)/N
        check(sum(map(abs, t)) < 50)
    return list(cis(D(-112000)))+[v for pair in zip(c, s) for v in pair]


def solve():
    rays, moments = waves()
    data = tables()+[v for ray in rays for z in ray for v in (z.real,z.imag)]
    stream = " ".join(float(x).hex() for x in data)
    code = Path(__file__).resolve().with_name("step.c")
    with TemporaryDirectory() as td:
        prog = str(Path(td)/"step")
        run(["/usr/bin/cc", "-std=c11", "-O3", "-ffp-contract=off",
             "-fno-fast-math", "-Wall", "-Wextra", "-Werror", str(code),
             "-lm", "-o", prog], check=True, cwd=td)
        result = run([prog], input=stream, text=True, check=True,
                     capture_output=True, cwd=td)
        check(not result.stderr)
    print("R=384 M=40 J=2 U=2000 tau=32 t=112 GL=128x16 N=1152")
    print("input_miss active_late bypass_late parity_rej total_q free_q contact_mass")
    lines = result.stdout.splitlines()
    check(len(lines) == 3)
    for i, line in enumerate(lines):
        num, *values = map(float, line.split())
        check(num == i and len(values) == 10)
        print(["target", "delay", "shift"][i], *(f"{x:.10f}" for x in values[:7]))
        m, h = moments[i]
        z = m-complex(*values[7:9])
        if not i:
            qf = values[4]
            check(qf < .000042 and abs(z-qf)<1.e-9)
        else:
            qg = values[4]
            check(.4991 < qg < .505 and abs(z)<.00011)
            check(abs(m)<.00399 and abs(h)<.00049)
            print(f"m={m:.10f} h={h:.10f} z={z:.10f}")
            alpha = .5-.5j
            scale = 1.5+2*(m*alpha).real
            q = 1-values[9]/scale
            check(abs(q-(qf+.5*qg+2*(z*alpha).real)/scale)<1e-10)
            y = m+((h-m*m)*alpha+(1-abs(m)**2)*alpha.conjugate())/scale
            r = [(1+(y*complex(*map(float,cis(-2*pi*k/3)))).real)/3 for k in range(3)]
            report = [q/2,r[1]/2,r[2]/2,(1-q+r[0])/2]
            print("ideal-trine held", *(f"{x:.10f}" for x in report))
            print("first-event success", f"{.5+(qg-qf)/4:.10f}")


def audit():
    from fractions import Fraction as F
    # Elementary majorants for arithmetic in ERROR.md.
    eps = F(112,10**18)
    residual = 100*eps*F(301,100)
    recurrence = residual*(N*(N+1)//2)
    check(recurrence < F("2.25e-8"))
    sum_error = 50*recurrence+F("3e-11")
    check(2*(1+F("1.008"))*sum_error+F("5e-9") < F("6e-6"))
    gamma = F("0.000010")
    check(2*gamma+gamma**2+F("1e-8") < F(".000021"))
    check(F(".000042")+2*F(".0065")*gamma+gamma**2+F("1e-8") < F(".000043"))
    # Ellipse and quadrature. e < 2.72, e^380 < 10^166.
    check(F("2.72")**380 < 10**166)
    check(24*10**166*F(2,3)**N < F("1e-33"))
    check(2*F("2.72")**26*F(".09")**32/(1-F(".09")) < F("1e-21"))
    # Perturbation of the ideal affine map on either promised code.
    m,h,z,qf,gap = map(F,(".004",".0005",".00014",".000043",".499"))
    c = 4*F("1.733")/(1-h-2*m*m)
    b = (2+2*(z+qf*m)*c)/gap
    inv = b+(1+m)*c
    check(inv < F("11.1"))
    change = F(".000147")+F(".00025")+F(".00005")
    check(1/inv-2*change > F(1,12))
    n = 4000000
    null = D(3).sqrt()-1+D(".0075")
    alt = D(62)/75-D(".0075")-12*D(".000043")
    tail = (-2*n*D(".027")**2/32**2).exp()
    check(null+D(".027") < D(".78") < alt-D(".027") and tail < D(".005"))
    print("inverse < 11.1 ideal, < 12 perturbed, < 15 at 4/5 retention")
    print(f"cut null ceiling {null:.9f} alternative floor {alt:.9f} one-tail {tail:.9f}")


if __name__ == "__main__":
    audit()
    solve()
