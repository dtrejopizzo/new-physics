from fractions import Fraction as F
def check(a,d,e,L,U):
    k,K=(1-e)*L,(1+e)*U
    gap=min((1-a)**2,4*d*(1-a)/(1+2*d))
    B=min(a+gap,a*K/k)
    y=B*(1-e)
    x=min(y,a*(1+e))
    assert (1-e)*a<=x<=a*(1+e)
    assert x<=y<1 and y-x<=(1-x)**2
    assert L<=U*x/y<=U
    rows=[]
    for p,s in ((x,U),(y,U*x/y)):
        c=F(1,2)-(y-p)/(2*(1-p)**2)
        assert 0<=c<=F(1,2)
        rows.append((p+(1-p),p*(1-p)/2+(1-p)**2*c,p*s))
    assert rows[0]==rows[1]
    assert (B-a)/(2*B)==min(gap/(2*(a+gap)),(1-k/K)/2)
for i in range(1,20):
    for j in range(11):
        for t in range(10):
            for L,U in [(F(1,3),F(2,3)),(F(1,2),F(1,2)),(F(19,20),F(1))]:
                check(F(i,20),F(j,10),F(t,10),L,U)
print('matched pilot pairs',19*11*10*3)
k,K=F(19,20)*F(49,50),F(51,50)
assert 258**2<=66666 and 182**2<=33334
r=(1-k/K)/2
bound=(r+2*(F(8,3*258)+F(4,3*182)/k))**2
assert bound<F(65,10000)<F(1,64)
print('pilot floor, finite upper, blank floor',r*r,bound,F(1,64))
w=F(2,3)*F(19,20)
assert (w-F(1,2))/(w+F(1,2))==F(2,17)
