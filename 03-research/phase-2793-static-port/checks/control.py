from fractions import Fraction as F
from math import factorial as fac,comb
short= [[-1142387, -5383950, -9848994, -9115043, -4140589, -1110782, -1701081, -1984635, -289785, 925527, 395725, -441443, -528860, -75542, 460854, 446231, -276668, -615847, 69006, 591579, 77295, -442112, -124210, 259252, 89701, -112499, -22809, 27812, -31849, 381], [225284, -5004114, -9543275, 468692, 17088882, 17591642, 1755153, -7862796, -2237498, 5081191, 3824722, -1328803, -3422062, -1366715, 2119337, 2748741, -658830, -2924786, -386475, 2339559, 801977, -1510493, -705764, 801669, 374989, -343971, -51765, 105667, -152099, -24717]]

raw=[]
for x in short:
    y=x[:]
    for k in (0,1):
        i=len(y)
        y.append(-sum(F((-1)**((i-j)//2)*(2*j+3)*x[j],2*i+3) for j in range(k,len(x),2)))
    assert all(sum((-1)**(j//2)*(2*j+3)*y[j] for j in range(k,len(y),2))==0 for k in (0,1))
    raw.append(y)
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    assert points[0]==points[1]==points[-1]==points[-2]==(0,0,0,0)
    eta=F(4,5)
    f=eta/(1-eta)*F(1000,999)
    c=F(49,8)
    def dot(x,y):return sum(i*j for i,j in zip(x,y))
    def J(x):return [-x[1],x[0],-x[3],x[2]]
    def gram(x,y):return sum(F(a*b,10**14*(2*j+1)) for j,(a,b) in enumerate(zip(x,y)))
    for x,y in (cols,cols[::-1]):
        assert abs(gram(x,x)-1)+abs(gram(x,y))<F(1,1000)
    def price(x,y,f,free):
        n=dot(x,x)
        assert f*n<2*c
        val=f*dot(y,y)+(f*dot(x,y))**2/(2*c-f*n)
        if free and n:val-=f*dot(J(x),y)**2/n
        return val/(2*c)
    def split(P,l,k):
        if not l or (depth-l>=7 and k>2**(depth-l)//32 and k<2**(depth-l)*31//32):
            deriv=[[m*2**(depth-l)*(y-x) for x,y in zip(u,v)] for u,v in zip(P,P[1:])]
            vals=[]
            for i,row in enumerate(P):
                y=[F(i,m)*x+F(m-i,m)*v-c*z for x,v,z in zip(deriv[i-1],deriv[min(i,m-1)],row)]
                vals.append(price(row,y,f,False))
                if not i:
                    low=price(row,y,F(4000,1001)/(1+9*F(k,2**(depth-l))),True)
            return max(vals),low, eta*F(1000,1001)*dot(P[0],P[0])/(2*c*(1-F(k,2**(depth-l)))**2)
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return tuple(map(max,zip(split(L,l-1,2*k),split(R[::-1],l-1,2*k+1))))
    return split(points,depth,0)
for depth in (10,):
    high,low,allbanks=hull(raw,depth)
    print(depth,int(high)+1,int(low),int(allbanks))
assert high<2651 and low>2150 and allbanks>297
assert 2651<F(515,10)**2 and 2150>F(463,10)**2 and 297>F(172,10)**2
assert F(463,515)>F(89,100)
