from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[(-1)**k*(p*j/2)**(2*k)/fac(2*k) for k in range(35)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
def df(n):
    return 1 if n<2 else n*df(n-2)
def overlap(n,c):
    return sum(F(c[k]*fac(k)*(-1)**((k-n)//2),S*df(k-n)*df(k+n+1)) for k in range(n,71,2))
def G(i,j):return F(int(i==j),2*i+1)
def A(i,j):
    if (i-j)%2==0:return G(i,j)/2
    return F([0,-1,0,1][(i-j)%4],i*(i+1)-j*(j+1))/p
co=list(map(coefficients,(1,3)))
ij=[(0,0),(1,1),(0,1)]
def det(m):return m[0]*m[1]-m[2]**2
def check(raw):
    n=len(raw[0])
    B=[[F(t,10**7) for t in v] for v in raw]
    U=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in B]
    def compress(f):
        return [sum(x*y*f(i,j) for i,x in enumerate(U[k]) for j,y in enumerate(U[l])) for k,l in ij]
    g=compress(G);a=compress(A)
    W=[[sum(x*overlap(i,b) for i,x in enumerate(v)) for b in co] for v in U]
    m=[F(4,5)*(z+sum(x*y for x,y in zip(W[i],W[j]))/2) for z,(i,j) in zip(a,ij)]
    d=(W[0][0]*W[1][1]-W[0][1]*W[1][0])**2/det(g)
    one=(m[0]*g[1]+m[1]*g[0]-2*m[2]*g[2]-2*det(m))/det(g)+F(8,25)*d
    lo=min(g[:2])-abs(g[2])
    assert lo>F(999,1000) and max(map(abs,g))<2 and max(map(abs,a))<2 and max(abs(x) for row in W for x in row)<2 and all(sum(map(abs,v))<20 for v in U)
    print(n,'ppm d2 one info',*[int(t*10**6) for t in (d,one,F(16,25)*d/one)],'gram',int(lo*1000),'peak2',int(sum(sum(map(abs,v))**2 for v in U)/lo)+1,'slew2',int(sum(sum(abs(x)*(4*i+6) for i,x in enumerate(v))**2 for v in B)/lo)+1)
    return d,one
for raw in [[[1548923,7619298,11657139,6396054,-1312698,-882334,3650564,2133918,-2758336,-1974006,2292333,1850846,-1747088,-1604099,1174378,1239216,-582844,-735402],[-6284319,3244602,15110831,-3718163,-25594771,-9954841,14822735,5302562,-14936704,-5888814,12411983,5351552,-9815057,-4601861,6859620,3537387,-3577906,-2102479]],[[1540891,7618037,11704495,6406365,-1440047,-930588,3880986,2241602,-3120153,-2171440,2808383,2171963,-2436600,-2089072,2050689,1937921,-1648988,-1718144,1234679,1427632,-813115,-1060815,394101,604312],[-6301955,3201460,15273074,-3646612,-26110086,-10088101,15927033,5638009,-16744988,-6483187,15091474,6300091,-13517174,-6011807,11730008,5542966,-9749741,-4897378,7577333,4066646,-5218313,-3032017,2683793,1748170]],[[1536055,7616843,11732560,6413570,-1515358,-960718,4017808,2307696,-3335168,-2290496,3115821,2362290,-2849300,-2370865,2579672,2333496,-2303003,-2252524,2019340,2129682,-1729215,-1965698,1433759,1760485,-1134794,-1513126,835113,1221631,-539152,-882171,254798,486383],[-6312330,3175206,15368390,-3601804,-26412792,-10171605,16575635,5842340,-17807298,-6839898,16666446,6860829,-15695465,-6830597,14600877,6679723,-13399685,-6419534,12089108,6052775,-10668922,-5579948,9139908,4999350,-7503868,-4306831,5763881,3494704,-3925061,-2548551,1996675,1435393]]]:
    d,one=check(raw)
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    def split(P,l):
        if not l:
            return max(sum(x*x for x in row) for row in P),(m*2**depth)**2*max(sum((x-y)**2 for x,y in zip(u,v)) for u,v in zip(P,P[1:]))
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return tuple(map(max,zip(split(L,l-1),split(R[::-1],l-1))))
    return [int(z*1000/999)+1 for z in split(points,depth)]
print('hull bounds',hull(raw,4))
assert d>F(139768,10**6) and one<F(499453,10**6)
assert hull(raw,4)[0]==8 and hull(raw,4)[1]<=5440*256
assert 4*5440*256<2361**2 and 4*8<F(57,10)**2 and 2361+F(57,10)**3/2<2454
for n in (150,100,85,75):
    t=F(1,n)
    E=1/sum((n*F(1,20))**j/fac(j) for j in range(40))
    s=4*t*t*E+64*t**3*E
    r=4*s
    a=F(3,2)*r/(F(377,1000)-r)
    c=F(4,5)*(F(88,7)*t*t/F(244,100)+2*s)
    assert F(37385,100000)**2<F(139767,10**6)
    lower=F(16,25)*(F(37385,100000)-r)**2/(F(499454,10**6)+c)
    upper=F(16,25)*(F(378,1000)+r)**2/(F(51337,100000)-c-4*a)
    print(n,'info ppm lower and oracle upper',int(lower*10**6),int(upper*10**6)+1)
