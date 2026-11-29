# 2. Write a program which accept range from user and display all even numbers in
# between that range.
# Input :
# Output :23
# 2435
# 26283032
# Input :
# Output :10
# 1018
# 12141618
# Input :
# Output :10
# 1010Input :
# Output :-10
# -102
# -8-6-4-2
# Input :
# Output :90 18
# Invalid range
# 34
# 0
# 2
# #include<stdio.h>
# void RangeDisplayEvenEven(int iStart , int iEnd)
# {
# // Logic
# }
# int main()
# {
# int iValue1 = 0, iValue2 = 0;
# printf( " Enter starting point");
# scanf("%d " ,&iValue1);
# printf("Enter ending point");
# scanf("%d",&iValue2);
# RangeDisplayEvenEven(iValue1, iValue2);
# return 0;
# }

def RangeDisplayEven(Start,End):

    if(End < Start):
        print("Invalid Input")
        return

    for i in range(Start,(End+1),1):
        if(i % 2 == 0):
            print(i,end = (" "))
    print("")

def main():
    Value1 = int(input("Enter starting point : "))
    Value2 = int(input("Enter Ending point : "))

    RangeDisplayEven(Value1,Value2)

if __name__ == "__main__":
    main()