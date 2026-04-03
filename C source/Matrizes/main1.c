/******************************************************************************

*/
#include <stdio.h>
int l = 2;
int c = 4;

int main()
{
    
    int A[l][c];
    for(int i=0; i<l; i++){
        for(int j=0; j<c; j++){
            printf("digite o valor da matriz :");
            scanf("%d", &A[i][j]);
        }
    }
    
    int B[l][c];
    for(int i=0; i<l; i++){
        for(int j=0; j<c; j++){
            printf("digite o valor da matriz :");
            scanf("%d", &B[i][j]);
        }
    }
    
    int C[l][c];
    for(int i=0; i<l; i++){
        for(int j=0; j<c; j++){
            C[i][j] = A[i][j] + B[i][j];
            printf("%d\t", C[i][j]);
        }
        printf("\n");
    }
    
    return 0;
}


