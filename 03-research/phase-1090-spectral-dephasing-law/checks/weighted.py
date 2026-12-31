from fractions import Fraction as Q
for g in (1,2,3):
    for n in (1,4,16,64):
        H=sum(Q(1,j**g) for j in range(1,n+1))
        weights=[Q(1,j**g)/H for j in range(1,n+1)]
        assert sum(weights)==1
        assert sum(w*w*j**g for j,w in enumerate(weights,1))==1/H
        # Rational test channel with decreasing squared amplitudes
        v=[1-Q(j**g,2*n**g) for j in range(1,n+1)]
        s=sum(w*x for w,x in zip(weights,v))
        h=sum((1-x)*x*w*w for w,x in zip(weights,v))/s
        fail=sum((1-x)*w*(1-x*w/s) for w,x in zip(weights,v))
        assert s+h+fail==1 and h<=1/(2*n**g*s*H)
        if n<=4: print(g,n,s,h,fail)
