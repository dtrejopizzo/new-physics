/* Integer verification of a seven-dimensional clipping sequence.
   Inputs only on stdin. Requires a compiler providing __int128. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

enum { D=7, MAXCUT=230, MAXV=950000, MAXE=1<<18, N=8625, SCALE=100000 };
typedef __int128 Int;
typedef struct {
    Int h[D+1];
    int nbr[D];
    unsigned char face[D];
    int out;
} Vertex;
static Vertex pool[MAXV];
static int used, live[MAXV], count;
static int planes[MAXCUT+14][D+1];
static long long scores[N][D+1];
static uint64_t keys[MAXE];
static int links[MAXE], pending;

static void check(int ok) {
    if (!ok) { fputs("integer clipping check failed\n",stderr); exit(2); }
}
static long long get(long long limit) {
    long long n;
    check(scanf("%lld",&n)==1 && n>=-limit && n<=limit);
    return n;
}
/* Alternating minors of the active rows [normal, -offset]. */
static void point(Vertex *v) {
    Int a[256]; a[0]=1;
    for (unsigned m=1;m<255;m++) {
        unsigned bits=__builtin_popcount(m);
        const int *p=planes[v->face[bits-1]];
        Int s=0;
        for(unsigned t=m;t;t&=t-1) {
            unsigned j=__builtin_ctz(t);
            s=(Int)p[j]*a[m^(1U<<j)]-s;
        }
        a[m]=s;
    }
    check(a[127]!=0);
    int sign=a[127]>0 ? 1 : -1;
    for(int i=D;i>=0;i--,sign=-sign)v->h[i]=sign*a[255^(1U<<i)];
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
    for(int j=0;j<D-1;j++) if(j!=omit)key=(key<<8)+v->face[j];
    unsigned t=(unsigned)((key*UINT64_C(11400714819323198485))>>46);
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
        Vertex *v=&pool[live[k]];Int a=0;
        for(int j=0;j<=D;j++)a+=v->h[j]*planes[f][j];
        check(a!=0);v->out=a>0;
        if(a<0)live[n++]=live[k];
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
        for(int i=0;i<D;i++)planes[j][i]=(int)get(12000);
        planes[j][D]=-(int)get(30100);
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
            check(v->h[j]<10*v->h[D] && v->h[j]>-10*v->h[D]);
            y[j]=(long long)(v->h[j]*SCALE/v->h[D]);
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
