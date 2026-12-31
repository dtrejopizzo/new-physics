from math import gcd
from collections import deque
for a in range(1,13):
    cases=0
    for mask in range(1<<(a-1)):
        S=[j for j in range(1,a) if mask>>(j-1)&1]+[a]
        g=gcd(*S)
        if g==a:
            w=[a]
        else:
            paths={0:[]}
            queue=deque([0])
            while g not in paths:
                x=queue.popleft()
                for q in S:
                    y=(x+q)%a
                    if y not in paths:
                        paths[y]=paths[x]+[q]+([-a] if x+q>=a else [])
                        queue.append(y)
            w=paths[g]
        assert len(w)<=2*a
        def walk(x,word,cap):
            phase=0
            for step in word:
                x+=step
                assert 0<=x<=cap
                phase-= (1 if step>0 else -1)*(abs(step)**3+7)
            return x,phase
        end,neg_h=walk(0,w,2*a)
        assert end==g
        rev=[-s for s in reversed(w)]
        for q in S:
            end,angle=walk(0,[q]+rev*(q//g),3*a)
            assert end==0
            for alias in range(g):
                assert (-angle*g+q*(-neg_h+alias*97)-(q**3+7)*g)%(97*g)==0
        for j in range(2*a+1):
            assert walk(j,rev*(j//g),4*a)==(j%g,-neg_h*(j//g))
        cases+=1
    print(a,cases,'supports matched')
