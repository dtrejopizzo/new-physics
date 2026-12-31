from fractions import Fraction as F
for p,N,L in [(F(1,100),600,100),(F(1,4),24,18),(F(1,1000),6000,320)]:
    d=F(1,1+L**2)
    f=(1-p)*(1-d)
    coherent=1-p*(1-d)*(1-f**N)/(1-f)
    classical=1/(1+4*N*p/(1-p))
    floor=(1-p)**N
    assert floor<coherent<classical
    print('p,N,R/c',p,N,L,'ppm: floor down, coherent up, classical down',int(floor*10**6),-int(-coherent*10**6//1),int(classical*10**6))
