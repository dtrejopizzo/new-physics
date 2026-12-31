from fractions import Fraction as F
count=0
for n in range(8,513):
    for K in (2,3,7,16,31,n//2,n):
        H=(K+1).bit_length()+1
        w=max(F(1),F(2*n*H,K))
        B=1
        while B<w:
            B*=2
        active=[t&-t for t in range(B,n,B)]
        assert len(set(active))<=H and 2*sum(active)<=K*w
        assert B<2*w and n*H/w<=F(K,2)
        count+=1
print(count,'dyadic budget tests')
