from fractions import Fraction as F
def cap(t,y):
    p=(1+abs(y))/2
    r=1-t
    return (1-r*r/(p+(1-p)*r*r))/(1-y*y)
t=F(36,100)
r=1-t
a=t/2
w=1-a
for y in (F(0),F(1,2),F(3,4)):
    s=F(1,2)+2*a*a
    single=4*a*a*s/(s*s-4*a*a*y*y)
    joint=(1-r*r/w**2)/(1-y*y)
    assert single<joint<cap(t,y)
    print('y',y,'local joint envelope ppm floors',*[int(x*10**6) for x in (single,joint,cap(t,y))])
    if not y:assert joint>F(17,10)*single
# Gram bounds directly from SG2777C rounded products plus margins
A=F(99270,10**6)
B=F(149445,10**6)
C=F(49969,10**6)
m=F(1805,10000)
assert m>B and (m-A)*(m-B)>C*C
assert F(425,1000)**2>m
t=F(181,1000)
assert (F(425,1000)+F(65,10**7))**2<t
L=F(4,5)
R=F(35,100)
def price(k):
    h=(L-k)**2*cap(t,R*(L-k))
    j=k*k*cap(t,L*L+R*k)
    return max(h,j)
v,k=min((price(F(i,1000)),F(i,1000)) for i in range(1,401))
assert k*R<F(16,100)
risk=1/(10**5*v+(F(22,7)/R)**2)
print('path',k,'risk billionths lower',int(risk*10**9))
assert F(1679,10**7)<risk<F(168,10**6)
