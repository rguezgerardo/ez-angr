#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include "flags_protected.inc"
static int CTC(const unsigned char*X,const unsigned char*Y,size_t N){unsigned Z=0;for(size_t i=0;i<N;i++)Z|=(unsigned)(X[i]^Y[i]);return (int)Z;}static size_t DEC(unsigned char*O,size_t C){switch(IDX){case 0:if(C<L0)return 0;for(size_t i=0;i<L0;i++)O[i]=DECB(A0[i],K0,R0);return L0;case 1:if(C<L1)return 0;for(size_t i=0;i<L1;i++)O[i]=DECB(A1[i],K1,R1);return L1;case 2:if(C<L2)return 0;for(size_t i=0;i<L2;i++)O[i]=DECB(A2[i],K2,R2);return L2;case 3:if(C<L3)return 0;for(size_t i=0;i<L3;i++)O[i]=DECB(A3[i],K3,R3);return L3;default:return 0;}}int main(void){char I[256];unsigned char F[256];printf("Enter flag: ");if(!fgets(I,sizeof I,stdin)){printf("Invalid flag.\n");return 1;}I[strcspn(I,"\r\n")]='\0';size_t L=DEC(F,sizeof F);if(L==0){printf("Invalid flag.\n");return 1;}size_t M=strnlen(I,sizeof I);if(M!=L){printf("Invalid flag.\n");return 1;}if(CTC((const unsigned char*)I,F,L)==0){printf("Good job.\n");return 0;}printf("Invalid flag.\n");return 1;}

