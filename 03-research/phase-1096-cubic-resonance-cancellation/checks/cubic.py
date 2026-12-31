from fractions import Fraction as Q
assert 8+(-2)**3==0 and 8-2==6
for n in (4,16,64,256):
    count=0
    for j in range(1,n+1):
        k=2*j+1
        for l in range(1,3*j+2):
            for h in (1,3):
                if h*(2*l+h) not in (k,3*k):
                    continue
                count+=1
                assert (h==1 and l in (j,3*j+1)) or (h==3 and (l==j-1 or j==3*l+4))
                if (l,h)!=(j,1):
                    assert not ({l,l+h}&{j,j+1})
        if j>=2:
            r=k-(2*(j+1)+1)
            mid=k-(2*j+1)
            assert Q(1,r*(r+mid))==Q(1,4)
    print(n,count)
