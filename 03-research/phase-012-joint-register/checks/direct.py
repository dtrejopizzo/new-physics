"""Independent binary64 time calculation for the four fixed phase 012 settings.
Inputs from visibility.py and witness.py. Sample and sea routines adapted from
phase 009 temporal.py. No other file is read at run time.
"""
from math import cos, fsum, pi, sin, sqrt

ETA = 4/5
WORDS = ('11','10','01','00')

PAIR = (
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

SELECTED = (
    (
        539523, 5693937, -6960345, -1990696,
        156195, 1364924, -242462, 1479026,
        -154480, 1404670, -40138, 1296214,
        59430, 1184508, 141719, 1076957,
        209781, 974477, 266930, 875693,
        315836, 778018, 358427, 677553,
        395832, 567932, 427930, 436641,
        451324, 250138, 448073, -188093,
    ),
    (
        -4408232, 308805, -593055, 5787641,
        -5401925, 1088949, -2721720, 841375,
        -1696393, 740933, -1112052, 662354,
        -726776, 589607, -450613, 519409,
        -240686, 450260, -73419, 380616,
        65529, 308373, 185666, 230361,
        293878, 141262, 395674, 30689,
        495760, -127492, 595995, -460066,
    ),
)

J_PAIR = [[(a,0) if j%2==0 else (0,a) for j,a in enumerate(row)]
          for row in SELECTED]

# Direct settings. Normal uses the rounded Unconstrained vector.
SETTINGS = (
    ('J',J_PAIR,(0,1,0)),
    ('C',PAIR,(0,0,1)),
    ('Normal',PAIR,(0.0411814325475512101,0.9951352858003803549,-0.0894977796837820945)),
    ('Rim',PAIR,(63746879334,-1105309877585,9938522345395)),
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
    require(len(pair) in (32,160), 'pulse length')
    units = 10**7 if len(pair)==32 else 10**9
    coeff = [(k*pi, complex(a, b)*sqrt(2)/units)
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


def dot(a,b):
    return fsum(x*y for x,y in zip(a,b))


def norm(v):
    return sqrt(dot(v,v))


def verify(a,b,reason,tol=1e-11):
    require(len(a)==len(b) and max(abs(x-y) for x,y in zip(a,b))<tol,reason)


def rotate(gates,axis):
    x,y,z = [t/norm(axis) for t in axis]
    u = sqrt((1+z)/2)
    v = complex(x,y)/(2*u)
    def combine(a,b):
        return [[a*h+b*k for h,k in zip(f,g)] for f,g in zip(*gates)]
    return combine(u,v),combine(-v.conjugate(),u)


def reflected(gates):
    return [([z.conjugate() for z in reversed(values)],
             [-z.conjugate() for z in reversed(deriv)]) for values,deriv in gates]


def reconstruct(gates,xs,ws,rails):
    f,g = gates
    for a in gates:
        for b in gates:
            require(abs(inner(a[0],b[0],ws)-int(a is b))<1e-11,'rotated Gram')
    price = fsum(inner(a[1],a[1],ws).real for a in gates)
    A = sea(f,f,xs,ws),sea(f,g,xs,ws),sea(g,g,xs,ws)
    require(abs(A[0].imag)+abs(A[2].imag)<1e-11,'sea diagonal')
    T = [[inner(gate[0],rail,ws) for rail in rails] for gate in gates]

    def law(a,b):
        result = formal_weights(A,[x*a+y*b for x,y in T])
        require(abs(fsum(result)-1)<1e-11 and min(result)>-1e-11,'word law')
        return result

    h = 1/sqrt(2)
    probes = [(h,h),(h,-h),(h,1j*h),(h,-1j*h),(1,0),(0,1)]
    laws = [law(a,b) for a,b in probes]
    sign = fsum(max(a,b) for a,b in zip(laws[2],laws[3]))/2
    rows = []
    for p in zip(*laws):
        masses = [(p[k]+p[k+1])/2 for k in (0,2,4)]
        verify(masses,[masses[0]]*3,'mixed centre')
        d = [(p[k]-p[k+1])/2 for k in (0,2,4)]
        w = fsum(masses)/3
        require(w>=norm(d)-1e-11,'positive effect')
        rows.append([w]+d)
    # Spinor (2,1+2i)/3 has Bloch vector (4,8,-1)/9.
    extra = law(2/3,(1+2j)/3)
    verify(extra,[dot(row,(1,4/9,8/9,-1/9)) for row in rows],'oblique')
    return rows,sign,laws[2],laws[3],price


def invert(rows):
    # Gauss-Jordan with partial pivoting on [w,D] and four unit columns.
    ids = [[float(i==j) for j in range(4)] for i in range(4)]
    H = [row+unit for row,unit in zip(rows,ids)]
    for k in range(4):
        j = max(range(k,4),key=lambda i:abs(H[i][k]))
        H[k],H[j] = H[j],H[k]
        require(abs(H[k][k])>1e-12,'unstable pivot')
        H[k] = [x/H[k][k] for x in H[k]]
        for i in range(4):
            if i!=k:
                H[i] = [x-H[i][k]*y for x,y in zip(H[i],H[k])]
    inverse = [row[4:] for row in H]
    verify(inverse[0],[1.]*4,'affine coordinates')
    vectors = list(zip(*inverse[1:]))
    for v,unit in zip(vectors,ids):
        verify([dot(row,(1,)+v) for row in rows],unit,'unit inverse')
    for vec,unit in zip(inverse,ids):
        verify([dot(vec,col) for col in zip(*rows)],unit,'left inverse')
    return vectors,[1/norm(v) for v in vectors]


def fmt(values):
    return ' '.join(f'{x:.13f}' if abs(x)>=5e-14 else '0.0000000000000'
                    for x in values)


def run(n):
    print('order',n)
    xs,ws = grid(n)
    one = (1.,)*n
    require(abs(sea((one,(0.,)*n),(xs,one),xs,ws)-(.25-1j/(4*pi)))<1e-11,
            'Fourier sign')
    rails = [[profile(j,s) for s in xs] for j in (1,3)]
    result = {}
    for name,pair,axis in SETTINGS:
        gates = rotate(samples(*pair,xs,ws),axis)
        rows,p,a,b,price = reconstruct(gates,xs,ws,rails)
        mirror,q,c,d,cost = reconstruct(reflected(gates),xs,ws,rails)
        verify([p]+list(a+b),[q]+list(d+c),'sign reversal')
        for direct,reflected_row in zip(rows,mirror):
            verify([t*k for t,k in zip(direct,(1,1,-1,1))],reflected_row,'parity')
        vectors,radii = invert(rows)
        verify(radii,invert(mirror)[1],'same reciprocal lengths')
        v = min(radii)
        verify([price],[cost],'price reversal',2e-6)
        print(name,'B',f'{price:.7f}','word w dx dy dz')
        for word,row in zip(WORDS,rows):
            print(word,fmt(row))
        print('+y',fmt(a))
        print('-y',fmt(b))
        print('reciprocal lengths',fmt(radii))
        print('sign',fmt([p]),'visibility',fmt([v]),'limiting',WORDS[radii.index(v)])
        result[name] = (p,v,price,sum(rows,[])+list(a+b)+radii,
                        [t for vec in vectors for t in vec])
    return result


def main():
    print('Unreflected sampled gates. Words 11 10 01 00. Transmission 4/5.')
    low,high = run(320),run(384)
    # External comparisons only after both reconstructions.
    reference = {
        'J':(.608638802104636913,.115554272865627277,784.583019969265),
        'C':(.667623001862006647,.004285920668666044,1642.081609378002),
        'Normal':(.568005870234928758,.042937997387286920,1642.081609378002),
        'Rim':(.666801537024586678,.009528372459263676,1642.081609378002),
    }
    floor = .66680153702458454
    for name,expected in reference.items():
        a,b = low[name],high[name]
        verify(a[:2],b[:2],'sign and visibility')
        verify(a[2:3],b[2:3],'price',2e-6)
        verify(a[3],b[3],'effect and probability grids')
        verify(a[4],b[4],'inverse coordinate grids',5e-9)
        for trial in (a,b):
            verify(trial[:2],expected[:2],'record comparison')
            verify(trial[2:3],expected[2:3],'price comparison',2e-6)
        verdict = 'unresolved' if abs(b[0]-floor)<1e-11 else (
            'above' if b[0]>floor else 'below')
        print(name,'sign versus half gain',verdict)
    print('PASS sampled Gram, Fourier sign, oblique probe, parity, affine inverse,')
    print('both grids and archived sign, visibility and derivative prices.')


if __name__=='__main__':
    main()
