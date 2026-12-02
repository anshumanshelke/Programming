# 1. Accept N numbers from user and return the largest number.
# Input : N : 6

# Elements :85 66 3 66 93 88

# Output : 93
# Program Layout :
# #include<stdio.h>
# #define TRUE 1
# #define FALSE 0
# typedef int BOOL;
# int Maximum(int Arr[], int iLength)
# {
# // Logic
# }
# int main()
# {
# int iSize = 0,iRet = 0,iCnt = 0,
#  iValue = 0, iRet = 0;
# int *p = NULL;
# printf(“Enter number of elements”);
# scanf(“%d”,&iSize);
# printf(“Enter the number”);
# scanf(“%d”,&iValue);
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
# iRet = Maximum(p, iSize);
# printf(“Largest Number is %d”,iRet);
# free(p);
# return 0;
# }

def FindLargDig(ListOfNos):

    LargestDig = ListOfNos[0]

    for i in range (1, len(ListOfNos)):
        if(LargestDig < ListOfNos[i]):
            LargestDig = ListOfNos[i]

    return LargestDig

def main():
    # N = total number of elements to take as input
    N = int(input("Enter Number of elements : "))

    Elements = []

    print("Enter the element for the list -")

    for i in range(1,(N + 1)):
        Elements.append(int(input()))

    Result = FindLargDig(Elements)

    print("Largest number  in the given list is - ",Result)

if __name__ == "__main__":
    main()
