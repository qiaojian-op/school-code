#include <stdio.h> 
 
struct Book 
{ 
    char title[50]; 
    int year; 
    struct Book *next;
}; 
void display (struct Book *p);
void printList (struct Book *p){
    display(p);
    if (p->next != NULL) {
        printList(p->next);
    }
}
 
int main () 
{ 
    //Create 5 Book structures 
    struct Book b1={"book1", 2001, NULL};
    struct Book b2={"book2", 2002, NULL};
    struct Book b3={"book3", 2003, NULL};
    struct Book b4={"book4", 2004, NULL};
    struct Book b5={"book5", 2005, NULL};
 
    //Link all the structures into a linked-list 
    b1.next = &b2;
    b2.next = &b3;
    b3.next = &b4;
    b4.next = &b5;
 
    //A pointer points to the first structure 
    struct Book *ptr = &b1; 
    //Display each structure using ptr 
    printList(ptr);
    return 0; 
} 
 
void display (struct Book *p) 
{ 
    printf ("%s (%d)\n", p->title, p->year); 
}