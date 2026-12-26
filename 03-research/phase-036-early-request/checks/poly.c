/* Integer verification of a seven-dimensional clipping sequence.
   Inputs only on stdin. Requires a compiler providing __int128. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

enum { D=7, MAXCUT=2000, MAXV=13000000, MAXE=1<<21, N=8625, SCALE=1000000 };
enum { NORMAL=1250000, OFFSET=4010000, GRID=100000000 };
typedef __int128 Int;
typedef struct {
    int nbr[D]; /* 8*adjacent vertex + slot pointing back */
    unsigned short face[D];
} Vertex;
typedef struct { int y[D]; } Point;
static Vertex pool[MAXV];
static Point coords[MAXV];
static unsigned char out[MAXV];
static int used, removed[MAXV], count;
static int planes[MAXCUT+14][D+1];
static long long scores[N][D+1];
static uint64_t keys[MAXE];
static int links[MAXE], pending;

static void check(int ok) {
    if (!ok) { fprintf(stderr,"integer clipping check failed at vertex %d\n",used); exit(2); }
}
static long long get(long long limit) {
    long long n;
    check(scanf("%lld",&n)==1 && n>=-limit && n<=limit);
    return n;
}
/* Residues mod 2^192. All comparisons concern exact values of
   magnitude <2^191. Overflow of unsigned limbs is intentional. */
typedef unsigned __int128 U;
typedef struct { U lo; uint64_t hi; } Wide;
static inline Wide neg(Wide x) {
    return (Wide){-x.lo,~x.hi+(x.lo==0)};
}
static inline Wide plus(Wide x,Wide y) {
    U a=x.lo+y.lo; return (Wide){a,x.hi+y.hi+(a<x.lo)};
}
static inline int sign(Wide x) {
    return x.hi>>63 ? -1 : (x.hi || x.lo);
}
static inline Wide mul(Wide x,long long v) {
    uint64_t b=(uint64_t)(v<0?-v:v);
    U z=(U)(uint64_t)x.lo*b;
    U w=(x.lo>>64)*b+(z>>64);
    Wide t={((U)(uint64_t)z)|(w<<64),x.hi*b+(uint64_t)(w>>64)};
    return v<0 ? neg(t) : t;
}
static inline double estimate(Wide t) {
    int s=sign(t); if(s<0)t=neg(t);
    return s*((double)t.hi*0x1p128+(double)(uint64_t)(t.lo>>64)*0x1p64
              +(double)(uint64_t)t.lo);
}
/* Compute alternating minors of [normal, -offset]. Through degree
   five, minors and partial sums fit in signed __int128. */
static void minors(const Vertex *v,Wide *h) {
    Int a[256]; Wide b[256]; a[0]=1;
    for (unsigned m=1;m<255;m++) {
        unsigned bits=__builtin_popcount(m);
        const int *p=planes[v->face[bits-1]];
        if(bits<=5){
            Int s=0;
            for(unsigned t=m;t;t&=t-1){
                unsigned j=__builtin_ctz(t);
                s=(Int)p[j]*a[m^(1U<<j)]-s;
            }
            a[m]=s;
        }else{
            Wide s={0,0};
            for(unsigned t=m;t;t&=t-1){
                unsigned j=__builtin_ctz(t), r=m^(1U<<j);
                Wide z;
                if(bits==6){
                    Int t0=a[r];
                    z=(Wide){(U)t0,t0<0?UINT64_MAX:0};
                }else z=b[r];
                s=plus(mul(z,p[j]),neg(s));
            }
            if(bits==6)b[m]=s;
            else{
                unsigned k=__builtin_ctz(255U^m);
                h[k]=(k&1)?s:neg(s);
            }
        }
    }
    int sg=sign(h[D]);check(sg!=0);
    if(sg<0)for(int k=0;k<=D;k++)h[k]=neg(h[k]);
}
/* Floating point proposes a rounded grid point. Integer comparison
   of the homogeneous coordinates verifies each proposed enclosure. */
static void point(int i) {
    const Vertex *v=&pool[i];
    Wide h[8]; minors(v,h);
    double factor=GRID/estimate(h[D]);
    for(int j=0;j<D;j++){
        double d=estimate(h[j])*factor;
        check(d>-1000000001. && d<1000000001.);
        int k=(int)(d+(d<0?-.5:.5));
        Wide diff=plus(mul(h[j],GRID),mul(h[D],-k));
        check(sign(plus(h[D],diff))>0 && sign(plus(h[D],neg(diff)))>0);
        coords[i].y[j]=k;
    }
}
static inline int side(int i,const int *p) {
    long long s=(long long)p[D]*GRID;
    for(int j=0;j<D;j++)s+=(long long)p[j]*coords[i].y[j];
    if(llabs(s)>D*NORMAL)return s>0;
    Wide h[8],t={0,0}; minors(&pool[i],h);
    for(int j=0;j<=D;j++)t=plus(t,mul(h[j],p[j]));
    check(sign(t)!=0); return sign(t)>0;
}
static int add(void) {
    check(count<MAXV && used<50000000);
    out[count]=0; used++;
    return count++;
}
static void initial(void) {
    for(int i=0;i<D;i++) {
        planes[2*i][i]=1; planes[2*i+1][i]=-1;
        planes[2*i][D]=planes[2*i+1][D]=-10;
    }
    for(int m=0;m<128;m++){
        int n=add();
        Vertex *v=&pool[n];
        for(int j=0;j<D;j++) {
            v->face[j]=2*j+((m>>j)&1);
            v->nbr[j]=8*(m^(1<<j))+j;
        }
        point(n);
    }
}
/* Pair edges in the new facet by their five common old facets.
   For a simple polytope each such key occurs exactly twice. */
