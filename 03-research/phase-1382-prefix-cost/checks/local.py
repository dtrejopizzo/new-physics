for j in range(1,7):
    b=2**j
    n=b*b
    strength=sum(t & -t for t in range(b,n+1,b))
    reads=tail=0
    for t in range(1,n+1):
        end=t-t%b
        while end>=b:
            d=end & -end
            assert d>=b and end%d==0
            end-=d
            reads+=1
        assert end==0
        tail+=t%b
    assert strength<=n*(j+1) and reads<=n*(j+1)
    assert tail==n*(b-1)//2
    print(n,strength,reads,tail)
