from fractions import Fraction as Q
for n in (16,32,64,128,256):
    m=n//2
    w=[2**min(max(i-m,0),n-m) for i in range(n+2)]
    for i in range(1,n+1):
        j=i+1
        v=Q((-1)**i,i+1)
        c=-v*(w[j]-w[i])/(i*i-j*j)
        assert (i*i-j*j)*c+v*(w[j]-w[i])==0
        assert n*n*c*c<=w[i]*w[j]
    count=0
    for l in range(1,5):
        group=[i for i in range(1,n+1) if i%9 in (l,9-l)]
        assert group[0]==l
        for i,j in zip(group,group[1:]):
            assert 1<=j-i<=9
            count+=2*(j-i)-1
    assert count<=17*n
    print(n,count,w[n])
