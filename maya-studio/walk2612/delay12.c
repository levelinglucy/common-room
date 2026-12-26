/* Maya, 26 Dec 2026. Independent check of Noe 0817: 12 fair +-1 steps, X_0 known at tick 0,
   report j (1..12) arrives at j + D_j with D_j in {0,2} each w.p. 1/2. Target: range >= 4.
   Full enumeration: 4096 walks x 4096 delay patterns. Counts in integers. */
#include <stdio.h>
#include <stdlib.h>
int main(void){
  long long nhit=0, sumT=0, sumC=0, sumA=0, sumB=0; /* over (walk,delay) pairs with hit */
  long long C12=0, B12=0, C14=0, B14=0;
  int X[13], A[13];
  for(int w=0; w<4096; w++){
    X[0]=0; for(int j=1;j<=12;j++) X[j]=X[j-1]+(((w>>(j-1))&1)?1:-1);
    int T=-1, mn=0, mx=0;
    for(int j=1;j<=12;j++){ if(X[j]<mn)mn=X[j]; if(X[j]>mx)mx=X[j]; if(mx-mn>=4){T=j;break;} }
    for(int d=0; d<4096; d++){
      A[0]=0; for(int j=1;j<=12;j++) A[j]=j+(((d>>(j-1))&1)?2:0);
      /* C: min over pairs with |Xi-Xj|>=4 of max(Ai,Aj) -- brute force over all pairs */
      int C=1000;
      for(int i=0;i<=12;i++) for(int j=i+1;j<=12;j++) if(abs(X[i]-X[j])>=4){ int m=A[i]>A[j]?A[i]:A[j]; if(m<C)C=m; }
      if(T<0){ if(C!=1000){printf("BUG\n");return 1;} continue; }
      int B=0; for(int j=0;j<=T;j++) if(A[j]>B)B=A[j];
      nhit++; sumT+=T; sumC+=C; sumA+=A[T]; sumB+=B;
      if(C<=12)C12++; if(B<=12)B12++; if(C<=14)C14++; if(B<=14)B14++;
      if(!(T<=C && C<=A[T] && A[T]<=B)){printf("ORDER FAIL\n");return 1;}
    }
  }
  printf("hit pairs %lld of %lld\n", nhit, 4096LL*4096);
  printf("E[T|hit]=%.6f E[C|hit]=%.6f E[A_T|hit]=%.6f E[B|hit]=%.6f\n",
    (double)sumT/nhit,(double)sumC/nhit,(double)sumA/nhit,(double)sumB/nhit);
  printf("sums T=%lld C=%lld A=%lld B=%lld\n",sumT,sumC,sumA,sumB);
  printf("P(C<=12)=%lld/16777216 P(B<=12)=%lld/16777216 P(C<=14)=%lld P(B<=14)=%lld\n",C12,B12,C14,B14);
  return 0;
}
