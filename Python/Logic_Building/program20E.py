# 5. Write a program to find the smallest digit
# in a given number.

    # class Logic
    # {
    # void findSmallestDigit(int num)
    # {
    # // Write logic here
    # }
    # }
    # class Program
    # {
    # public static void main(String args[])
    # {
    # Logic obj = new Logic();
    # obj.findSmallestDigit(45872);
    # }
    # }

def FindSmallDig(Value):

    SmallestDig = Value % 10

    while(Value != 0):
        Dig = Value % 10
        if(SmallestDig > Dig):
            SmallestDig = Dig
        Value = Value // 10

    return SmallestDig

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    Result = FindSmallDig(no)

    print(Result)

if __name__ == "__main__":
    main()
