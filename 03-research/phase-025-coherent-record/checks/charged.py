"""Certified incident success for the 0,2 input. No inputs or random draws."""
from fractions import Fraction as F
from math import factorial, isqrt

S = 10**62
OUT = 10**15
eta = F(4, 5)
half = F(1, 2)


def root(q, up):
    assert q >= 0
    n = isqrt(q.numerator*S*S//q.denominator)
    return F(n+up, S)


def show(key, lo, hi):
    assert 0 <= lo <= hi < 1 and hi-lo < F(1, OUT)
    l, u = lo*OUT//1, -(-hi*OUT//1)
    print(f"{key} [0.{l:015d}, 0.{u:015d}]")


def check(h, N=26):
    print("step", h, "cutoff", N)
    v = h*h/2
    assert 0 < v <= F(8, 25)
    exp_lo = sum((-v)**n/factorial(n) for n in range(42))
    exp_hi = exp_lo + v**42/factorial(42)
    assert 0 < exp_lo < exp_hi
    w = [v**n/factorial(n) for n in range(N+1)]
    K = [((n-v)**2-n)/v for n in range(N+1)]
    A = [1+k*k/2 for k in K]
    # Each of the two displaced columns has squared norm 1.
    # At s>N both adjacent signal indices are >=N.
    tail = eta*(2-exp_lo*sum(w[n]*A[n] for n in range(N)))/4
    assert 0 <= tail < F(1, 10**27)
    modes = ("ignored", "eigenflag", "classical", "block first", "two", "four", "early")
    results = []
    for up, ex in enumerate((exp_lo, exp_hi)):
        def rt(q):
            return root(q, up)
        two = rt(F(2))
        total = dict.fromkeys(modes, half)
        for s in range(1, N+1):
            t = s-1
            x, y = K[s], K[t]
            M = x*y/2
            D = abs(x-y)
            a, b = abs(1-x*x/2), abs(1-y*y/2)
            uv = A[s]*A[t]
            scale = eta*ex*rt(w[s]*w[t])/4
            early = rt(uv)
            if 2*abs(x*y) >= a*b:
                four = early
            else:
                four = rt((uv+two*(abs(x)*b+abs(y)*a))/2)
            binary = rt((uv+2*abs(x*y))/2)
            bare = abs(1+M)*two/2
            flag = (1+abs(M))*two/2
            classical = bare+D/2
            adaptive = classical
            if s <= 2:
                m = -M
                assert m > 0
                if (1-m)**2*D**2 < 32*m*m:
                    adaptive = (1+m)*rt((1+D*D/(8*m))/2)
            else:
                assert M > 0 and D*D >= 32
            for name, xval in zip(modes, (bare, flag, classical, adaptive, binary, four, early)):
                total[name] += scale*xval
            if s in (1, 3, 5, 8):
                total["through "+str(s)] = total["four"]
        results.append({k: z+(tail if up and k in modes else 0) for k,z in total.items()})
    l, u = results
    for key in l:
        show(key, l[key], u[key])
    for rival in ("classical", "block first"):
        show("gap over "+rival, l["four"]-u[rival], u["four"]-l[rival])
    show("random answer visibility", (l["classical"]-half)/(u["four"]-half),
         (u["classical"]-half)/(l["four"]-half))
    assert l["through 8"] > u["block first"]
    assert l["early"] > u["four"] and l["four"] > u["two"]
    if h == F(4, 5):
        assert l["through 5"] > u["block first"]+F(".010")
        assert l["four"]-u["classical"] > F(".017")
    else:
        assert l["four"]-u["classical"] > F(".0000044")


for h in (F(1, 25), F(4, 5)):
    check(h)
print("PASS")
