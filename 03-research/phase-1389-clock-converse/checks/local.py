cases=0
for d in range(1,31):
    for start in range(d):
        v={start:1}
        cost=0
        for t in range(1,41):
            alive=sum(w for j,w in v.items() if 0<=j<d)
            cost=4*(cost+alive)
            out={}
            for j,w in v.items():
                for step in (-1,0,0,1):
                    i=j+step if 0<=j<d else j
                    out[i]=out.get(i,0)+w
            v=out
            assert sum(w*(2*j-d+1)**2 for j,w in v.items())==4**t*(2*start-d+1)**2+2*cost
            assert 2*cost<=4**t*(d+1)**2
            cases+=1
    r=4*(d+1)**2
    for h in (2*r,3*r-1,100*r+1):
        assert 2*r*(h//r)>=h
print(cases,'absorbed second moments and 90 block bounds')
