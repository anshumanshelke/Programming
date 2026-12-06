# 1. Write a program to check whether a number 
# is prime or not.

# class Logic
# {
# void checkPrime(int num)
# {
# // Write logic here
# }
# }
# class Program
# {
# public static void main(String args[])
# {
# Logic obj = new Logic();
# obj.checkPrime(11);
# }
# }

def ChkPrinme(Value):

    Flag = False

    for i in range (2,((Value//2 )+1)):
        if(Value % i == 0):
            Flag = True
            break

    return Flag

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    if(no == 0 or no == 1):
        print("These No.s are nor prime, nor composite")
    else:
        Result = ChkPrinme(no)

        if(Result == True):
            print("It's NOT prime no.")

        else:
            print("It's a prime no. ")

if __name__ == "__main__":
    main()
