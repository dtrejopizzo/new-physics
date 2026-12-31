from bisect import bisect_right
cases=0
for l in range(1,9):
    d=1<<l
    for a in range(1,16):
        for shift in range(16):
            c=[min(d,max(n-d,(a*n+shift)//16)) for n in range(2*d+1)]
            u=[n-v for n,v in enumerate(c)]
            assert c[:d+1]==[(a*n+shift)//16 for n in range(d+1)]
            w=[2*c[n] if c[n+1]>c[n] else 2*u[n]+1 for n in range(2*d)]
            assert sorted(w)==list(range(2*d))
            assert all(bisect_right((c,u)[v%2],v//2)-1==n for n,v in enumerate(w))
            cases+=1
for m in range(1,301):
    tape=list(range(m))
    order=[0]
    for layer in range(2*(m-1)):
        for i in range(layer%2,m-1,2):
            tape[i],tape[i+1]=tape[i+1],tape[i]
        if layer%2==0:
            order.append(tape[0])
    assert order==[0]+list(range(1,m,2))+list(range(2,m,2))[::-1]
print(cases,'dyadic permutations and inverse ranks; 300 line orders OK')
