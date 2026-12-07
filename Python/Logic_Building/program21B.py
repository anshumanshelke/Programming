# 2. Write a program to count how many even and 
# odd numbers are present between 1 and N.

# class Logic
# {
#     void countEvenOddRange(int n)
#     {
#         // Write logic here
#     }
# }
# class Program
# {
#     public static void main(String args[])
#     {
#         Logic obj = new Logic();
#         obj.countEvenOddRange(50);
#     }
# }

def CntEvOdNos(Value):

    OddCnt = 0
    EvenCnt = 0
    if(Value % 2 != 0):
        Value = Value - 1
        OddCnt = 1

    EvenCnt = (Value // 2 )
    OddCnt = OddCnt + (Value // 2)

    return (OddCnt,EvenCnt)

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    CntOfOdd = 0
    CntOfEvn = 0

    if(no < 0):
        no = -no

    ( CntOfOdd, CntOfEvn ) = CntEvOdNos(no)

    print("Even Nos : ", CntOfEvn )
    print("Odd nos : ",CntOfOdd )


if __name__ == "__main__":
    main()
