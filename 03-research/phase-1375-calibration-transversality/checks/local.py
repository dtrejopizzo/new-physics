from fractions import Fraction as F
# Block one, weight 1/2. Probe is y Y + z Z.
r=F(1,4)
def kick(t,y,z):return t*z-r*y
for i in range(1,33):
    t=F(1,4)+F(i,128)
    assert kick(t,2,2*r/t)==0 and 2*r/t<=2
assert r*(F(1,2)-F(1,4))!=0
# Rounding: double a block while leaving room for one last block.
for N in range(16,4097):
    b=4
    left=N-b
    blocks=[b]
    while left>=4*b:
        b*=2
        blocks.append(b)
        left-=b
    blocks.append(left)
    assert sum(blocks)==N and all(1<=F(y,x)<=4 for x,y in zip(blocks,blocks[1:]))
    assert sum(blocks[:-1])<=2*blocks[-2]
print('32 local probes and 4081 schedules checked')
