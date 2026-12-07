# 1. Write a program to calculate the 
# product of digits of a number.

# class Logic
# {
#     void productOfDigits(int num)
#     {
#         // Write logic here
#     }
# }

# class Program
# {
#     public static void main(String args[])
#     {
#         Logic obj = new Logic();
#         obj.productOfDigits(234);
#     }
# }

def ProOfDig(Value):

    Pro = 1

    while(Value != 0):
        Dig = Value % 10
        Pro = Pro * Dig
        Value = Value // 10

    return Pro

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    Result = ProOfDig(no)

    print(Result)

if __name__ == "__main__":
    main()
