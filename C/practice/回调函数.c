#include <stdio.h>

int less(int a, int b)
{
    return (a>b) ? 1 : 0;
}

int greater(int a, int b)
{
    return (a<b) ? 1 : 0;
}

void sort(int *a, int n, int (*compare)(int, int))
{
    int i,j,temp;
    for(i=0;i<n-1;i++)
    {
        for(j=0;j<n-i-1;j++)
        {
            if(compare(a[j], a[j+1]))//通过函数指针调用比较函数
            {
                temp=a[j];
                a[j]=a[j+1];
                a[j+1]=temp;
            }
        }
    }
}

int main()
{
    int a[10]={0};
    int i;
    for(i=0;i<10;i++)
    {
        scanf("%d",&a[i]);
    }

    sort(a, 10, less);//升序排序

    for (i=0;i<10;i++)
    {
        printf("%d ",a[i]);
    }
    prointf("\n");
       
    sort(a, 10, greater);//降序排序

    for(i=0;i<10;i++)
    {
        printf("%d ",a[i]);
    }
    printf("\n");
    
    return 0;
}