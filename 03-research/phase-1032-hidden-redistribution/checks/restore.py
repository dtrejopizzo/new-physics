from fractions import Fraction as F
cases=0
for N in range(1,51):
    a=[F(1,8)+F(j,8*N) for j in range(N)]
    b=[F(1,2)+F(j,16*N) for j in range(N)]
    v=sum(a)/N
    for i in range(1,21):
        d=F(i,500)
        p=d*(2-d)
        q=p*v
        cost=0
        for x,y in zip(a,b):
            h=(2*d*x-d*d*v)/N
            t=h/(y-x+h)
            assert 0<t<1
            assert (1-t)*(x-h)+t*y==x
            assert t*(x-h)+(1-t)*y==y-h
            assert (1-t)*(x-d*v)**2>0
            assert t<=4*h
            cost+=h
            cases+=1
        assert cost==q
print(cases,'exact bin restoration checks')
