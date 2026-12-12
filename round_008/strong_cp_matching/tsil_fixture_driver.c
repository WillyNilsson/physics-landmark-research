#include "tsil.h"
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char **argv){
 char kind=argv[1][0];long double a[6]={0};for(int i=2;i<argc;i++)a[i-2]=strtold(argv[i],0);
 TSIL_COMPLEX z=0;int ok=1;
 if(kind=='I')z=TSIL_I2(a[0],a[1],a[2],a[3]);
 if(kind=='U')ok=TSIL_Uanalytic(a[0],a[1],a[2],a[3],0,a[4],&z);
 if(kind=='M')ok=TSIL_Manalytic(a[0],a[1],a[2],a[3],a[4],0,&z);
 if(kind=='V')ok=TSIL_Vanalytic(a[0],a[1],a[2],a[3],0,a[4],&z);
 printf("%d %.21Le %.21Le\n",ok,creall(z),cimagl(z));return !ok;
}
