from fractions import Fraction as Q
# Eight output ports, orthogonal Walsh columns for head, register and tail.
def col(k):
    return [(-1)**(bin(k&i).count("1")) for i in range(8)]
h=col(1)
y=[col(2),col(3)]
z=[col(i) for i in range(4,8)]
U=[[[(-1)**(b*s) if r==s^a else 0 for s in range(2)] for r in range(2)] for a in range(2) for b in range(2)]
for i in range(8):
    for k in range(4):
        direct=exchange=0
        for j in range(8):
            for r in range(2):
                for s in range(2):
                    w=Q(h[i]*U[k][r][s]*y[s][j],64)
                    direct+=w*z[k][i]*y[r][j]
                    exchange+=w*z[k][j]*y[r][i]
        assert exchange==0
        assert direct==Q(h[i]*z[k][i]*sum(U[k][r][r] for r in range(2)),8)
assert sum(Q(sum(v[i]*v[j] for v in y),8)**2 for i in range(8) for j in range(8))==2
print("32 exchange cancellations, 32 direct traces and Gram norm passed")
