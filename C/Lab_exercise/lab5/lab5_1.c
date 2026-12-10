#include <stdio.h>

struct Person{
    char name[50];
    int age;
};

int main()
{
    struct Person p1,p2;
    printf("Enter the name of a friend: ");
    scanf("%s", p1.name);

    printf("Enter %s's age: ", p1.name);
    scanf("%d", &p1.age);

    printf("Enter the name of another friend: ");
    scanf("%s", p2.name);
    printf("Enter %s's age: ", p2.name);
    scanf("%d", &p2.age);

    if (p1.age>p2.age){
        printf("%s is older than %s.\n", p1.name, p2.name);
    }
    else{
        printf("%s is older than %s.\n", p2.name, p1.name);
    }
    return 0;
}