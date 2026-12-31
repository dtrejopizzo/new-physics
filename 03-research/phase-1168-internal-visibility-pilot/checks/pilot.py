from fractions import Fraction as Q
p=Q(1,24)
v=Q(999,1000)
m=220
B=(1-p)**m+2*(1-v*v)/((m+1)*p)
F=lambda x: Q(2,5)+Q(20,27)*max(x-Q(1,10),0)**2
lo=Q(100000-m,100000)*(F(v)-Q(20,27)*B)
assert lo>Q(996,1000)>Q(191,192)
for j in range(51):
    u=Q(j,50)
    h=max(Q(0),(12*u/(1+2*u)-1)/9)
    for k in range(51):
        x=Q(k,50)
        g=8*h*x*x/(9*h+1)+4*(1-2*h)/(9*(1-2*h)+1)
        assert 0<=F(x)-g<=Q(20,27)*(x-u)**2
print('2601 regret checks, trace fraction above 996/1000')
