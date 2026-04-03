#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int vetor[10];
int vettor[10];
int x = 0;
int y = 0;
int z [10];

int main(int argc, char *argv[]) {
	
	for(x=0;x<10;){
		for(y=0;y<150;y++){
			if((y%5)==0&&(y!=0)){
				vetor[x]=y;
				x++;
			}
		}
	}
	
	for(x=0;x<10;x++){
		printf("%d ", vetor[x]);
	}
	
	for(x=0;x<10;){
		for(y=0;y<150;y++){
			if((y%10)==0&&(y!=0)){
				vettor[x]=y;
				x++;
			}
		}
	}
	
	for(x=0;x<10;x++){
		printf("\n %d", vettor[x]);
	}

	for(x=0;x<10;x++){
		z[x]=vetor[x]+vetor[x];
			print("\n %d", z[x]);
	}
	return 0;
}
