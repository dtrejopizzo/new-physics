"""Three counters and two signal rails. Exact integers and fractions, no inputs."""
from fractions import Fraction as Q
from itertools import product


WORDS = tuple(product((1, 0), repeat=3))
AXES = range(3)
DEN = 8192


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def norm2(pair):
    x, y = pair
    return x*x + y*y


def cycle(p, q, r):
    """Real part of the product of three Gaussian integers."""
    a, b = p
    c, d = q
    e, f = r
    return (a*c-b*d)*e - (a*d+b*c)*f


def law(s, x, z, a, b):
    # Twice the signal projector has diagonal x,z and upper entry a+i*b.
    # The three entries in cyclic order of 32*(K_s+T X T*) are u,v,w.
    u, v, w = (a, 2*s+b), (z+a, 2-b), (x+a, -2-b)
    result = []
    for i, j, k in WORDS:
        l = 8+x-32*(1-i)
        m = 16+z-32*(1-j)
        n = 12+x+z+2*a-32*(1-k)
        det = l*m*n-l*norm2(v)-m*norm2(w)-n*norm2(u)+2*cycle(u, v, w)
        numerator = (-1)**(3-i-j-k)*det
        check(numerator > 0 and numerator % 4 == 0, 'word probability')
        result.append(numerator//4)  # 32**3 = 4*DEN
    check(sum(result) == DEN, 'normalized law')
    return result


def det3(matrix):
    (a,b,c), (d,e,f), (g,h,i) = matrix
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def dot(u, v):
    return sum(a*b for a,b in zip(u,v))


def receiver(s):
    empty = law(s, 0,0,0,0)
    full = law(s, 2,2,0,0)
    probes = [(law(s, 1,1,1,0), law(s, 1,1,-1,0)),
              (law(s, 1,1,0,-1), law(s, 1,1,0,1)),
              (law(s, 2,0,0,0), law(s, 0,2,0,0))]
    centre, rows = [], []
    for i in range(8):
        sums = [p[i]+q[i] for p,q in probes]
        check(len(set(sums)) == 1 and sums[0] % 2 == 0, 'probe centre')
        mass = sums[0]//2
        d = [(p[i]-q[i])//2 for p,q in probes]
        check(mass*mass-dot(d,d) == empty[i]*full[i], 'sector identity')
        centre.append(mass)
        rows.append(d)
    check(all(sum(col) == 0 for col in zip(*rows)), 'gradient sum')
    fisher = [[sum(Q(d[i]*d[j], DEN*w) for d,w in zip(rows,centre))
               for j in AXES] for i in AXES]
    return (empty,centre,full), rows, fisher


def report(s, d, f):
    print('sign', s, 'Gram(111,100) times 8192^2', dot(d[0],d[3]))
    print('trace', sum(f[i][i] for i in AXES), 'determinant', det3(f))
    # Sylvester's criterion on either side of a common rational threshold.
    threshold = Q(84518, 10**8)
    g = [[f[i][j]-threshold*(i == j) for j in AXES] for i in AXES]
    minors = [g[0][0], g[0][0]*g[1][1]-g[0][1]**2, det3(g)]
    check(minors[0] > 0 and minors[1] > 0 and s*minors[2] < 0, 'least split')
    print('leading minors at', threshold, *(str(x) for x in minors))


laws, plus, fp = receiver(1)
other, minus, fm = receiver(-1)
check(laws == other, 'all calibration laws')
print('scale 8192: word empty centre full gradient(+) gradient(-)')
for word, row in zip(WORDS, zip(*laws, plus, minus)):
    print(''.join(map(str, word)), *row)
report(1, plus, fp)
report(-1, minus, fm)
check(dot(plus[0],plus[3]) != dot(minus[0],minus[3]), 'Gram split')
check(sum(fp[i][i]-fm[i][i] for i in AXES) == 0, 'equal traces')
gap = det3(fm)-det3(fp)
check(gap > 0, 'determinant split')
print('determinant gap (-) minus (+)', gap)
