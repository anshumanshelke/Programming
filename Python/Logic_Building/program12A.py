# 1.Write a program which accept number from user 
# and display its digits in reverse
# order.
# Input :
# Output :2395
# 5
# 9
# 3
# 2
# Input :
# Output :1018
# 8
# 1
# 0
# 1
# Input :
# Output :-1018
# 8
# 1
# 0
# 1
# Input :
# Output :9000
# 0
# 0
# 0
# 9

# #include<stdio.h>
# void DisplayDigit(int iNo)
# {
# int iDigit = 0;
# if(________)
# {
# iNo = -iNo;
# }
# while(______)

# {
# iDigit = ____________;
# printf("%d ",iDigit);
# ______ = _____ / ______;
# }
# }
# int main()
# {
# int iValue = 0;
# printf("Enter number");
# scanf("%d",&iValue);
# DisplayDigit(iValue);
# return 0;
# }

def DisplayDigit(No):

    if(No < 0):
        No = -No

    while(No != 0):
        Dig = No % 10
        print(Dig)
        No = No // 10

def main():
    Value = int(input("Enter Number : "))
    DisplayDigit(Value)

if __name__ == "__main__":
    main()