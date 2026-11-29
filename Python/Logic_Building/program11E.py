# 5.Write a program which accept accept range from user and display all numbers in
# between that range in reverse order.
# Input :
# Output :23
# 3535
# 3433323130292827
# Input :
# Output :10
# 1818
# 1716151413121110
# Input :
# Output :10
# 1010Input :
# Output :-10
# 22
# 10-1-2-3-4-5-6
# Input :
# Output :90 18
# Invalid range26252423
# -7-8-9-10
# #include<stdio.h>
# void RangeDisplayRev(int iStart , int iEnd)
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
# RangeDisplayRev(iValue1, iValue2);
# return 0;
# }

def RangeDisplay(Start,End):

    if((End < Start) or (Start < 0)):
        print("Invalid Input")
        return

    for i in range(End,(Start-1),-1):
        print(i,end = (" "))
    print("")

def main():
    Value1 = int(input("Enter starting point : "))
    Value2 = int(input("Enter Ending point : "))

    RangeDisplay(Value1,Value2)

if __name__ == "__main__":
    main()