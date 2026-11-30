# 5.Write a program which accept number from user 
# and count frequency of such a
# digits which are less than 6.
# Input :
# Output :2395
# 3
# Input :
# Output :1018
# 3
# Input :
# Output :9440
# 3
# Input :
# Output :96672
# 1
# #include<stdio.h>
# int Count(int iNo)
# {
# // Logic
# }
# int main()
# {
# int iValue = 0;
# int iRet = 0;
# printf( " Enter number ");
# scanf("%d",&iValue);
# iRet = Count(iValue);
# printf("%d",iRet);
# return 0;

def Count(No):

    Cnt = int(0)

    if(No < 0):
        No = -No

    while(No != 0):
        Dig = No % 10
        No = No // 10

        if(Dig < 6):
            Cnt = Cnt + 1

    return Cnt

def main():
    Value = int(input("Enter Number : "))
    Result = int(Count(Value))

    print(f"In {Value}, {Result} digit(s) are below 6")

if __name__ == "__main__":
    main()