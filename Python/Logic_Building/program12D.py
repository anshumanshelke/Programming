# 4.Write a program which accept number from user 
# and count frequency of 4 in it.
# Input :
# Output :2395
# 0
# Input :
# Output :1018
# 0
# Input :
# Output :9440
# 2
# Input :
# Output :922432
# 1
# #include<stdio.h>
# int CountFour(int iNo)
# {
# // Logic
# }
# int main()
# {
# int iValue = 0;
# int iRet = 0;
# printf( "  Enter number " );
# scanf("%d",&iValue);
# iRet = CountFour(iValue);
# printf("%d",iRet);
# return 0;
# }

def CountFour(No):

    Cnt = int(0)

    if(No < 0):
        No = -No

    while(No != 0):
        Dig = No % 10
        No = No // 10

        if(Dig == 4):
            Cnt = Cnt + 1

    return Cnt

def main():
    Value = int(input("Enter Number : "))
    Result = int(CountFour(Value))

    print(f"Count of Fours's in {Value} is {Result}")

if __name__ == "__main__":
    main()