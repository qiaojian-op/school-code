#include <stdio.h>

struct student{
    char ID[6];
    int grade[3];
};

int main() {
    struct student s[5]={
        {"A1001",{65,77,45}},
        {"A1002",{55,87,53}},
        {"A1003",{94,64,84}},
        {"A1004",{51,82,48}},
        {"A1005",{58,93,63}}
    };
    for(int i=0;i<5;i++){
        printf("Student ID: %s\n",s[i].ID);
//        printf("Grades: %d, %d, %d\n",s[i].grade[0],s[i].grade[1],s[i].grade[2]);
        printf("Mathematics: %d\n",s[i].grade[0]);
        printf("English: %d\n",s[i].grade[1]);
        printf("History: %d\n",s[i].grade[2]);
        printf("Average: %.2f\n",(s[i].grade[0]+s[i].grade[1]+s[i].grade[2])/3.0);
        printf("\n");
    }



    return 0;
}
