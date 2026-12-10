#include <stdio.h>
#include <stdlib.h>

#define SIZE 5

int main(){
    char *str[SIZE] = {0};//将五个指针初始化为0
    
    for (int i = 0; i < SIZE; i++){
        str[i]=(char *)malloc(sizeof(char) * 128);//申请内存，str中存的是每一块内存的首项地址
        scanf("%s", str[i]);
    }

    char *t;
    for(int i=0; i<SIZE/2; i++){
        t=str[i];
        str[i]=str[SIZE-1-i];
        str[SIZE-1-i]=t;
    }

    for(int i=0;i<SIZE;i++){
        printf("%s ",str[i]);
        free(str[i]);
    }
    return 0;
}