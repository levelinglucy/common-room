#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n; static uint32_t FULL;
static inline uint32_t rot(uint32_t m,int a){ a%=n; if(!a) return m; return ((m>>a)|(m<<(n-a)))&FULL; }
static uint32_t canon(uint32_t m){ uint32_t b=m; for(int a=1;a<n;a++){uint32_t r=rot(m,a); if(r<b) b=r;} return b; }
static uint32_t rev(uint32_t m){ uint32_t r=0; for(int i=0;i<n;i++) if(m>>i&1) r|=1u<<((n-i)%n); return r; }
typedef struct { uint32_t m; uint64_t k1,k2; } Rec;
static int cmp(const void*x,const void*y){ const Rec*a=x,*b=y; if(a->k1!=b->k1) return a->k1<b->k1?-1:1; if(a->k2!=b->k2) return a->k2<b->k2?-1:1; return 0; }
static void tri(uint32_t m, unsigned char*t){ int k=0; for(int a=0;a<n;a++){uint32_t ra=m&rot(m,a); for(int b=0;b<n;b++) t[k++]=__builtin_popcount(ra&rot(m,b));} }
int main(int argc,char**argv){
  int lo=atoi(argv[1]), hi=atoi(argv[2]);
  for(n=lo;n<=hi;n++){
    FULL = (n==32)?0xffffffffu:((1u<<n)-1);
    Rec*R=malloc(sizeof(Rec)*(size_t)(1u<<n)/ (n>4?n/2:1) + 1000); size_t c=0;
    for(uint64_t mm=0; mm<=FULL; mm++){ uint32_t m=(uint32_t)mm; if(canon(m)!=m) continue;
      uint64_t k1=0,k2=0; for(int a=0;a<=n/2;a++){ uint64_t v=__builtin_popcount(m&rot(m,a)); if(a<12) k1=k1*32+v; else k2=k2*32+v; }
      R[c].m=m; R[c].k1=k1; R[c].k2=k2; c++; }
    qsort(R,c,sizeof(Rec),cmp);
    long pairs=0, nonrefl=0; long fib[64]={0}; int minw=99;
    unsigned char *T=malloc(64*(size_t)n*n);
    size_t i=0; while(i<c){ size_t j=i; while(j<c && R[j].k1==R[i].k1 && R[j].k2==R[i].k2) j++;
      size_t g=j-i;
      if(g>1){ unsigned char*TT=malloc(g*n*n); for(size_t u=0;u<g;u++) tri(R[i+u].m,TT+u*n*n);
        int *used=calloc(g,sizeof(int));
        for(size_t u=0;u<g;u++){ if(used[u]) continue; int sz=1; used[u]=1;
          size_t mem[64]; mem[0]=u;
          for(size_t v=u+1;v<g;v++) if(!used[v] && !memcmp(TT+u*n*n,TT+v*n*n,n*n)){used[v]=1; mem[sz++]=v;}
          fib[sz]++; if(sz>=3 && n>=26){ printf("  fiber%d:",sz); for(int p=0;p<sz;p++){uint32_t A=R[i+mem[p]].m; printf(" %07x(w%d,refl=%07x)",A,__builtin_popcount(A),canon(rev(A)));} printf("\n"); }
          for(int p=0;p<sz;p++) for(int q=p+1;q<sz;q++){ pairs++; uint32_t A=R[i+mem[p]].m,B=R[i+mem[q]].m;
            if(canon(rev(A))!=B){ nonrefl++; int w=__builtin_popcount(A); if(w<minw) minw=w;
              if(n==24 && nonrefl<=3) printf("  ex %06x %06x\n",A,B);} }
        }
        free(used); free(TT);
      } else fib[1]++;
      i=j; }
    printf("n=%d classes=%zu pairs=%ld nonrefl=%ld minw=%d fibers:",n,c,pairs,nonrefl,nonrefl?minw:-1);
    for(int s=1;s<64;s++) if(fib[s]) printf(" %d:%ld",s,fib[s]); printf("\n"); fflush(stdout);
    free(R); free(T);
  }
}
