# 1. Write a program to find the sum of digits of a number.

# class Logic
# {
# void sumOfDigits(int num)
# {
# // Write logic here
# }
# }
# class Program
# {
# public static void main(String args[])
# {
# Logic obj = new Logic();
# obj.sumOfDigits(1234);
# }
# }

def FindSum(Value):

    Sum = 0

    while(Value != 0):
        Dig = Value % 10
        Sum = Sum + Dig
        Value = Value // 10

    return Sum

def main():
    # N = number to check
    BaseNo = int(input("Enter Base Number  "))

    if(BaseNo < 0):
        BaseNo = -BaseNo

    Result = FindSum(BaseNo)

    print(Result)

if __name__ == "__main__":
    main()
