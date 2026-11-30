# 3.Write a program which accept number from user
# and count frequency of 2 in it.
# Input :
# Output :2395
# 1
# Input :
# Output :1018
# 0
# Input :
# Output :9000
# 0
# Input :
# Output :922432
# 3
# #include<stdio.h>
# int CountTwo(int iNo)
# {
# // Logic
# }
# int main()
# {
# int iValue = 0;
# int bRet = 0;
# printf( " Enter number " );
# scanf("%d",&iValue);
# iRet = CountTwo(iValue);
# printf("%d",iRet);
# return 0;
# }

def CountTwo(No):

    Cnt = int(0)

    if(No < 0):
        No = -No

    while(No != 0):
        Dig = No % 10
        No = No // 10

        if(Dig == 2):
            Cnt = Cnt + 1

    return Cnt

def main():
    Value = int(input("Enter Number : "))
    Result = int(CountTwo(Value))

    print(f"Count of Two's in {Value} is {Result}")

if __name__ == "__main__":
    main()