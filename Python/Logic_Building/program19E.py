# 5. Write a program to calculate the power 
# of a number using loops.

# class Logic
# {
# void calculatePower(int base, int exp)
# {
# // Write logic here
# }
# }

# class Program
# {
# public static void main(String args[])
# {
# Logic obj = new Logic();
# obj.calculatePower(2, 5);
# }
# }

def FindPower(Value,power):

    Ans = Value

    for i in range (1,power):
        Ans = Ans * Value

    return Ans

def main():
    # N = number to check
    BaseNo = int(input("Enter Base Number  "))

    ExpNo = int(input("Enter Expotential Number  "))

    if(BaseNo < 0):
        BaseNo = -BaseNo

    if(BaseNo == 0):
        Result = 0

    else:
        Result = FindPower(BaseNo,ExpNo)

    print(Result)

if __name__ == "__main__":
    main()
