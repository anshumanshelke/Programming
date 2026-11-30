# 2.Write a program which accept number from user and check whether it contains 0
# in it or not.
# Input :
# Output :2395
# There is no Zero
# Input :
# Output :1018
# It Contains Zero
# Input :
# Output :9000
# It Contains Zero
# Input :
# Output :10687
# It Contains Zero
# #include<stdio.h>
# #define TRUE 1
# #define FALSE 0
# typedef int BOOL;
# BOOL ChkZero(int iNo)
# {
# // Logic
# }
# int main()

# {
# int iValue = 0;
# BOOL bRet = FALSE;
# printf("Enter number");
# scanf("%d",&iValue);
# bRet = ChkZero(iValue);
# if(bRet == TRUE)
# {
# printf("It Contains Zero");
# }
# else
# {
# printf( " There is no Zero " )
# }
# return 0;
# }

def ChkZero(No):

    Flag = False

    if(No < 0):
        No = -No

    while(No != 0):
        Dig = No % 10
        No = No // 10
        if(Dig == 0):
            Flag = True
            break

    return Flag

def main():
    Value = int(input("Enter Number : "))
    Result = bool(ChkZero(Value))

    if(Result == True):
        print("There is ZERO")

    else:
        print("There is NO Zero")


if __name__ == "__main__":
    main()