from fractions import Fraction as F
from itertools import combinations,permutations
def vac(e):
    u=1-e
    return (1+2*u*u+3*u**4)/6
def pair(e,p):
    return e**8*(p/36+F(1,216))
mx=max(100000*pair(F(i+1,2000),vac(F(i,2000)))*vac(F(i,2000))**5 for i in range(2000))
assert mx<F(3,25)
print("Old expected count grid upper in millionths",int(mx*10**6)+1)
words=set()
for i,j in combinations(range(4),2):
    k=min(set(range(4))-{i,j})
    for a,b in permutations((1,2)):
        x=[0]*4
        y=[0]*4
        x[i],x[j]=a+2,b+2
        y[i],y[j],y[k]=a,b,5
        words.update((tuple(x),tuple(y)))
assert len(words)==24
def exp_lower(t):
    x=z=F(1)
    for k in range(1,41):
        x*=t/k
        z+=x
    return z
for e in [F(1,2),F(3,5),F(7,10),F(4,5),F(9,10),F(1)]:
    p=vac(e)
    prob=12*p*pair(e,p)*(1-p**4)
    v=2*F(39,40)*F(19,20)/(6*p+1)
    print(e,"floor mean per setting",int(25000*prob),"visibility lower floor / 1000",int(v*1000))
e=F(9,10)
p=vac(e)
prob=12*p*pair(e,p)*(1-p**4)
v=2*F(39,40)*F(19,20)/(6*p+1)
assert 25000*prob>205 and v>F(91,100)
K=150
t=F(27,100)
x=F(44,100)
assert 2*t*t<v*v*(x-x**3/6)**2
tail=4/exp_lower(F((205-K)**2,410))+8/exp_lower(K*t*t/2)
assert tail<F(1,20)
print("Joint failure upper in millionths",int(tail*10**6)+1)
