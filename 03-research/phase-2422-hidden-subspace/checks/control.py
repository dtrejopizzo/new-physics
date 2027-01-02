from itertools import product,combinations
for d in range(1,6):
    phases=list(product(range(4),repeat=d))
    for i,j,k,l in product(range(d),repeat=4):
        counts=[0]*4
        for a in phases:
            counts[(a[i]-a[j]-a[k]+a[l])%4]+=1
        assert counts[1]==counts[3] and counts[0]-counts[2]==len(phases)*int(sorted((i,l))==sorted((j,k)))
    for r in range(1,d+1):
        sets=list(combinations(range(d),r))
        assert all(d*sum(i in S for S in sets)==r*len(sets) for i in range(d))
    print(d,len(phases),"passed")
