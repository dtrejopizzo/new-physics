from fractions import Fraction as F
from itertools import product
e,w=F(9,10),F(1,6)
p=w*(1+2*(1-e)**2+3*(1-e)**4)
a=p+w*e**4
b=w*(e**2+e**4)
prob=[p,w*e**4,w*e**2,w*e**4,w*e**2,w*e**4,1-a-2*b]
label=[0,0,1,1,2,2,3]
sizes=[0,4,2,4,2,4,0]
def select(word):
    L=[label[i] for i in word]
    if 1 not in L or 2 not in L: return None
    i,j=L.index(1),L.index(2)
    if word[i]%2!=word[j]%2: return 1,[i,j]
    if 0 not in L:return None
    k=L.index(0)
    if word[k]==word[i]%2:return None
    return 0,[i,j,k]
q=[0,0]
hits=[0,0]
for word in product(range(7),repeat=4):
    h=select(word)
    if h is None: continue
    c,S=h
    other=tuple(x^1 if i in S else x for i,x in enumerate(word))
    assert select(other)==h
    assert sum(sizes[x]-sizes[other[i]] for i,x in enumerate(word))==0
    t=1
    for x in word:t*=prob[x]
    hits[c]+=1
    q[c]+=t
assert q[0]==12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
assert q[1]==(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
print("Matched words",hits,"floor expected hits",*(int(x*50000) for x in q))
def tail(t):
    v=s=F(1)
    for i in range(1,81):
        v*=t/i
        s+=v
    return 1/s
fail=risk=0
for j,(K,V,x) in enumerate([(2630,F(91,100),F(67,1000)),(9600,F(39,40),F(35,1000))]):
    if j==0: assert 2*F(39,40)*F(19,20)/(6*p+1)>V
    m=50000*q[j]
    assert m>K
    miss=2*tail((m-K)**2/(2*m))
    bad=miss+2*tail(K*V*V*(x-x**3/6)**2/2)
    mse=1/(K*(F(22,25)*V)**2)+10*(miss+tail(K*V*V*9/1250))
    fail+=(2-j)*bad
    print("argument MSE upper / 10^6",int(mse*10**6)+1)
    if j==0: assert mse<F(60,100000)
    else: assert mse/4<F(36,1000000)
print("joint failure upper / 10^6",int(fail*10**6)+1)
assert fail<F(1,20)
