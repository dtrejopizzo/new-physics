# Integer pairs represent Gaussian integers.
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def bar(a):
    return a[0],-a[1]
def scale(n,a):
    return n*a[0],n*a[1]
def total(seq):
    return tuple(map(sum,zip(*seq)))
one=(1,0)
for j in range(2):
    for k in range(2):
        raw=[]
        fw=[]
        rv=[]
        for t in range(3):
            for u in (one,(0,1),(-1,0),(0,-1)):
                for b in (-1,1):
                    def amp(i):
                        return one if t==i else scale(b*int(t==i+1),u)
                    z=mul(amp(j),bar(amp(k)))
                    raw.append(z)
                    fw.append(scale(2*b,mul(u,z)))
                    rv.append(scale(2*b,mul(bar(u),z)))
        assert total(raw)==scale(16*(j==k),one)
        assert total(fw)==scale(16*(j==1 and k==0),one)
        assert total(rv)==scale(16*(j==0 and k==1),one)
print('4 matrix units, 3 identities each, exact')
