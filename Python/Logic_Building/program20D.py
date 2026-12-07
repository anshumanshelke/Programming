# 4. Write a program to find the largest
#  digit in a given number.

# class Logic
# {
# void findLargestDigit(int num)
# {
# // Write logic here
# }
# }
# class Program
# {
# public static void main(String args[])
# {
# Logic obj = new Logic();
# obj.findLargestDigit(83429);
# }
# }

def FindLargeDig(Value):

    LargeDig = 0

    while(Value != 0):
        Dig = Value % 10
        if(LargeDig < Dig):
            LargeDig = Dig
        Value = Value // 10

    return LargeDig

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    Result = FindLargeDig(no)

    print(Result)

if __name__ == "__main__":
    main()
