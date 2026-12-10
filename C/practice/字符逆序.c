#include <stdio.h>
#include <stdlib.h>

#define SIZE 5

void reverse(char *begin, char *end){

    int i,length=end-begin+1;
    char ch;
    for(i=0; i < length / 2; i++){
        ch=*begin;
        *begin++=*end;
        *end--=ch;
    }
}

int main(){
    char *str=(char *)malloc(sizeof(char) * 10);
    int i=0;
    char ch;
    while((ch = getchar()) != '\n'){
        str[i++]=ch;
    }
    str[i]='\0';
    reverse(str,str+i-1);
//    printf("%s",str);
    char *begin = str, *end = str;
    while(*end!='\0'){
        end++;
        if(*end==' '){
            reverse(begin,end-1);
            begin=end+1;
        }
    }
    reverse(begin,end-1);
    printf("%s",str);
    free(str);

    return 0;
}