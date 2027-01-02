from fractions import Fraction as F
from math import comb
for f in (-1,2,3,4):
    assert len({j*f%257 for j in range(257)})==257
    assert all(2*k*f%257 for k in range(1,257))
e,w,z,g=F(9,10),F(1,6),F(99,100)**2,F(49,50)
u=1-e
p=w*(1+2*u**2+3*u**4)
a=p+w*e**4
b=w*(e**2+e**4)
S=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
N=(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
D=2+12*u*u+16*u**4
P=16*w**3*e**8*D*4*w*(1-u*u)
eps=F(1,25000)
cells={(j,k):97*comb(7,j)*comb(2,k) for j in range(8) for k in range(3)}
m=sum(cells.values())
assert 2*m==99328
def estimate(records):
    # records[role,j,k] = (sum+,sum-,contrast+,contrast-,miss)
    assert len(records)==48
    ans=[]
    for s,i in [(1,0),(-1,2)]:
        vectors=[]
        for role in ('standard','signal'):
            a=b=0
            for (j,k),n in cells.items():
                row=records[role,j,k]
                assert len(row)==5 and sum(row)==n and all(type(t)==int and t>=0 for t in row)
                x,y=((1,0),(0,-1),(-1,0),(0,1))[(j+s*k)%4]
                a+=x*(row[i]-row[i+1])
                b+=y*(row[i]-row[i+1])
            vectors.append((a,b))
        (a,b),(c,d)=vectors
        v=(a*c+b*d,a*d-b*c)
        ans.append(v if v!=(0,0) else None)
    return ans
assert sum(n for (j,k),n in cells.items() if (j+k)%2)==m//2
records={}
for role in ('standard','signal'):
    for (j,k),n in cells.items():
        row=[]
        for s in (1,-1):
            v=(1,0,-1,0)[(j+s*k+s*int(role=='signal'))%4]
            row.extend([max(v,0),max(-v,0)])
        records[role,j,k]=row+[n-sum(row)]
assert estimate(records)==[(0,144),(0,-144)]
assert estimate({key:[0,0,0,0,sum(row)] for key,row in records.items()})==[None,None]
print('bundles',2*m,'synthetic doubled phasors',estimate(records))
risk=0
for q,R,x in [(g*S,g*2*z*F(99,100)/(6*p+1),F(15,100)),(g*N,g*z,F(8,100))]:
    d=q*R*(F(965,1000)**9*(x-x**3/6)-F(259,1000)**9)-4*eps
    assert d>0
    t=m*d*d/(4*(q+eps)+8*d/3)
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    risk+=4/total
    print('radius',x,'exponent floor x100',int(t*100))
print('joint ppm upper',-(-risk*10**6//1))
assert risk<F(1,20)
