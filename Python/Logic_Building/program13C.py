# 3. Accept N numbers from user and display all such elements which are
# even and divisible by 5.
# Input :
# N:
# 6
# Elements : 85
# Output :
# 66
# 3
# 80
# 93
# 88
# 80
# Program Layout :
# #include<stdio.h>
# void Display(int Arr[], int iLength)
# {
# // Logic
# }
# int main()
# {
# int iSize = 0,iRet = 0,iCnt = 0;
# int *p = NULL;
# printf("Enter number of elements");
# scanf("%d",&iSize);
# p = (int *)malloc(iSize * sizeof(int));
# if(p == NULL)
# {
# printf("Unable to allocate memory");
# return -1;
# }
# printf("Enter %d elements ",iLength);

# for(iCnt = 0;iCnt<iLength; iCnt++)
# {
# printf( " Enter element : %d " ,iCnt+1);
# scanf("%d",&p[iCnt]);
# }
# Display(p, iSize);
# free(p);
# return 0;
# }

def Display(Elements):

    for Element in Elements:
        if ((Element % 5 == 0) and (Element % 2 == 0)):
            print(Element,end = " ")
    
    print("")
 
def main():
    Size = int(input("Enter Size of Elements : "))
    Elements = []

    for i in range (1,(Size+1),1):
        Elements.append(int(input("Enter Item : ")))

    Display(Elements)

if __name__ == "__main__":
    main()