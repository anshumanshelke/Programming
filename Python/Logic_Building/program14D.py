# 4. Accept N numbers from user and return frequency of 11 form it.
# Input : N : 6

# Elements :85 66 3 15 93 88

# Output : 0
# Input : N : 6

# Elements :85 11 3 15 11 111

# Output : 2
# Program Layout :
# #include<stdio.h>
# int Frequency(int Arr[], int iLength)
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
# scanf(“%d”,&p[iCnt]);
# }
# iRet = Frequency(p, iSize);
# printf(“%d”,iRet);
# free(p);
# return 0;
# }


def CountEven(Elements):
    Cnt = 0
    for Element in Elements:
        if (Element == 11):
            Cnt = Cnt+1
    
    return Cnt
 
def main():
    Size = int(input("Enter Size of Elements : "))

    if((Size <= 0)):
        print("Invalid Input")
        return

    Elements = []

    for i in range (1,(Size+1),1):
        Elements.append(int(input("Enter Item : ")))

    Result = CountEven(Elements)

    print(f"There are {Result} times 11 numbers")

if __name__ == "__main__":
    main()