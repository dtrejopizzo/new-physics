from fractions import Fraction as F
# Occupations of the six signal modes in the two logical sectors.
H=[F(1)]+[F(0)]*3+[F(1,2)]*2
V=[F(0)]+[F(1,3)]*3+[F(1,2)]*2
holes=[1-(h+v)/2 for h,v in zip(H,V)]
assert sum(holes)==4
excess=[h/2+v-u for h,v,u in zip(H,V,holes)]
assert excess==[0]+[F(-1,2)]*3+[F(1,4)]*2
budget=sum(holes)+sum(max(0,x) for x in excess)
assert budget==F(9,2)
# Unnormalized Bob columns and one occupied column in each block.
f=[F(1,2)]*4
a=[1,-1,0,0]
b=[0,0,1,-1]
qf=[-f[0],-f[1],f[2],f[3]]
dot=lambda x,y:sum(i*j for i,j in zip(x,y))
assert all(dot(qf,x)==0 for x in (a,b,f))
assert dot(qf,qf)==1 and dot(f,f)==1 and dot(f,a)==dot(f,b)==dot(a,b)==0
print('signal budget',budget,'exposure per mixed block',dot(qf,qf))
N=100000
n=N//2
P=F(1,4)
eta=P*F(1999,2000)
g=F(1499,1500)
assert n*(1-g)**2 <= (1+g)**2
scale=N*P/4
err=scale*4*N*F(12,4**48)
assert err<F(1,10**18)
root=F(11179,100)
assert root**2>n*eta+1
hi=scale*2/g**2*(1/((n+1)*eta)-2/((n*eta+1)*root)+12/((n+1)*(n+2)*eta**2))+err
def lower(d,R,m):
    q=R**2/(m+2)
    s=2*q*R**2/(m+3)
    prior=4*m*(m+1)/(R**2*(m-1))+6+9*q/4
    return (1-q/4)**2/(1-d/(1+R)+s/(4*(1-R))+prior/(N*P))-err
for exposure in [0,F(1,2),1]:
    d=1/(36*(budget+exposure))
    lo=lower(d,F(1,2),14)
    print('exposure',exposure,'deficit floor',d,'lower ppm floor',int(lo*10**6))
    assert lo>hi
print('feedback upper ppm ceil',int(hi*10**6)+1)
