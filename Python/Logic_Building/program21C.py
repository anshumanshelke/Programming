# 3. Write a program to display all 
# factors of a given number.
# class Logic
# {
# }
#     void displayFactors(int num)
#     {
#         // Write logic here
#     }
# class Program
# {
#     public static void main(String args[])
#     {
#         Logic obj = new Logic();
#         obj.displayFactors(12);
#     }
# }

def DisplayFactors(Value):
    for i in range(1,((Value // 2)+1)):
        if (Value % i == 0):
            print(i)


def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    DisplayFactors(no)

if __name__ == "__main__":
    main()
