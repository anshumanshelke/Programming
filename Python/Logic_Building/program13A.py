# 1. Accept N numbers from user and return difference between summation
# of even elements and summation of odd elements.

# Input :
# N:
# 6
# Elements : 85
# 53
# 66
# 3
# 80
# 93

# Output :
# 88
# (234 - 181)
# Program Layout :
# #include<stdio.h>
# int Difference(int Arr[], int iLength)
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
# for(iCnt = 0;i<iLength; iCnt++)
# {
# printf( " Enter element : %d " ,iCnt+1);
# scanf("%d",&p[iCnt]);
# }
# iRet = Difference(p, iSize);
# printf("Result is %d",iRet);
# free(p);
# return 0;
# }

def Difference(Elements):

    EvenSum = int(0)
    OddSum = int(0)
    Diff = int(0)

    for Element in Elements:
        if (Element % 2 == 0):
            EvenSum = EvenSum + Element
        else:
            OddSum = OddSum + Element
 
    Diff = EvenSum - OddSum

    return Diff

def main():
    Size = int(input("Enter Size of Elements : "))
    Elements = []   # List Declaration

    for i in range (0,Size):
        Elements.append(int(input("Enter Item : ")))

    Result = int(Difference(Elements))

    print("Difference of Sum of Even elements and Odd elements",Result)

if __name__ == "__main__":
    main()