# 2. Accept N numbers from user and return difference between frequency of
# even number and odd numbers.
# Input : N : 7

# Elements :85 66 3 80 93 88 90

# Output : 1 (4 -3)
# Program Layout :
# #include<stdio.h>
# Int Frequency(int Arr[], int iLength)
# {
# // Logic
# }
# int main()
# {
# int iSize = 0,iRet = 0,iCnt = 0, iRet = 0;
# int *p = NULL;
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
#        scanf(“%d”,&p[iCnt]);
# }
# iRet = Frequency(p, iSize);
# printf(“%d”,iRet);
# free(p);
# return 0;
# }


def CountEven(Elements):
    Cnt = int(0)
    for Element in Elements:
        if (Element % 2 == 0):
            Cnt = Cnt+1
    
    return Cnt

def CountOdd(Elements):
    Cnt = int(0)
    for Element in Elements:
        if (Element % 2 != 0):
            Cnt = Cnt+1
    
    return Cnt

def Diff(Elements):
    OddFreq = CountOdd(Elements)
    EvenFreq = CountEven(Elements)

    DiffBwEvenOdd = int(EvenFreq - OddFreq)

    return DiffBwEvenOdd
 
def main():
    Size = int(input("Enter Size of Elements : "))

    if((Size <= 0)):
        print("Invalid Input")
        return

    Elements = []

    for i in range (1,(Size+1),1):
        Elements.append(int(input("Enter Item : ")))

    Result = Diff(Elements)

    print("Differenfce between the number of Even & Odd numbers :",Result)

if __name__ == "__main__":
    main()