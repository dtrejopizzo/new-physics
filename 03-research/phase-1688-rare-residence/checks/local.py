from fractions import Fraction as F
from itertools import product
cases=0
for L,m in product(range(1,6),range(2,10)):
    N=L*m
    for p in map(F,['0','1/100','1/5','1/2']):
        r=p/(1-p)
        total=0
        for initial in (0,1):
            states={(initial,initial):F(1)}
            for j in range(1,N):
                new={}
                for (bit,clean),v in states.items():
                    if j%L==0 and clean:
                        continue
                    for b in (0,1):
                        k=b,b if j%L==0 else b*clean
                        new[k]=new.get(k,0)+v*(r if b!=bit else 1)
                states=new
            total+=sum(v for (bit,c),v in states.items() if not c)
        assert 1<=total<=(1+2*L*r)**2*(1+2*L*r*r)**N
        if N<=9:
            exact=sum(r**sum(x!=y for x,y in zip(path,path[1:]))
                      for path in product((0,1),repeat=N)
                      if not any(all(path[k:k+L]) for k in range(0,N,L)))
            assert total==exact
        cases+=1
print(cases,"path-weight bounds passed")
