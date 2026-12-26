"""Direct temporal controls for phase 009. See INDEPENDENT.md.
C-pair inputs and Gauss-Legendre routines from phase 005 checks/independent5.py.
"""
from math import atan2, cos, fsum, pi, prod, sin, sqrt

ETA = 4/5

CASE = ('1e-06', 0.6675,
     (0.6676230018620066468, 1642.0816093780024911687,
      0.0457907522439779095, 0.5306124362461254404, 0.0396559711394127373, 0.3839408403704839126,
      0.0910220941412551821, 0.1953664325221121466, 0.2388902343935685156, 0.4747212389430641555),
     (
      (256263224, -417578211), (-79775556, 471798961), (-381228046, -160727809), (-262746687, -103427484),
      (-51086302, -348589633), (-34657586, -12205338), (-38310639, -209944570), (-23625645, -2947060),
      (-29617508, -155855198), (-20908934, -126202), (-24071035, -124733051), (-19638533, 1035381),
      (-20244884, -104069135), (-18747160, 1587812), (-17443242, -89214791), (-17992498, 1869081),
      (-15299782, -77968163), (-17307258, 2013952), (-13604473, -69131651), (-16669554, 2084244),
      (-12228348, -61991610), (-16070710, 2111272), (-11087801, -56093961), (-15506173, 2112118),
      (-10126226, -51135039), (-14972773, 2096643), (-9303911, -46903634), (-14467873, 2070801),
      (-8592160, -43248077), (-13989117, 2038318), (-7969716, -40056529), (-13534351, 2001594),
      (-7420489, -37244653), (-13101614, 1962214), (-6932075, -34747609), (-12689123, 1921243),
      (-6494753, -32514709), (-12295270, 1879408), (-6100800, -30505738), (-11918611, 1837214),
      (-5743993, -28688373), (-11557850, 1795014), (-5419270, -27036326), (-11211833, 1753055),
      (-5122463, -25527994), (-10879528, 1711514), (-4850112, -24145453), (-10560012, 1670514),
      (-4599317, -22873700), (-10252463, 1630143), (-4367631, -21700080), (-9956145, 1590465),
      (-4152973, -20613836), (-9670399, 1551520), (-3953560, -19605766), (-9394633, 1513340),
      (-3767858, -18667944), (-9128313, 1475942), (-3594536, -17793509), (-8870958, 1439339),
      (-3432435, -16976482), (-8622134, 1403536), (-3280541, -16211634), (-8381443, 1368535),
      (-3137960, -15494363), (-8148526, 1334335), (-3003903, -14820604), (-7923052, 1300932),
      (-2877670, -14186751), (-7704717, 1268321), (-2758636, -13589591), (-7493242, 1236494),
      (-2646244, -13026253), (-7288367, 1205444), (-2539992, -12494159), (-7089852, 1175162),
      (-2439429, -11990988), (-6897472, 1145637), (-2344147, -11514646), (-6711017, 1116861),
      (-2253776, -11063233), (-6530289, 1088823), (-2167980, -10635025), (-6355104, 1061511),
      (-2086454, -10228452), (-6185284, 1034914), (-2008918, -9842078), (-6020665, 1009022),
      (-1935116, -9474591), (-5861087, 983823), (-1864812, -9124784), (-5706400, 959306),
      (-1797791, -8791551), (-5556462, 935459), (-1733852, -8473869), (-5411135, 912270),
      (-1672812, -8170796), (-5270289, 889728), (-1614500, -7881459), (-5133799, 867823),
      (-1558758, -7605049), (-5001547, 846542), (-1505439, -7340814), (-4873417, 825874),
      (-1454406, -7088057), (-4749301, 805810), (-1405531, -6846124), (-4629097, 786339),
      (-1358696, -6614407), (-4512705, 767450), (-1313788, -6392337), (-4400032, 749135),
      (-1270703, -6179379), (-4290992, 731384), (-1229343, -5975031), (-4185501, 714189),
      (-1189614, -5778820), (-4083484, 697543), (-1151430, -5590299), (-3984871, 681439),
      (-1114706, -5409044), (-3889602, 665871), (-1079365, -5234652), (-3797621, 650835),
      (-1045332, -5066738), (-3708884, 636329), (-1012532, -4904931), (-3623358, 622352),
      (-980898, -4748873), (-3541023, 608905), (-950361, -4598212), (-3461873, 595994),
      (-920853, -4452604), (-3385927, 583628), (-892309, -4311700), (-3313226, 571821),
      (-864660, -4175145), (-3243846, 560593), (-837835, -4042567), (-3177912, 549977),
      (-811759, -3913563), (-3115614, 540015), (-786348, -3787680), (-3057237, 530774),
      (-761503, -3664385), (-3003216, 522349), (-737102, -3543009), (-2954219, 514885),
      (-712985, -3422658), (-2911326, 508616), (-688918, -3302031), (-2876380, 503937),
      (-664528, -3179039), (-2852866, 501592), (-639139, -3049856), (-2848493, 503235),
      (-611256, -2906052), (-2886308, 513811), (-576322, -2721922), (-3124855, 567555),
     ),
     (
      (244450356, 74245532), (92938440, 420850502), (-352152236, -64448751), (449621287, -103545320),
      (-62955260, 484216987), (-68934682, -36315016), (-39528992, 230717400), (-81889495, -25245401),
      (-27941315, 149354161), (-76933884, -20239297), (-21148608, 107908595), (-70138876, -17196687),
      (-16694296, 82676352), (-63785660, -15067314), (-13555074, 65711252), (-58206612, -13453032),
      (-11229649, 53550876), (-53358558, -12165618), (-9443320, 44435767), (-49131977, -11102578),
      (-8032830, 37374622), (-45420719, -10202412), (-6894986, 31765493), (-42136059, -9425531),
      (-5961322, 27221338), (-39206868, -8745072), (-5184588, 23481740), (-36576692, -8142032),
      (-4531090, 20364873), (-34200631, -7602520), (-3976135, 17739803), (-32042716, -7116090),
      (-3501184, 15509741), (-30073856, -6674704), (-3092039, 13601512), (-28270280, -6272050),
      (-2737622, 11958704), (-26612359, -5903079), (-2429156, 10537081), (-25083709, -5563686),
      (-2159589, 9301430), (-23670520, -5250487), (-1923187, 8223349), (-22361039, -4960656),
      (-1715232, 7279666), (-21145171, -4691802), (-1531809, 6451273), (-20014171, -4441881),
      (-1369640, 5722278), (-18960408, -4209130), (-1225960, 5079353), (-17977172, -3992013),
      (-1098419, 4511239), (-17058528, -3789182), (-985013, 4008369), (-16199193, -3599445),
      (-884018, 3562569), (-15394440, -3421744), (-793948, 3166815), (-14640023, -3255129),
      (-713517, 2815052), (-13932107, -3098749), (-641606, 2502035), (-13267221, -2951835),
      (-577238, 2223208), (-12642210, -2813690), (-519560, 1974598), (-12054198, -2683680),
      (-467824, 1752736), (-11500561, -2561228), (-421372, 1554581), (-10978892, -2445804),
      (-379625, 1377462), (-10486986, -2336925), (-342070, 1219030), (-10022815, -2234146),
      (-308257, 1077214), (-9584513, -2137059), (-277784, 950185), (-9170360, -2045285),
      (-250297, 836328), (-8778768, -1958479), (-225480, 734208), (-8408270, -1876318),
      (-203053, 642556), (-8057510, -1798506), (-182767, 560244), (-7725230, -1724767),
      (-164397, 486269), (-7410267, -1654847), (-147747, 419737), (-7111540, -1588509),
      (-132638, 359853), (-6828046, -1525534), (-118912, 305907), (-6558854, -1465716),
      (-106425, 257263), (-6303097, -1408867), (-95051, 213354), (-6059970, -1354809),
      (-84675, 173671), (-5828720, -1303378), (-75194, 137758), (-5608649, -1254421),
      (-66514, 105204), (-5399104, -1207793), (-58552, 75641), (-5199477, -1163363),
      (-51231, 48735), (-5009198, -1121003), (-44484, 24183), (-4827735, -1080599),
      (-38247, 1713), (-4654592, -1042040), (-32462, -18925), (-4489302, -1005225),
      (-27078, -37960), (-4331429, -970056), (-22045, -55602), (-4180564, -936445),
      (-17319, -72048), (-4036321, -904307), (-12856, -87481), (-3898338, -873561),
      (-8617, -102075), (-3766275, -844134), (-4562, -115998), (-3639808, -815955),
      (-653, -129416), (-3518633, -788956), (3148, -142494), (-3402457, -763073),
      (6881, -155403), (-3291003, -738248), (10588, -168326), (-3184002, -714420),
      (14315, -181463), (-3081192, -691533), (18116, -195044), (-2982312, -669531),
      (22052, -209342), (-2887099, -648359), (26200, -224697), (-2795271, -627957),
      (30662, -241550), (-2706517, -608260), (35575, -260505), (-2620462, -589193),
      (41134, -282432), (-2536606, -570655), (47644, -308675), (-2454184, -552493),
      (55611, -341479), (-2371813, -534433), (65987, -385055), (-2286352, -515853),
      (80890, -448790), (-2187586, -494701), (106779, -561288), (-1994561, -454530),
     ),
    )


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def legendre(n, z):
    a, b = 1.0, z
    for k in range(2, n + 1):
        a, b = b, ((2 * k - 1) * z * b - (k - 1) * a) / k
    return b, n * (a - z * b) / (1 - z*z)


