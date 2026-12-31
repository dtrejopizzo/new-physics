from itertools import product
tests=biased=0
for n in range(2,11):
    for level in range(1,n+1):
        second=fourth=0
        strata={}
        for path in product((-1,2),repeat=n):
            weight=2**path.count(-1)
            s=drift=0
            for t,x in enumerate(path,1):
                drift+=12*s*s+8*s+6
                s+=x
                if s>=level or (t>=2 and s==0):
                    break
            second+=weight*(s*s-2*t)
            fourth+=weight*(s**4-drift)
            strata[t]=strata.get(t,0)+weight*(s*s-2*t)
        assert second==fourth==0
        biased+=int(any(strata.values()))
        tests+=1
assert biased>0
print(tests,'stopping rules;',biased,'with biased duration strata')
