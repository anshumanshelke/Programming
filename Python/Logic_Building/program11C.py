# 3. Write a program which accept range from user and return addition of all numbers
# in between that range. (Range should contains positive numbers only)
# Input :
# Output :23 30
# 212
# Input :10
# 18
# Output :126
# Input :
# Output :-10 2
# Invalid range
# Input :
# Output :90 18
# Invalid range
# #include<stdio.h>
# int RangeSum(int iStart , int iEnd)
# {
# // Logic
# }
# int main()
# {
# int iValue1 = 0, iValue2 = 0, iRet =0;
# printf( " Enter starting point");
# scanf("%d " ,&iValue1);
# printf( " Enter ending point");
# scanf("%d",&iValue2);
# iRet = RangeSum(iValue1, iValue2);
# printf("Addition is %d",iRet);
# return 0;
# }

def RangeSum(Start,End):

    Sum = int(0)
    for i in range(Start,(End+1),1):
        Sum = Sum+i
    
    return(Sum)

def main():
    Value1 = int(input("Enter starting point : "))
    Value2 = int(input("Enter Ending point : "))

    Result = RangeSum(Value1,Value2)

    if(Result == -1):
        print("Invalid Input")

    else:
        print("Sum of given range is : ",Result)

if __name__ == "__main__":
    main()