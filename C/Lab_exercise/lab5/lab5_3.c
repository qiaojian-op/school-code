#include <stdio.h>
struct cards {
    char *faces[13]; 
    char *suits[4];
};

struct cards c = {
    {"Ace","Deuce","Three","Four","Five","Six","Seven","Eight","Nine","Ten","Jack","Queen","King"},
    {"Hearts","Diamonds","Clubs","Spades"}
};

int main(){
    int flag=1;
    while(flag == 1){
        int num=0;
        printf("Enter a number(1-52): ");
        scanf("%d", &num);
        if (num < 1 || num > 52) {
            printf("Invalid number. Please enter a number between 1 and 52.\n");
            continue;
        }
        printf("%s of %s\n",c.faces[(num - 1) % 13],c.suits[(num - 1) / 13]);
        printf("Another(1-Yes and 0-No): ");
        scanf("%d",&flag);
    }
    printf("Bye!\n");
    return 0;
}