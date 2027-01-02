from fractions import Fraction as F
from math import factorial as fac,comb
raw=[[289921, -4901555, -10045167, 11684, 18579797, 19107352, -1186964, -12212768, 439343, 11976374, 2409833, -10076591, -4073710, 7901752, 4969220, -5516837, -5077199, 3092698, 4363553, -847051, -2739259, -801589], [1127601, 5361905, 9942583, 9185930, 3853316, 888828, 2310828, 2664362, -413759, -2056505, 281017, 1993945, 33483, -1758888, -265419, 1440268, 416815, -1046480, -460559, 598092, 353611, -144775]]
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    eta=F(776,1000)
    f=eta/(1-eta)*F(1000,999)
    c=F(49,8)
    def sq(row):return sum(x*x for x in row)
    def split(P,l):
        if not l:
            top=max(map(sq,P))*f
            assert top<2*c
            deriv=[[m*2**depth*(y-x) for x,y in zip(u,v)] for u,v in zip(P,P[1:])]
            vals=[]
            for i,row in enumerate(P):
                vals.append(sq([F(i,m)*x+F(m-i,m)*y-c*z for x,y,z in zip(deriv[i-1],deriv[min(i,m-1)],row)]))
            return max(vals)*f/(2*c-top)
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return max(split(L,l-1),split(R[::-1],l-1))
    return split(points,depth)
h2=hull(raw,5)
print('peak squared ceiling',int(h2)+1)
t=F(97,100)
x=F(35,80)
V=t*t*F(7856,100000)+t*(1-t)/10
risk=V*(F(1,39600)+(1+x+x*x)/50400)/(F(4835,100000)*t)**2
print('risk billionths upper',int(10**9*risk)+1)
assert h2<308**2 and risk<F(2011,10**6)
# Independent endpoint derivative via P'_n(1) in shifted coordinates
def end2(raw):
    return sum(sum(F((-1)**((i-k)//2)*(4*i+6)*v[i],10**7) for i in range(k,len(v),2))**2 for k in (0,1) for v in raw)
assert end2(raw)>315**2
# Original construction at t=0: norm amplified by 2 before Gram correction.
assert 4*end2(raw)/4>62**2
assert 4*389*256<640**2
assert 4*5440*256<2361**2
assert 2361+F(57,10)**3/2<2454
assert 640+F(35,10)**3/2<662
# corrected warp, gain and pole error comparisons
h=F(8,100000)
assert 662*h<F(1,10)
assert F(122,100)*662<808
assert 662**2*4*h**3/990<F(17,100000)**2
assert 2*22*16*640+6*640+18*662<470000
assert 808+F(1,50)*(F(122,100)**2*470000+662*8/h)<1400000
assert F(35,10)+F(808,50)<20
assert 808*3<62*40 and 808*7<62*100
# universal fixed port
a=F(391,1000)
l=F(65,10**7)
b=F(7,2)
c=b*b/2
e=F(32,10000)
assert l*100+(c+1)*b/10000<e
assert (F(314,100)*(a-e))**2+c*c*a*a-c*e*e>(b*F(76,100))**2
floor=1/(23800*(F(112,1000)*a*a+2*a*l+l*l)+(F(22,7)/F(35,100))**2)
print('floor billionths',int(floor*10**9))
assert floor>F(2035,10**6)
