# 4. Write a program to count total number 
# of factors of a given number.
# class Logic
# {
#     void countFactors(int num)
#     {
#         // Write logic here
#     }
# }

# class Program
# {
#     public static void main(String args[])
#     {
#         Logic obj = new Logic();
#         obj.countFactors(20);
#     }
# }

def DisplayFactors(Value):
    cnt = 0
    for i in range(1,((Value // 2)+1)):
        if (Value % i == 0):
            cnt = cnt + 1

    return cnt


def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    result = DisplayFactors(no)

    print(result)

if __name__ == "__main__":
    main()