def grid(n):
    """Legendre roots by Newton. Map each positive and negative root to (0,1)."""
    require(n % 2 == 0, 'even order')
    points = []
    for k in range(1, n//2 + 1):
        z = cos(pi * (k - 0.25) / (n + 0.5))
        for _ in range(15):
            p, dp = legendre(n, z)
            z -= p/dp
            if abs(p/dp) < 3e-16:
                break
        else:
            raise ArithmeticError('Legendre root convergence')
        _, dp = legendre(n, z)
        w = 1 / ((1 - z*z) * dp*dp)
        points.extend([((1-z)/2, w), ((1+z)/2, w)])
    xs, ws = zip(*sorted(points))
    require(abs(fsum(ws) - 1) < 1e-13 and min(ws) > 0, 'quadrature mass')
    return xs, ws


def csum(values):
    values = list(values)
    return complex(fsum(z.real for z in values), fsum(z.imag for z in values))


def inner(f, g, ws):
    return csum(a.conjugate() * b * w for a, b, w in zip(f, g, ws))


def raw(pair, xs):
    require(len(pair) == 160, 'pulse length')
    coeff = [(k*pi, complex(a, b)*sqrt(2)/1e9)
             for k, (a, b) in enumerate(pair, 1)]
    return ([csum(c * sin(r*s) for r, c in coeff) for s in xs],
            [csum(c * r * cos(r*s) for r, c in coeff) for s in xs])


def normalized(f, ws):
    r = sqrt(inner(f[0], f[0], ws).real)
    return tuple([a / r for a in row] for row in f)


def samples(a, b, xs, ws):
    f, g = normalized(raw(a, xs), ws), raw(b, xs)
    overlap = inner(f[0], g[0], ws)
    h = tuple([v - overlap*u for u, v in zip(x, y)] for x, y in zip(f, g))
    g = normalized(h, ws)
    gram = max(abs(inner(v[0], u[0], ws) - int(i == j))
               for i, v in enumerate((f, g)) for j, u in enumerate((f, g)))
    require(gram < 1e-11, 'sampled Gram')
    return f, g


def sea(f, g, xs, ws):
    """Double quadrature. The diagonal gets weight w_i^2/2 by symmetry."""
    a, da = f
    b, db = g
    left = [z.conjugate() for z in a]
    def row(i):
        off = csum(ws[j] * (left[i]*b[j] - left[j]*b[i]) / (xs[i] - xs[j])
                   for j in range(i))
        diag = 0.5 * ws[i] * (da[i].conjugate() * b[i] - left[i] * db[i])
        return ws[i] * (off + diag)
    pv = csum(row(i) for i in range(len(xs)))
    return 0.5 * inner(a, b, ws) + 1j / (2*pi) * pv


def sinc(x):
    return sin(pi*x) / (pi*x) if x else 1.0


def profile(j, s):
    y = 2*s - 1
    angle = pi * 21/20 * y
    return complex(cos(angle), -sin(angle)) * (sinc(y-j/2) + sinc(y+j/2))


def formal_weights(background, overlaps):
    a, c, b = background
    q, r = overlaps
    u = ETA * (a.real + abs(q)**2)
    v = ETA * (b.real + abs(r)**2)
    cov = abs(ETA * (c + q*r.conjugate()))**2
    return (u*v - cov, u*(1-v) + cov, (1-u)*v + cov, (1-u)*(1-v) - cov)


def compare(x, y, label, tol=1e-8):
    require(abs(x-y) < tol, (label, x, y))


def dot(a, b):
    return fsum(x*y for x, y in zip(a, b))


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def singular_values(rows):
    """One-sided Jacobi on the three real columns, including thin records."""
    cols = list(zip(*rows))
    for _ in range(32):
        moved = False
        for i, j in ((0, 1), (0, 2), (1, 2)):
            a, b = cols[i], cols[j]
            x, y, z = dot(a, a), dot(b, b), dot(a, b)
            if abs(z) <= 3e-15*sqrt(x*y):
                continue
            moved = True
            angle = .5*atan2(2*z, x-y)
            c, s = cos(angle), sin(angle)
            cols[i] = [c*u+s*v for u, v in zip(a, b)]
            cols[j] = [c*v-s*u for u, v in zip(a, b)]
        if not moved:
            break
    return sorted(sqrt(dot(c, c)) for c in cols)


def support(a, b):
    """Hermitian part of the outer product a* b, as (w,dx,dy,dz)."""
    l = (a[0].conjugate()*b[0]).real
    r = (a[1].conjugate()*b[1]).real
    off = (a[0].conjugate()*b[1] + b[0].conjugate()*a[1])/2
    return [(l+r)/2, off.real, -off.imag, (l-r)/2]


def combine(*terms):
    weights, rows = zip(*terms)
    return [dot(weights, col) for col in zip(*rows)]


def effects(A, T):
    """Independent affine construction from the sea, each row's overlap and adjugate."""
    eye = (1., 0., 0., 0.)
    a, c, b = A
    a, b = a.real, b.real
    f, g = T
    x, y = support(f, f), support(g, g)
    off = support(f, [c*u for u in g])
    both = combine((ETA**2*(a*b-abs(c)**2), eye), (ETA**2*b, x),
                   (ETA**2*a, y), (-2*ETA**2, off))
    left = combine((ETA*a, eye), (ETA, x), (-1, both))
    right = combine((ETA*b, eye), (ETA, y), (-1, both))
    neither = combine((1, eye), (-1, both), (-1, left), (-1, right))
    return both, left, right, neither


def spectral_law(r, A, T):
    """Linear mixture of opposite pure-state probabilities for any Bloch vector."""
    radius = sqrt(dot(r, r))
    require(radius <= 1+1e-12, "Bloch radius")
    x, y, z = [a/radius for a in r] if radius else (0., 0., 1.)
    u = sqrt(max(0, (1+z)/2))
    v = (x+1j*y)/(2*u) if u else 1.
    parts = []
    for a, b in ((u, v), (-v.conjugate(), u)):
        overlap = [c*a+d*b for c, d in T]
        parts.append(formal_weights(A, overlap))
    return combine(((1+radius)/2, parts[0]), ((1-radius)/2, parts[1]))


def inverse_check(A, T, centre, derivatives, determinant, singular):
    a, b, c = derivatives[:3]
    dual = [cross(b, c), cross(c, a), cross(a, b)]
    tests = [tuple(sign*int(i == k) for i in range(3))
             for k in range(3) for sign in (1, -1)] + [(.13, .27, -.39)]
    for r in tests:
        actual = spectral_law(r, A, T)
        delta = [p-w for p, w in zip(actual, centre)]
        rec = [dot(col, delta)/determinant for col in zip(*dual)]
        for x, y in zip(rec, r):
            compare(x, y, "inversion")
    print(f"central inverse norm {1/singular[0]:.9f}")


def blind_pair(A, T):
    empty = (0., 0j, 0.)
    first, second = effects(empty, T)[1:3]
    normal = cross(first[1:], second[1:])
    length = sqrt(dot(normal, normal))
    require(length > 0, "parallel marginals")
    direction = [x/length for x in normal]
    both = effects(A, T)[0][1:]
    print("marginal null axis", *(f"{x:.11f}" for x in direction))
    tests = []
    for model in (empty, A):
        a = spectral_law(direction, model, T)
        b = spectral_law([-x for x in direction], model, T)
        delta = [x-y for x, y in zip(a, b)]
        compare(delta[0]+delta[1], 0, "first marginal", 1e-11)
        compare(delta[0]+delta[2], 0, "second marginal", 1e-11)
        tv = .5*fsum(map(abs, delta))
        compare(tv, 4*abs(dot(both, normal))/length if model is A else 0, "blind pair")
        if model is A:
            print("null axis filled +", *(f"{x:.11f}" for x in a))
            print("null axis filled -", *(f"{x:.11f}" for x in b))
            print(f"null axis TV {tv:.11f} success {(1+tv)/2:.11f}")
        tests.extend(a+b)
    return direction+tests


def trial(A, T, report):
    h = 1/sqrt(2)
    probes = [(h, h), (h, -h), (h, 1j*h), (h, -1j*h), (1, 0), (0, 1)]
    probs = []
    for u, v in probes:
        overlap = [x*u+y*v for x, y in T]
        words = formal_weights(A, overlap)
        require(min(words) > -1e-12 and max(words) < 1+1e-12, "word positivity")
        compare(fsum(words), 1, "mass", 1e-11)
        probs.append(words)
    centre = [(x+y)/2 for x, y in zip(*probs[:2])]
    for i in (2, 4):
        for p, m, t in zip(probs[i], probs[i+1], centre):
            compare((p+m)/2, t, "mixture", 1e-11)
    derivatives = [[(col[k]-col[k+1])/2 for k in (0, 2, 4)]
                   for col in zip(*probs)]
    for row, mass, vec in zip(effects(A, T), centre, derivatives):
        for x, y in zip(row, [mass]+vec):
            compare(x, y, "compressed effect", 1e-11)
        require(sqrt(dot(vec, vec)) <= mass+1e-11, "positive effect")
    # The empty-sea null word is excluded via its exact structural zero.
    occupied = bool(A[0])
    if not occupied:
        for row in probs:
            compare(row[0], 0, "empty coincidence", 1e-11)
        centre[0] = 0
        derivatives[0] = [0., 0., 0.]
    records = [(p, v) for p, v in zip(centre, derivatives) if p > 0]
    scaled = [[x/sqrt(p) for x in v] for p, v in records]
    axes = list(zip(*scaled))
    fisher = [[dot(a, b) for b in axes] for a in axes]
    singular = singular_values(scaled)
    eig = [s*s for s in singular]
    compare(fsum(eig), fsum(fisher[i][i] for i in range(3)), "eigen trace", 1e-11)
    determinant = dot(derivatives[0], cross(derivatives[1], derivatives[2]))
    det_t = T[0][0]*T[1][1]-T[0][1]*T[1][0]
    off = csum(x*y.conjugate() for x, y in zip(*T))
    invariant = ETA**4/2 * abs(det_t)**2 * (A[1]*off.conjugate()).imag
    compare(determinant, invariant, "coherence", 1e-11)
    if occupied:
        compare(prod(singular)*sqrt(prod(centre)), abs(determinant), "volume", 1e-11)
        inverse_check(A, T, centre, derivatives, determinant, singular)
    else:
        compare(singular[0], 0, "empty rank", 1e-11)
        eig[0] = 0.
    sensitivity = [fsum(abs(v[k]) for v in derivatives) for k in range(3)]
    score = .5*fsum(max(x, y) for x, y in zip(probs[2], probs[3]))
    compare(score, .5*(1+sensitivity[1]), "sign")
    roots = []
    average = 0.
    for k, (p, v) in enumerate(zip(centre, derivatives)):
        det = p*p-dot(v, v)
        if not occupied and k in (0, 1, 2):
            compare(det, 0., "empty rank-one effect", 1e-11)
            det = 0.
        require(det >= 0, "effect determinant")
        root = sqrt(det)
        roots.append(root)
        if p:
            average += fsum((law[k]+root)**2 for law in probs)/(12*(p+root))
    fidelity = .5*(1+fsum(roots))
    compare(average, (1+2*fidelity)/3, "six-state fidelity", 1e-11)
    require(.5 <= fidelity <= 1+1e-11, "fidelity")
    if report:
        print("filled" if occupied else "empty")
        for name, row in zip(("+x", "-x", "+y", "-y", "+z", "-z", "0"), probs+[centre]):
            print(name, *(f"{max(0,t):.11f}" for t in row))
        print("w dx dy dz")
        for p, v in zip(centre, derivatives):
            print(*(f"{t:.11f}" for t in [p]+v))
        print("J")
        for row in fisher:
            print(*(f"{t:.11f}" for t in row))
        print("eigen", *(f"{t:.7e}" for t in eig))
        print(f"D {determinant:.7e} invariant {invariant:.7e}")
        print("TV xyz", *(f"{t:.11f}" for t in sensitivity))
        print(f"sign {score:.11f} Fe {fidelity:.11f} Favg {(1+2*fidelity)/3:.11f}")
    return [score, *probs[2], *probs[3], *centre, *sum(derivatives, []),
            *sum(fisher, []), *eig, determinant, fidelity]


def rotated(gates,xs,ws,rails,name,triple):
    # Rotate the complex gate row first, then apply the physical reflection.
    r = sqrt(dot(triple,triple))
    x,y,z = [t/r for t in triple]
    u = sqrt((1+z)/2)
    v = complex(x,y)/(2*u)
    def roll(a,b):
        return [[sg*(a*h+b*k).conjugate() for h,k in zip(reversed(f),reversed(g))]
                for sg,f,g in zip((1,-1),*gates)]
    g,h = roll(u,v),roll(-v.conjugate(),u)
    compare(inner(g[0],h[0],ws),0,'rotated orthogonality',1e-11)
    price = fsum(inner(t[1],t[1],ws).real for t in (g,h))
    compare(price,CASE[2][1],'rotation price',2e-6)
    A = (sea(g,g,xs,ws),sea(g,h,xs,ws),sea(h,h,xs,ws))
    T = [[inner(t[0],r,ws) for r in rails] for t in (g,h)]
    plus,minus = [spectral_law((0,s,0),A,T) for s in (1,-1)]
    require(all((b>a)==(i==1) for i,(a,b) in enumerate(zip(plus,minus))), 'reflected decision')
    f = effects(A,T)
    sv = singular_values([[x/sqrt(e[0]) for x in e[1:]] for e in f])
    score = (1+minus[1]-plus[1])/2
    print(name,'reflected p %.15f least %.15f B %.9f' % (score,sv[0]**2,price))
    return [score,sv[0]**2,price]


def run(n):
    xs, ws = grid(n)
    one = (1.,)*n
    sign = sea((one, (0.,)*n), (xs, one), xs, ws)
    compare(sign, .25-1j/(4*pi), "Fourier sign", 1e-11)
    _, _, baseline, raw1, raw2 = CASE
    gates = samples(raw1, raw2, xs, ws)
    B = fsum(inner(g[1], g[1], ws).real for g in gates)
    compare(B, baseline[1], "price", 2e-6)
    f, g = gates
    A = (sea(f, f, xs, ws), sea(f, g, xs, ws), sea(g, g, xs, ws))
    compare(sea(g, f, xs, ws), A[1].conjugate(), "sea", 1e-11)
    rails = [[profile(j, x) for x in xs] for j in (1, 3)]
    T = [[inner(h[0], r, ws) for r in rails] for h in gates]
    print(f"order {n} B {B:.7f}")
    print("sea", *(f"{z:.11f}" for z in A))
    for row in T:
        print("projection", *(f"{z:.11f}" for z in row))
    # Recompute the orientation used for the phase 005 pole comparison.
    reflected = [([u.conjugate() for u in reversed(values)],
                  [-u.conjugate() for u in reversed(derivative)])
                 for values, derivative in gates]
    r, s = reflected
    AR = (sea(r, r, xs, ws), sea(r, s, xs, ws), sea(s, s, xs, ws))
    TR = [[inner(h[0], b, ws) for b in rails] for h in reflected]
    for direct, mirror in zip(list(A)+sum(T, []), list(AR)+sum(TR, [])):
        compare(direct.conjugate(), mirror, "reflected data", 1e-11)
    for row, mirror in zip(effects(A, T), effects(AR, TR)):
        for x, y, parity in zip(row, mirror, (1, 1, -1, 1)):
            compare(parity*x, y, "reflected effect", 1e-11)
    print("Direct gates below. Reflected effect parity (w,x,y,z) = (+,+,-,+) checked.")
    full = trial(A, T, True)
    for x, y in zip(full[:9], (baseline[0],)+baseline[2:]):
        compare(x, y, "C archive", 2e-10)
    require(full[0] > .666801537024585, "half gain")
    empty = trial((0., 0j, 0.), T, True)
    extra = rotated(gates,xs,ws,rails,'Reserve',(0,-8,100))
    extra += rotated(gates,xs,ws,rails,'Edge',(50787893235,-11071349491829,99385223454091))
    return B, list(A)+sum(T, [])+full+empty+blind_pair(A, T)+extra


def main():
    print("C pair. eta=4/5. Words 11 10 01 00.")
    low, high = run(320), run(384)
    compare(low[0], high[0], "B grids", 2e-6)
    for k, (x, y) in enumerate(zip(low[1], high[1])):
        compare(x, y, ("grids", k))
    print("PASS. Two resolutions, Gram, orientation, all antipodes, mixtures and empty sea.")


if __name__ == "__main__":
    main()
