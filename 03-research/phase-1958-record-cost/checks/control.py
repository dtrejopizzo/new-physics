from fractions import Fraction as Q
for k in range(1,51):
    edges=[Q(2*i,k)-1 for i in range(k+1)]
    error=sum((b-a)**3/24 for a,b in zip(edges,edges[1:]))
    assert 3*error==Q(1,k*k)
    assert Q(6,4*3*k*k)<=3*error<=Q(6*16,k*k)
for n in range(1,21):
    S=sum(Q(2,2*i+1) for i in range(n+1))
    for j in range(-10,11):
        a=Q(j,10)
        slope=sum(2*a**(2*i+1)/(2*i+1) for i in range(n+1))
        value=sum(a**(2*i+2)/((i+1)*(2*i+1)) for i in range(n+1))
        assert abs(slope)<=S and abs(value-a*slope)<=Q(7,5)+S
    assert sum(Q(1,(i+1)*(2*i+1)) for i in range(n+1,101))+Q(1,202)<=Q(1,2*(n+1))
print("50 grid identities, 420 tangent controls, 20 tail controls passed")
