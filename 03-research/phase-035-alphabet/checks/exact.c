/* Integer verification of a seven-dimensional clipping sequence.
   Inputs only on stdin. Requires a compiler providing __int128. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

enum { D=7, MAXCUT=1000, MAXV=7300000, MAXE=1<<20, N=8625, SCALE=100000 };
typedef __int128 Int;
typedef struct {
    int y[D];
    int nbr[D];
    unsigned short face[D];
    int out;
} Vertex;
static Vertex pool[MAXV];
static int used, live[MAXV], count;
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
   six, minors and partial sums fit in signed __int128. */
static void minors(const Vertex *v,Wide *h) {
    Int a[256]; a[0]=1;
    for (unsigned m=1;m<255;m++) {
        unsigned bits=__builtin_popcount(m);
        if(bits==7)continue;
        const int *p=planes[v->face[bits-1]];
        Int s=0;
        for(unsigned t=m;t;t&=t-1) {
            unsigned j=__builtin_ctz(t);
            s=(Int)p[j]*a[m^(1U<<j)]-s;
        }
        a[m]=s;
    }
    const int *p=planes[v->face[D-1]];
    for(unsigned k=0;k<8;k++){
        unsigned m=255^(1U<<k); Wide s={0,0};
        for(unsigned t=m;t;t&=t-1){
            unsigned j=__builtin_ctz(t);
            Int z=a[m^(1U<<j)];
            s=plus(mul((Wide){(U)z,z<0?UINT64_MAX:0},p[j]),neg(s));
        }
        h[k]=(k&1)?s:neg(s);
    }
    int sg=sign(h[D]);check(sg!=0);
    if(sg<0)for(int k=0;k<=D;k++)h[k]=neg(h[k]);
}
enum { GRID=100000000 };
/* Floating point proposes a rounded grid point. Integer comparison
   of the homogeneous coordinates verifies each proposed enclosure. */
static void point(Vertex *v) {
    Wide h[8]; minors(v,h);
    double factor=GRID/estimate(h[D]);
    for(int j=0;j<D;j++){
        double d=estimate(h[j])*factor;
        check(d>-1000000001. && d<1000000001.);
        int k=(int)(d+(d<0?-.5:.5));
        Wide diff=plus(mul(h[j],GRID),mul(h[D],-k));
        check(sign(plus(h[D],diff))>0 && sign(plus(h[D],neg(diff)))>0);
        v->y[j]=k;
    }
}
static int side(const Vertex *v,const int *p) {
    long long s=(long long)p[D]*GRID;
    for(int j=0;j<D;j++)s+=(long long)p[j]*v->y[j];
    if(llabs(s)>D*615000)return s>0;
    Wide h[8],t={0,0}; minors(v,h);
    for(int j=0;j<=D;j++)t=plus(t,mul(h[j],p[j]));
    check(sign(t)!=0); return sign(t)>0;
}
static int add(void) {
    check(used<MAXV);
    return used++;
}
static void initial(void) {
    for(int i=0;i<D;i++) {
        planes[2*i][i]=1; planes[2*i+1][i]=-1;
        planes[2*i][D]=planes[2*i+1][D]=-10;
    }
    for(int m=0;m<128;m++){
        int n=add(); live[count++]=n;
        Vertex *v=&pool[n];
        for(int j=0;j<D;j++) {
            v->face[j]=2*j+((m>>j)&1);
            v->nbr[j]=m^(1<<j);
        }
        point(v);
    }
}
/* Pair edges in the new facet by their five common old facets.
   For a simple polytope each such key occurs exactly twice. */
static void join(int n,int omit) {
    Vertex *v=&pool[n];
    uint64_t key=1;
    for(int j=0;j<D-1;j++) if(j!=omit)key=(key<<11)+v->face[j];
    unsigned t=(unsigned)((key*UINT64_C(11400714819323198485))>>44);
    while(keys[t] && keys[t]!=key)t=(t+1)&(MAXE-1);
    if(!keys[t]){
        keys[t]=key;links[t]=D*n+omit;pending++;
    }else{
        int l=links[t];check(l>=0);
        pool[l/D].nbr[l%D]=n; v->nbr[omit]=l/D;
        links[t]=-1;pending--;
    }
}
static void clip(int f) {
    int old=count,n=0;
    for(int k=0;k<old;k++){
        Vertex *v=&pool[live[k]];
        v->out=side(v,planes[f]);
        if(!v->out)live[n++]=live[k];
    }
    check(n>0);count=n;
    memset(keys,0,sizeof keys);
    int first=used;
    for(int k=0;k<n;k++){
        int i=live[k];Vertex *u=&pool[i];
        for(int h=0;h<D;h++) if(pool[u->nbr[h]].out){
            int j=add();live[count++]=j;Vertex *v=&pool[j];
            int b=0;
            for(int a=0;a<D;a++)if(a!=h)v->face[b++]=u->face[a];
            v->face[D-1]=f;v->nbr[D-1]=i;u->nbr[h]=j;
            point(v);
        }
    }
    check((used-first)*(D-1)<MAXE);
    for(int j=first;j<used;j++)for(int a=0;a<D-1;a++)join(j,a);
    check(pending==0);
}
int main(void) {
    int m=(int)get(MAXCUT);check(m>0);
    for(int j=14;j<14+m;j++){
        for(int i=0;i<D;i++)planes[j][i]=(int)get(615000);
        planes[j][D]=-(int)get(2001000);
    }
    long long abs_sum=0;
    for(int i=0;i<N;i++)for(int j=0;j<=D;j++) {
        long long a=get(5000000000LL);
        scores[i][j]=a; abs_sum+=llabs(a);
    }
    check(abs_sum<8000000000000LL);
    initial();
    for(int j=14;j<14+m;j++)clip(j);
    long long worst=0;
    for(int k=0;k<count;k++){
        const Vertex *v=&pool[live[k]];
        long long y[D];
        for(int j=0;j<D;j++){
            check(v->face[j]>=14);
            check(abs(v->y[j])<10*GRID);
            y[j]=v->y[j]/(GRID/SCALE);
        }
        long long s=0;
        for(int i=0;i<N;i++) {
            long long a=-SCALE*scores[i][D];
            for(int j=0;j<D;j++)a+=scores[i][j]*y[j];
            s+=a>0?a:0;
        }
        if(s>worst)worst=s;
    }
    printf("%d %d %lld\n",count,used,worst);
    return 0;
}
