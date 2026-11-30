# 3. Accept N numbers from user check whether
#  that numbers contains 11 in
# it or not.
# Input : N : 6

# Elements :85 66 11 80 93 88

# Output : 11 is present
# Input : N : 6

# Elements :85 66 3 80 93 88

# Output : 11 is absent
# Program Layout :
# #include<stdio.h>
# #define TRUE 1
# #define FALSE 0
# typedef int BOOL;
# BOOL Check(int Arr[], int iLength)
# {
# // Logic
# }
# int main()
# {
# int iSize = 0,iRet = 0,iCnt = 0;
# int *p = NULL;
# BOOL bRet = FALSE;
# printf(“Enter number of elements”);
# scanf(“%d”,&iSize);
# p = (int *)malloc(iSize * sizeof(int));
# if(p == NULL)
# {
# printf(“Unable to allocate memory”);
# return -1;
# }
# printf(“Enter %d elements ”,iLength);
# for(iCnt = 0;iCnt<iLength; iCnt++)
# {
# printf(“Enter element : %d”,iCnt+1);
# scanf(“%d”,&p[iCnt]);
# }
# bRet = Check(p, iSize);
# if(bRet == TRUE)
# {
# printf(“11 is present”);
# }
# else
# {
# printf(“11 is absent”);
# }
# free(p);
# return 0;
# }


def Check(Elements):
    Flag = False
    for Element in Elements:
        if (Element == 11):
            Flag = True

    return Flag
 
def main():
    Size = int(input("Enter Size of Elements : "))

    if((Size <= 0)):
        print("Invalid Input")
        return

    Elements = []

    for i in range (1,(Size+1),1):
        Elements.append(int(input("Enter Item : ")))

    Result = Check(Elements)

    if(Result == True):
        print("Eleven, you are there !")

    else:
        print("Where is Eleven ?")

if __name__ == "__main__":
    main()