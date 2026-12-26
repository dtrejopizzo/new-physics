# Checks

Read after the [design](../DESIGN.md). Analytic bounds are checked in the proof. See also the numerical recipe below.

Run this Python 3 snippet from the project root after reviewing the phase 003 readout functions. Binary64 with the polynomial and order-96 quadrature inputs. All variables dimensionless, no seed. Agreement is not a rigorous enclosure. Columns are X and Z source coordinates, L, b, H, m, both scalar contributions, unrestricted slope, secondary endpoint success and secondary standalone success. For the basis slope take the maximum in CS2.

```python
import runpy,glob,math
R=runpy.run_path(glob.glob('03-research/phase-003-*/checks/readout.py')[0])
dot,combine=R['dot'],R['combine']
for g,sea in (R['polynomial'](),R['quadrature'](96)):
 r=math.sqrt(g[0,0].real);t=g[0,1].real/r;u=math.sqrt(g[1,1].real-t*t)
 e,v=([1/r-z*1j*t/r/u,z*1j/u,0] for z in (1,-1))
 e,v=([x/math.sqrt(2) for x in a] for a in (e,v))
 w=[0,0,1];z=dot(w,sea,v);c=dot(w,sea,w).real
 theta=math.atan2(2*abs(z),c)/2
 h=combine(math.cos(theta),v,-math.sin(theta)*z/abs(z),w)
 def diff(x,y,z):
  f=[math.sqrt((1+z)/2),(x+1j*y)/math.sqrt(2*(1+z)),0]
  b=[-f[1].conjugate(),f[0],0]
  def probs(a):
   def C(i,j):return .8*(dot(i,sea,j)+dot(i,g,a)*dot(a,g,j))
   p,q=C(e,e).real,C(h,h).real
   D=p*q-abs(C(e,h))**2
   return p+q,D
  A,B=[(i-j)/2 for i,j in zip(probs(f),probs(b))]
  return A,A-2*B,abs(B)+abs(B-A)
 x=diff(1,0,0)[0];z=diff(0,0,1)[0];n=math.hypot(x,z)
 a,b,c1=diff(0,1,0)
 _,m,c2=diff(z/n,0,-x/n)
 H=.8*r*u*math.cos(theta);L=math.hypot(H,a)
 print(z/n,-x/n,L,b,H,m,c1,c2,(H**2-m**2)/abs(m)/(L-abs(b)),(1+c2+abs(m))/2,(1+c2+H)/2)
```