static void join(int n,int omit) {
    Vertex *v=&pool[n];
    uint64_t key=1;
    for(int j=0;j<D-1;j++) if(j!=omit)key=(key<<11)+v->face[j];
    unsigned t=(unsigned)((key*UINT64_C(11400714819323198485))>>43);
    while(keys[t] && keys[t]!=key)t=(t+1)&(MAXE-1);
    if(!keys[t]){
        keys[t]=key;links[t]=8*n+omit;pending++;
    }else{
        int l=links[t];check(l>=0);
        pool[l/8].nbr[l%8]=8*n+omit; v->nbr[omit]=l;
        links[t]=-1;pending--;
    }
}
static void clip(int f) {
    int old=count,n=0;
    for(int i=0;i<old;i++){
        out[i]=side(i,planes[f]);
        if(out[i])removed[n++]=i;
    }
    check(n<old);
    if(!n)return;
    memset(keys,0,sizeof keys);
    /* Walk the removed endpoints only. The inside endpoint's reverse
       slot gives the facet to omit. The old outside lists stay intact. */
    for(int k=0;k<n;k++){
        const Vertex *w=&pool[removed[k]];
        for(int a=0;a<D;a++){
            int e=w->nbr[a],i=e/8,h=e%8;
            if(out[i])continue;
            Vertex *u=&pool[i];
            check(u->nbr[h]==8*removed[k]+a);
            int j=add(); Vertex *v=&pool[j];
            int b=0;
            for(int c=0;c<D;c++)if(c!=h)v->face[b++]=u->face[c];
            v->face[D-1]=f;v->nbr[D-1]=e;u->nbr[h]=8*j+D-1;
            point(j);
        }
    }
    check((count-old)*(D-1)<MAXE);
    for(int j=old;j<count;j++)for(int a=0;a<D-1;a++)join(j,a);
    check(pending==0);
    /* Fill holes below the final length by moving live tail vertices.
       All reverse links of each moved vertex are updated immediately. */
    int end=count-n;
    for(int k=0;k<n && removed[k]<end;k++){
        int i=removed[k];
        do{check(count>end);--count;}while(out[count]);
        pool[i]=pool[count];coords[i]=coords[count];
        for(int j=0;j<D;j++){
            int e=pool[i].nbr[j];
            int *r=&pool[e/8].nbr[e%8];
            check(*r==8*count+j);
            *r=8*i+j;
        }
    }
    count=end;
}
/* Block the survivors for parallel integer arithmetic. */
static long long evaluate(void) {
    enum { BLOCK=32 };
    long long worst=0;
    for(int k=0;k<count;k+=BLOCK){
        int y[D][BLOCK]={0};
        long long s[BLOCK]={0};
        int n=count-k<BLOCK ? count-k : BLOCK;
        for(int a=0;a<n;a++){
            long long norm=0;
            for(int j=0;j<D;j++){
                check(pool[k+a].face[j]>=14);
                int z=coords[k+a].y[j];
                check(abs(z)<10*GRID);
                norm+=(long long)z*z;
                y[j][a]=z/(GRID/SCALE);
            }
            check(norm<300LL*GRID*GRID);
        }
        for(int i=0;i<N;i++){
            for(int a=0;a<BLOCK;a++){
                long long t=-SCALE*scores[i][D];
                for(int j=0;j<D;j++)t+=scores[i][j]*y[j][a];
                s[a]+=t>0?t:0;
            }
        }
        for(int a=0;a<n;a++)if(s[a]>worst)worst=s[a];
    }
    return worst;
}
int main(void) {
    int m=(int)get(MAXCUT);check(m>0);
    for(int j=14;j<14+m;j++){
        for(int i=0;i<D;i++)planes[j][i]=(int)get(NORMAL);
        planes[j][D]=-(int)get(OFFSET);
    }
    long long abs_sum=0;
    for(int i=0;i<N;i++)for(int j=0;j<=D;j++) {
        long long a=get(5000000000LL);
        scores[i][j]=a; abs_sum+=(j<D ? 10 : 1)*llabs(a);
    }
    check(abs_sum<8000000000000LL);
    initial();
    for(int j=14;j<14+m;j++)clip(j);
    long long worst=evaluate();
    printf("%d %d %lld\n",count,used,worst);
    return 0;
}

