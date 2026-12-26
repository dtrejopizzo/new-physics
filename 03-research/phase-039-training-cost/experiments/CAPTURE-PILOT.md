# Numerical selection of a five-slot frame

## Record check

13 December 2026. See [design](../DESIGN.md#five-slot-optimization-at-94), [screen](../bibliography/), [routes through 039-373](../../../05-meta-and-planning/ROUTES-INDEX.md) and [certificate](../../../02-foundations/ASYMMETRIC-CAPTURE.md). The following is selection evidence only. It can be replayed by passing the fenced code to python3 on standard input. Python 3.9.6, NumPy 2.0.2, float64, raw dimensionless GNE units. The SVD retracts to orthonormal rows. No convergence assumption is made.

**NUMERICAL GNN1.** Best final scores over 24 real starts with positive signs and 1200 steps were approximately 32.01794730, 32.03164077 and 32.03335505 at .94, .944 and .9445. The target is 32.03203203… . The additional single start at .944115 selected the two three-coordinate rays and fourth-path angle. Last digits may depend on the linear algebra library. Complex encodings, arbitrary contractions and other basins are not excluded.

```python
import numpy as np
rng=np.random.default_rng(302)
c=np.sqrt(45);r=2/(1+c)
A=np.diag([3+c,3-c,4.,-10,4,-4,4,-4]);A[0,1]=A[1,0]=2;A[6,7]=A[7,6]=3
B=np.diag([0.,0,0,0,4,-4,-4,4]);B[0,1]=B[1,0]=-4;B[6,7]=B[7,6]=3
u,k,t,_,w,_,a,b=np.eye(8)
f=r*k+np.sqrt(1-r*r)*t
x=(u+f)/np.sqrt(2);y=(u-f)/np.sqrt(2)
theta=np.arctan(.05);l=np.cos(theta)*a+np.sin(theta)*b;m=-np.sin(theta)*a+np.cos(theta)*b
U=np.array([(x+l)/np.sqrt(2),(x-l)/np.sqrt(2),m,y,w])
def grad(U,v):
 G=np.eye(5)*(1-v)+v
 reward=0;D=0
 for M in [A,B]:
  L=U@M
  e,V=np.linalg.eigh(G*(L@U.swapaxes(-1,-2)))
  reward+=e.clip(min=0).sum(-1)
  P=(V*(e>0)[...,None,:])@V.swapaxes(-1,-2)
  D+=(G*P)@L
 return reward,D
def polar(U):
 x,d,y=np.linalg.svd(U,full_matrices=False)
 return x@y
def run(v):
 X=polar(U+np.arange(24)[:,None,None]*.015*rng.normal(size=(24,5,8)))
 Y=X
 for i in range(1200):
  R,D=grad(X,v)
  Z=polar(X+.08*D)
  X,Y=polar(Z+.965*(Z-Y)),Z
 R,D=grad(Y,v)
 j=R.argmax()
 print(v,R[j],32/.999,R[j]-32/.999)
 print(np.round(Y[j],6))
for v in [.94,.944,.9445]:run(v)

X=U[None]
Y=X
for i in range(1200):
    R,D=grad(X,.944115)
    Z=polar(X+.08*D)
    X,Y=polar(Z+.965*(Z-Y)),Z
np.set_printoptions(precision=11)
print(grad(Y,.944115)[0],Y[0])
```
